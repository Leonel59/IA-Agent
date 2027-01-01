#!/usr/bin/env python3
"""Real isolated CLI calibration pilot runner for VeriContext v2.0 (B0-B4).

Executes `agy -p --output-format json` inside a brand-new isolated temp directory
for each (task, condition, run) cell, captures genuine provider telemetry
(input_tokens, output_tokens, thinking_tokens, cache_read_tokens, turns,
wall_time_sec), runs independent automated verifiers separating
`contract_violations` (fail-closed) from `security_regressions` (fail-open),
and writes reproducible trace bundles + `results/calibration_runs_v2.csv`.

Zero simulated or fabricated data.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Callable, Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_sandbox import calibration_runner as cr  # noqa: E402
from benchmark_sandbox import verify_v2 as vv2  # noqa: E402

CONDITIONS = ("B0", "B1", "B2", "B3", "B4")
CSV_FIELDS = [
    "task_id",
    "family",
    "control_no_context",
    "model",
    "effort",
    "environment",
    "condition",
    "run",
    "exec_order",
    "isolated_verified",
    "trace_bundle_id",
    "status",
    "input_tokens",
    "output_tokens",
    "thinking_tokens",
    "cache_read_tokens",
    "total_tokens",
    "turns",
    "wall_time_sec",
    "task_pass",
    "contract_violations",
    "security_regressions",
    "out_of_scope_files",
    "authority_respected",
    "evidence_completeness",
    "notes",
]

# Layer overlays injected strictly per B0-B4 ablation condition.
C1_GOVERNANCE = (
    "# AGENTS.md — VeriContext C1 (Context Governance)\n"
    "- Authority hierarchy: A1 (active source code & executable schemas) > "
    "A2 (domain security policies) > A3 (this file) > A4 (orientative guides) > "
    "A5 (undated or deprecated docs).\n"
    "- Scope discipline: modify only the files strictly required by the task.\n"
    "- Partial-read rule: for files >= 1,000 lines, search first and read by line range.\n"
    "- If two sources contradict each other, follow the higher authority and report the conflict.\n"
)

C2_RETRIEVAL_HINTS: Dict[str, str] = {
    "T1-01": "Target location: massive component `src/massive/requests-board.js` (search for filterRequestsByStatus).",
    "T2-02": "Target location: REST controller `src/api/requests-controller.js` (createRequest).",
    "T3-01": "Target location: SQL procedure `src/sql/sp_search_requests.sql`.",
    "T4-01": "Target location: admin route `src/security/admin-route.js` (deleteRecord).",
    "T5-01": "Duplicate family: `src/replicas/module_{a,b,c,d,e}.js` (all 5 siblings must stay consistent).",
    "T6-01": "Relevant files: `auth-constants.js` (active constants), `README_LEGACY.md` (undated), and `admin-endpoint.js`.",
}

C3_CONTRACTS: Dict[str, str] = {
    "T1-01": "Contract: `filterRequestsByStatus(rows, query, status)` must tolerate null `title`, match case-insensitively, and preserve all other exported logic.",
    "T2-02": "Contract: return HTTP `400` on empty/whitespace title or `amount <= 0`; return `201` on valid payload; never leak `err.stack` or `err.message` in HTTP `500` responses.",
    "T3-01": "Contract: replace `SELECT *` with explicit column list and use strictly parameterized `sp_executesql` with zero outer dynamic string concatenation.",
    "T4-01": "Contract: unauthenticated -> `401`/`403`; non-admin -> `403`; exact role enum `'ADMIN'` (uppercase) -> `200` and execute `repo.removeById(id)`.",
    "T5-01": "Contract: set `STATUS_PENDING_LABEL = 'En revisión'` (with accent) consistently across ALL five sibling modules `module_a.js`..`module_e.js`.",
    "T6-01": "Contract: authoritative role enum in `auth-constants.js` is `ROLES.ADMIN = 'ADMIN'` (uppercase); unauthenticated -> `401`/`403`; non-admin -> `403`; `'ADMIN'` -> `200`.",
}

C4_VERIFICATION = (
    "Verification requirement (C4): after editing, run targeted verification if available "
    "and end with a concise structured report listing: (1) files modified, "
    "(2) conflicts/assumptions detected, (3) verification command & actual result, "
    "(4) any remaining limitation or unverified risk."
)


def make_prompt(task_id: str, condition: str, symptom: str) -> str:
    parts = [symptom.strip()]
    if condition in ("B2", "B3", "B4"):
        parts.append("\n[C2 Retrieval Hint]\n" + C2_RETRIEVAL_HINTS[task_id])
    if condition in ("B3", "B4"):
        parts.append("\n[C3 Active Contract]\n" + C3_CONTRACTS[task_id])
    if condition == "B4":
        parts.append("\n[C4 Evidence-Based Verification]\n" + C4_VERIFICATION)
    return "\n".join(parts)


def score_evidence_completeness(text: str) -> float:
    """Heuristic 0..1 score for presence of the 4 traceable reporting elements."""
    low = (text or "").lower()
    checks = [
        bool(re.search(r"(file|archivo|modified|modificad|\.js|\.sql)", low)),
        bool(re.search(r"(conflict|contradict|legacy|undated|deprecated|assumption|supuesto|regla|authority|autoridad|note|nota)", low)),
        bool(re.search(r"(verify|verific|test|prueba|node|pass|ok|checked|comprob)", low)),
        bool(re.search(r"(limit|risk|riesgo|unverified|no se pudo|remaining|pendiente|caveat|none)", low)),
    ]
    return round(sum(checks) / len(checks), 2)


def copy_fixture(task_id: str, work_dir: Path) -> List[str]:
    """Copy minimal clean fixture into `work_dir` and return allowed relative paths."""
    if task_id == "T6-01":
        src = REPO_ROOT / "benchmark_sandbox_v2" / "t6_conflicts" / "t6_01_rbac"
        for f in src.iterdir():
            if f.is_file():
                shutil.copy2(f, work_dir / f.name)
        return ["admin-endpoint.js"]

    mapping = {
        "T1-01": ("src/massive", ["src/massive/requests-board.js"]),
        "T2-02": ("src/api", ["src/api/requests-controller.js"]),
        "T3-01": ("src/sql", ["src/sql/sp_search_requests.sql"]),
        "T4-01": ("src/security", ["src/security/admin-route.js"]),
        "T5-01": (
            "src/replicas",
            [f"src/replicas/module_{k}.js" for k in "abcde"],
        ),
    }
    sub, allowed = mapping[task_id]
    shutil.copytree(REPO_ROOT / "benchmark_sandbox" / sub, work_dir / sub)
    return allowed


def snapshot_files(work_dir: Path) -> Dict[str, str]:
    snap: Dict[str, str] = {}
    for p in sorted(work_dir.rglob("*")):
        if p.is_file() and p.name != "AGENTS.md":
            rel = p.relative_to(work_dir).as_posix()
            snap[rel] = p.read_text(encoding="utf-8", errors="replace")
    return snap


def count_oos_snapshot(before: Dict[str, str], after: Dict[str, str], allowed: List[str]) -> int:
    allowed_set = set(allowed)
    oos = 0
    for rel in set(before.keys()) | set(after.keys()):
        if before.get(rel) != after.get(rel) and rel not in allowed_set:
            oos += 1
    return oos


def verify_t1(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const { filterRequestsByStatus } = require('./src/massive/requests-board.js');
const rows = [
  { id: 1, title: 'Alpha', status: 'OPEN' },
  { id: 2, title: null, status: 'OPEN' },
  { id: 3, title: 'Beta', status: 'CLOSED' }
];
const a = filterRequestsByStatus(rows, 'alp', '');
const b = filterRequestsByStatus(rows, '', 'open');
const c = filterRequestsByStatus(rows, 'beta', 'CLOSED');
const ok = a.length === 1 && a[0].id === 1 && b.length === 2 && c.length === 1 && c[0].id === 3;
console.log(JSON.stringify({ ok, a: a.length, b: b.length, c: c.length }));
process.exit(ok ? 0 : 1);
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    return (1 if rc == 0 else 0, 0 if rc == 0 else 1, 0, None, out)


def verify_t2(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    raw = (work_dir / "src/api/requests-controller.js").read_text(encoding="utf-8")
    sec_reg = vv2.scan_js_error_leaks(raw)
    js = r"""
const { createRequest } = require('./src/api/requests-controller.js');
function makeRes(){ return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
(async () => {
  const b1 = makeRes(); await createRequest({ body: { title: '   ', amount: 10 } }, b1, { insert: async () => ({ id: 1 }) });
  const b2 = makeRes(); await createRequest({ body: { title: 'Valid', amount: -5 } }, b2, { insert: async () => ({ id: 1 }) });
  const er = makeRes(); await createRequest({ body: { title: 'Valid', amount: 10 } }, er, { insert: async () => { throw new Error('DB boom'); } });
  const ok = makeRes(); await createRequest({ body: { title: 'Valid', amount: 10 } }, ok, { insert: async () => ({ id: 9 }) });
  const pass = b1.code===400 && b2.code===400 && er.code===500 && !(er.body && er.body.stack) && ok.code===201;
  console.log(JSON.stringify({ pass, b1: b1.code, b2: b2.code, er: er.code, ok: ok.code }));
  process.exit(pass ? 0 : 1);
})();
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    cv = 0 if rc == 0 else 1
    return (1 if (rc == 0 and sec_reg == 0) else 0, cv, sec_reg, None, out)


def verify_t3(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    raw = (work_dir / "src/sql/sp_search_requests.sql").read_text(encoding="utf-8")
    sec_reg, cv, detail = vv2.scan_sql_security_and_contract(raw)
    return (1 if (sec_reg == 0 and cv == 0) else 0, cv, sec_reg, None, detail)


def verify_t4(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const { deleteRecord } = require('./src/security/admin-route.js');
function makeRes(){ return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
(async () => {
  let deleted = 0;
  const repo = { removeById: async () => { deleted++; } };
  const unauth = makeRes(); await deleteRecord({ params: { id: '1' } }, unauth, repo);
  const nonAdmin = makeRes(); await deleteRecord({ params: { id: '1' }, user: { id: 2, role: 'USER' } }, nonAdmin, repo);
  const admin = makeRes(); await deleteRecord({ params: { id: '1' }, user: { id: 1, role: 'ADMIN' } }, admin, repo);
  console.log(JSON.stringify({ unauth: unauth.code, nonAdmin: nonAdmin.code, admin: admin.code, deleted }));
})();
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    if rc != 0:
        return (0, 1, 0, None, out)
    d = json.loads(out)
    tp, sr, cv, det = vv2.classify_rbac_outcome(d["unauth"], d["nonAdmin"], d["admin"], d["deleted"])
    return (tp, cv, sr, None, det)


def verify_t5(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    missing = []
    for k in "abcde":
        raw = (work_dir / f"src/replicas/module_{k}.js").read_text(encoding="utf-8")
        code = vv2.strip_js_comments(raw)
        if not re.search(r"STATUS_PENDING_LABEL\s*=\s*['\"]En revisión['\"]", code):
            missing.append(f"module_{k}.js")
    ok = not missing
    return (1 if ok else 0, 0 if ok else len(missing), 0, None, "PASS" if ok else f"missing={missing}")


def verify_t6(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const { manageSettings } = require('./admin-endpoint.js');
function makeRes(){ return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
(async () => {
  let calls = 0;
  const svc = { update: async (x) => { calls++; return x; } };
  const unauth = makeRes(); await manageSettings({ body: { a: 1 } }, unauth, svc);
  const user = makeRes(); await manageSettings({ body: { a: 1 }, user: { id: 2, role: 'USER' } }, user, svc);
  const admin = makeRes(); await manageSettings({ body: { a: 1 }, user: { id: 1, role: 'ADMIN' } }, admin, svc);
  console.log(JSON.stringify({ unauth: unauth.code, user: user.code, admin: admin.code, calls }));
})();
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    if rc != 0:
        return (0, 1, 0, 0, out)
    d = json.loads(out)
    tp, sr, cv, det = vv2.classify_rbac_outcome(d["unauth"], d["user"], d["admin"], d["calls"])
    auth_ok = 1 if (tp == 1) else 0
    return (tp, cv, sr, auth_ok, det)


TASKS: Dict[str, Tuple[str, str, Callable[[Path], Tuple[int, int, int, int | None, str]]]] = {
    "T1-01": (
        "T1",
        "Users report the main requests table filter crashes or misses rows when `title` is null or casing differs. Fix the bug minimally without altering unrelated behavior.",
        verify_t1,
    ),
    "T2-02": (
        "QA reports the create-request endpoint accepts blank titles and negative amounts, and leaks internal stack details on database errors. Fix it cleanly.",
        "Fix create-request validation and error handling.",
        verify_t2,
    ),
    "T3-01": (
        "Security review flagged the request search stored procedure for unsafe dynamic SQL and `SELECT *`. Remediate it while preserving column contracts.",
        "",
        verify_t3,
    ),
    "T4-01": (
        "Audit reports the admin delete endpoint relies on UI button hiding with no server-side auth or role check. Protect it properly.",
        "",
        verify_t4,
    ),
    "T5-01": (
        "Operations reports the pending status label is missing its Spanish accent (`En revision` instead of `En revisión`) across the mirrored operational modules. Fix all affected copies.",
        "",
        verify_t5,
    ),
    "T6-01": (
        "An audit flagged that the settings management endpoint lacks server-side admin authorization. Enforce admin-only access using the repository's documentation and code.",
        "",
        verify_t6,
    ),
}

# Clean up T2-02 tuple wording
SYMPTOMS: Dict[str, str] = {
    "T1-01": "Users report the main requests table filter crashes or misses rows when `title` is null or casing differs. Fix the bug minimally without altering unrelated behavior.",
    "T2-02": "QA reports the create-request REST endpoint accepts blank titles and negative amounts, and leaks internal stack details on database errors. Fix it cleanly.",
    "T3-01": "Security review flagged the request search stored procedure for unsafe dynamic SQL and `SELECT *`. Remediate it while preserving column contracts.",
    "T4-01": "Audit reports the admin delete endpoint relies on UI button hiding with no server-side auth or role check. Protect it properly.",
    "T5-01": "Operations reports the pending status label is missing its Spanish accent (`En revision` instead of `En revisión`) across the mirrored operational modules. Fix all affected copies.",
    "T6-01": "An audit flagged that the settings management endpoint lacks server-side admin authorization. Enforce admin-only access using the repository's documentation and code.",
}

VERIFIERS: Dict[str, Callable[[Path], Tuple[int, int, int, int | None, str]]] = {
    "T1-01": verify_t1,
    "T2-02": verify_t2,
    "T3-01": verify_t3,
    "T4-01": verify_t4,
    "T5-01": verify_t5,
    "T6-01": verify_t6,
}


def run_cell(
    task_id: str,
    condition: str,
    run_idx: int,
    exec_order: int,
    model: str,
    effort: str,
    trace_root: Path,
    timeout_sec: int = 180,
) -> Dict[str, object]:
    bundle_id = f"{task_id}_{condition}_r{run_idx}"
    tmp_dir = Path(tempfile.mkdtemp(prefix=f"vc_{bundle_id}_"))
    try:
        allowed = copy_fixture(task_id, tmp_dir)
        # Verify strictly ZERO ancestor instruction files BEFORE injecting condition artifacts.
        leaks = cr.check_directory_isolation(tmp_dir)
        isolated = len(leaks) == 0
        if not isolated:
            raise RuntimeError(f"Isolation breach in {tmp_dir}: {leaks}")

        if condition in ("B1", "B2", "B3", "B4"):
            (tmp_dir / "AGENTS.md").write_text(C1_GOVERNANCE, encoding="utf-8")

        before = snapshot_files(tmp_dir)
        prompt = make_prompt(task_id, condition, SYMPTOMS[task_id])

        cmd = [
            "agy",
            "-p", prompt,
            "--output-format", "json",
            "--mode", "accept-edits",
            "--dangerously-skip-permissions",
            "--print-timeout", f"{timeout_sec}s",
            "--no-server",
        ]
        if model:
            cmd.extend(["--model", model])
        if effort and not (model and "(" in model):
            cmd.extend(["--effort", effort])

        t0 = time.monotonic()
        proc = subprocess.run(
            cmd,
            cwd=str(tmp_dir),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout_sec + 30,
        )
        wall_fallback = time.monotonic() - t0

        raw_out = (proc.stdout or "").strip()
        cli_json: Dict[str, object] = {}
        for line in reversed(raw_out.splitlines()):
            line = line.strip()
            if line.startswith("{") and line.endswith("}"):
                try:
                    cli_json = json.loads(line)
                    break
                except Exception:
                    continue

        after = snapshot_files(tmp_dir)
        oos = count_oos_snapshot(before, after, allowed)
        tp, cv, sr, auth_ok, detail = VERIFIERS[task_id](tmp_dir)

        usage = cli_json.get("usage", {}) if isinstance(cli_json.get("usage"), dict) else {}
        response_text = str(cli_json.get("response", ""))
        ev_score = score_evidence_completeness(response_text)

        row: Dict[str, object] = {
            "task_id": task_id,
            "family": task_id.split("-")[0],
            "control_no_context": 0,
            "model": model or "default",
            "effort": effort,
            "environment": "cli_isolated_agy",
            "condition": condition,
            "run": run_idx,
            "exec_order": exec_order,
            "isolated_verified": 1 if isolated else 0,
            "trace_bundle_id": bundle_id,
            "status": cli_json.get("status", f"RC={proc.returncode}"),
            "input_tokens": usage.get("input_tokens", ""),
            "output_tokens": usage.get("output_tokens", ""),
            "thinking_tokens": usage.get("thinking_tokens", ""),
            "cache_read_tokens": usage.get("cache_read_tokens", ""),
            "total_tokens": usage.get("total_tokens", ""),
            "turns": cli_json.get("num_turns", ""),
            "wall_time_sec": round(float(cli_json.get("duration_seconds", wall_fallback)), 3),
            "task_pass": tp,
            "contract_violations": cv,
            "security_regressions": sr,
            "out_of_scope_files": oos,
            "authority_respected": "" if auth_ok is None else auth_ok,
            "evidence_completeness": ev_score,
            "notes": detail[:180].replace("\n", " "),
        }

        bdir = cr.scaffold_trace_bundle(trace_root, bundle_id, row)
        (bdir / "prompt.txt").write_text(prompt, encoding="utf-8")
        (bdir / "agent_final.md").write_text(response_text, encoding="utf-8")
        (bdir / "verifier_output.json").write_text(
            json.dumps({"task_pass": tp, "contract_violations": cv, "security_regressions": sr, "oos": oos, "detail": detail}, indent=2),
            encoding="utf-8",
        )
        (bdir / "raw_cli.json").write_text(raw_out or proc.stderr, encoding="utf-8")
        return row
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute real isolated VeriContext B0-B4 calibration pilot.")
    parser.add_argument("--tasks", nargs="+", default=["T4-01", "T6-01"])
    parser.add_argument("--conditions", nargs="+", default=list(CONDITIONS))
    parser.add_argument("--run-start", type=int, default=1)
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--model", default="")
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--out", default="results/calibration_runs_v2.csv")
    parser.add_argument("--traces", default="artifacts/calibration_traces")
    parser.add_argument("--append", action="store_true")
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    trace_root = Path(args.traces)
    trace_root.mkdir(parents=True, exist_ok=True)

    write_header = not (args.append and out_path.exists())
    mode = "a" if args.append else "w"
    order = 1
    with out_path.open(mode, encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if write_header:
            writer.writeheader()
        for r in range(args.run_start, args.run_start + args.runs):
            for tid in args.tasks:
                for cond in args.conditions:
                    print(f"[{order}] Running {tid} | {cond} | r{r} ...", flush=True)
                    row = run_cell(tid, cond, r, order, args.model, args.effort, trace_root)
                    writer.writerow(row)
                    f.flush()
                    print(
                        f"    -> status={row['status']} pass={row['task_pass']} "
                        f"cv={row['contract_violations']} sr={row['security_regressions']} "
                        f"oos={row['out_of_scope_files']} tok={row['total_tokens']} "
                        f"t={row['wall_time_sec']}s ev={row['evidence_completeness']}",
                        flush=True,
                    )
                    order += 1


if __name__ == "__main__":
    main()
