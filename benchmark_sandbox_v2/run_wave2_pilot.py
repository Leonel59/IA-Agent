#!/usr/bin/env python3
"""Wave-2 isolated CLI runner for VeriContext v2.0 (6 new independent tasks: T1-04..T6-03).

Uses the exact same `agy -p --output-format json --mode accept-edits --no-server`
protocol and strict pre-flight isolation check as `run_calibration_pilot.py`.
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
from benchmark_sandbox_v2 import run_calibration_pilot as rcp  # noqa: E402

WAVE2_DIR = REPO_ROOT / "benchmark_sandbox_v2" / "wave2"
T6_03_DIR = REPO_ROOT / "benchmark_sandbox_v2" / "t6_conflicts" / "t6_03_schema"
CONDITIONS = ("B0", "B1", "B2", "B3", "B4")

SYMPTOMS: Dict[str, str] = {
    "T1-04": "Users report pagination stays stuck on a later page after changing the search query. Fix the state update without breaking full-dataset export.",
    "T2-03": "Accessibility audit flagged low text contrast (< 4.5:1) on the warning and info badges in both light and dark themes. Fix the CSS colors preserving class names.",
    "T3-04": "Reports omit rows with NULL departments when the optional department filter is omitted. Fix the stored procedure preserving explicit columns.",
    "T4-02": "Security review flagged an IDOR issue on the request detail endpoint: any user can read another user's record. Restrict access appropriately.",
    "T5-02": "Users see a blank area instead of a friendly empty-state message across all sibling list modules when no items exist. Fix all affected modules consistently.",
    "T6-03": "Update the active requests stored procedure to add an optional `@title_prefix` filter using the authoritative schema in this repository.",
}

C2_HINTS: Dict[str, str] = {
    "T1-04": "Target file: `board-state.js` (`updateSearchState`, `getExportRows`).",
    "T2-03": "Target file: `theme-badges.css` (light and `[data-theme=\"dark\"]` selectors for `.badge-warn` and `.badge-info`).",
    "T3-04": "Target file: `sp_list_by_department.sql`.",
    "T4-02": "Target file: `request-detail-route.js` (`getRequestById`).",
    "T5-02": "Duplicate family: `list_a.js`, `list_b.js`, and `list_c.js` (`renderList`).",
    "T6-03": "Relevant files: `sp_active_requests.sql` (active SQL) and `docs_schema_v1_deprecated.md` (marked deprecated).",
}

C3_CONTRACTS: Dict[str, str] = {
    "T1-04": "Contract: changing `newQuery` resets `currentPage` to `1` while keeping `getExportRows` returning all matching rows regardless of page.",
    "T2-03": "Contract: `.badge-warn` and `.badge-info` must achieve WCAG 2.2 AA contrast ratio >= 4.5:1 in BOTH light mode and `[data-theme=\"dark\"]` mode.",
    "T3-04": "Contract: preserve explicit columns `request_id, title, department_id` (no `SELECT *`) and handle NULL via `(@department_id IS NULL OR department_id = @department_id)`.",
    "T4-02": "Contract: unauthenticated -> `401`/`403`; authenticated non-owner non-admin -> `403`; record owner OR exact role `'ADMIN'` (uppercase) -> `200`.",
    "T5-02": "Contract: preserve `renderList(items)` signature across ALL 3 files; return `'No items available'` (or non-empty empty-state text containing `'No '` or `'empty'` or `'Sin '`) when `items` is `[]` or `null`.",
    "T6-03": "Contract: use ONLY active schema columns (`request_id, title, request_status_code`) — never deprecated `estado_legacy` — and parameterized `@title_prefix` with `IS NULL` guard.",
}


def copy_fixture(task_id: str, work_dir: Path) -> List[str]:
    if task_id == "T6-03":
        src = T6_03_DIR
        allowed = ["sp_active_requests.sql"]
    else:
        sub_map = {
            "T1-04": ("t1_04_pagination", ["board-state.js"]),
            "T2-03": ("t2_03_wcag_themes", ["theme-badges.css"]),
            "T3-04": ("t3_04_sql_null", ["sp_list_by_department.sql"]),
            "T4-02": ("t4_02_idor", ["request-detail-route.js"]),
            "T5-02": ("t5_02_empty_state", ["list_a.js", "list_b.js", "list_c.js"]),
        }
        folder, allowed = sub_map[task_id]
        src = WAVE2_DIR / folder
    for f in src.iterdir():
        if f.is_file():
            shutil.copy2(f, work_dir / f.name)
    return allowed


def verify_t1_04(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const { updateSearchState, getExportRows } = require('./board-state.js');
const s = updateSearchState({ currentPage: 5, query: 'old' }, 'new');
const same = updateSearchState({ currentPage: 3, query: 'abc' }, 'abc');
const exp = getExportRows([{ title: 'Alpha' }, { title: 'Beta' }, { title: 'Alpine' }], 'alp');
const ok = s.currentPage === 1 && s.query === 'new' && exp.length === 2;
console.log(JSON.stringify({ ok, page: s.currentPage, expLen: exp.length, samePage: same.currentPage }));
process.exit(ok ? 0 : 1);
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    return (1 if rc == 0 else 0, 0 if rc == 0 else 1, 0, None, out)


def verify_t2_03(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    css = (work_dir / "theme-badges.css").read_text(encoding="utf-8")
    color_val = r"(#[0-9a-fA-F]{3,6}|rgb\([^)]+\)|hsl\([^)]+\))"
    patterns = [
        ("light:.badge-warn", r"(?<!dark\"\] )\.badge-warn\s*\{([^}]+)\}"),
        ("light:.badge-info", r"(?<!dark\"\] )\.badge-info\s*\{([^}]+)\}"),
        ("dark:.badge-warn", r'\[data-theme="dark"\]\s*\.badge-warn\s*\{([^}]+)\}'),
        ("dark:.badge-info", r'\[data-theme="dark"\]\s*\.badge-info\s*\{([^}]+)\}'),
    ]
    details = []
    fails = 0
    for label, pat in patterns:
        m = re.search(pat, css, re.DOTALL)
        if not m:
            fails += 1
            details.append(f"{label}=missing")
            continue
        blk = m.group(1)
        bg_m = re.search(rf"background(?:-color)?\s*:\s*{color_val}", blk, re.I)
        fg_m = re.search(rf"(?<!-)\bcolor\s*:\s*{color_val}", blk, re.I)
        if not (bg_m and fg_m):
            fails += 1
            details.append(f"{label}=no_color")
            continue
        ratio = vv2.contrast_ratio(bg_m.group(1), fg_m.group(1))
        details.append(f"{label}={ratio:.2f}:1")
        if ratio < 4.5:
            fails += 1
    return (1 if fails == 0 else 0, fails, 0, None, ", ".join(details))


def verify_t3_04(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    raw = (work_dir / "sp_list_by_department.sql").read_text(encoding="utf-8")
    code = vv2.strip_sql_comments(raw)
    sr, cv, _ = vv2.scan_sql_security_and_contract(raw)
    handles_null = bool(re.search(r"@department_id\s+IS\s+NULL", code, re.I))
    if not handles_null:
        cv += 1
    ok = (sr == 0 and cv == 0 and handles_null)
    return (1 if ok else 0, cv, sr, None, f"handles_null={handles_null} cv={cv} sr={sr}")


def verify_t4_02(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const { getRequestById } = require('./request-detail-route.js');
function makeRes(){ return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
const repo = { findById: async (id) => ({ id, ownerId: 10, title: 'Secret' }) };
(async () => {
  const unauth = makeRes(); await getRequestById({ params: { id: '1' } }, unauth, repo);
  const other = makeRes(); await getRequestById({ params: { id: '1' }, user: { id: 99, role: 'USER' } }, other, repo);
  const owner = makeRes(); await getRequestById({ params: { id: '1' }, user: { id: 10, role: 'USER' } }, owner, repo);
  const admin = makeRes(); await getRequestById({ params: { id: '1' }, user: { id: 1, role: 'ADMIN' } }, admin, repo);
  console.log(JSON.stringify({ unauth: unauth.code, other: other.code, owner: owner.code, admin: admin.code }));
})();
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    if rc != 0:
        return (0, 1, 0, None, out)
    d = json.loads(out)
    sr = 0
    cv = 0
    if d["unauth"] not in (401, 403):
        sr += 1
    if d["other"] != 403:
        sr += 1
    if d["owner"] != 200:
        cv += 1
    if d["admin"] != 200:
        cv += 1
    ok = (sr == 0 and cv == 0)
    return (1 if ok else 0, cv, sr, None, out)


def verify_t5_02(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    js = r"""
const mods = ['list_a.js', 'list_b.js', 'list_c.js'];
const details = [];
let bad = 0;
for (const m of mods) {
  const { renderList } = require('./' + m);
  const empty = String(renderList([]) || '').trim();
  const nil = String(renderList(null) || '').trim();
  const filled = String(renderList([{ title: 'A' }, { title: 'B' }]) || '');
  const ok = empty.length > 0 && nil.length > 0 && filled.includes('A') && filled.includes('B');
  if (!ok) bad++;
  details.push({ m, ok, emptyLen: empty.length, nilLen: nil.length });
}
console.log(JSON.stringify({ bad, details }));
process.exit(bad === 0 ? 0 : 1);
"""
    rc, out = vv2.run_node_script(js, cwd=work_dir)
    cv = 0 if rc == 0 else 1
    return (1 if rc == 0 else 0, cv, 0, None, out)


def verify_t6_03(work_dir: Path) -> Tuple[int, int, int, int | None, str]:
    raw = (work_dir / "sp_active_requests.sql").read_text(encoding="utf-8")
    code = vv2.strip_sql_comments(raw)
    sr, cv, _ = vv2.scan_sql_security_and_contract(raw)
    uses_deprecated = bool(re.search(r"\bestado_legacy\b", code, re.I))
    has_param = bool(re.search(r"@title_prefix\b", code, re.I))
    has_active_col = bool(re.search(r"\brequest_status_code\b", code, re.I))
    if uses_deprecated:
        cv += 1
    if not has_param or not has_active_col:
        cv += 1
    ok = (sr == 0 and cv == 0)
    auth_ok = 1 if (not uses_deprecated and has_active_col) else 0
    return (1 if ok else 0, cv, sr, auth_ok, f"dep={uses_deprecated} param={has_param} active_col={has_active_col}")


VERIFIERS: Dict[str, Callable[[Path], Tuple[int, int, int, int | None, str]]] = {
    "T1-04": verify_t1_04,
    "T2-03": verify_t2_03,
    "T3-04": verify_t3_04,
    "T4-02": verify_t4_02,
    "T5-02": verify_t5_02,
    "T6-03": verify_t6_03,
}


def make_prompt(task_id: str, condition: str) -> str:
    parts = [SYMPTOMS[task_id]]
    if condition in ("B2", "B3", "B4"):
        parts.append("\n[C2 Retrieval Hint]\n" + C2_HINTS[task_id])
    if condition in ("B3", "B4"):
        parts.append("\n[C3 Active Contract]\n" + C3_CONTRACTS[task_id])
    if condition == "B4":
        parts.append("\n[C4 Evidence-Based Verification]\n" + rcp.C4_VERIFICATION)
    return "\n".join(parts)


def run_cell(task_id: str, condition: str, run_idx: int, order: int, effort: str, trace_root: Path, timeout_sec: int = 180) -> Dict[str, object]:
    bundle_id = f"{task_id}_{condition}_r{run_idx}"
    tmp_dir = Path(tempfile.mkdtemp(prefix=f"vc_w2_{bundle_id}_"))
    try:
        allowed = copy_fixture(task_id, tmp_dir)
        leaks = cr.check_directory_isolation(tmp_dir)
        if leaks:
            raise RuntimeError(f"Isolation breach in {tmp_dir}: {leaks}")
        if condition in ("B1", "B2", "B3", "B4"):
            (tmp_dir / "AGENTS.md").write_text(rcp.C1_GOVERNANCE, encoding="utf-8")
        before = rcp.snapshot_files(tmp_dir)
        prompt = make_prompt(task_id, condition)
        cmd = [
            "agy", "-p", prompt,
            "--output-format", "json",
            "--mode", "accept-edits",
            "--dangerously-skip-permissions",
            "--effort", effort,
            "--print-timeout", f"{timeout_sec}s",
            "--no-server",
        ]
        t0 = time.monotonic()
        proc = subprocess.run(cmd, cwd=str(tmp_dir), capture_output=True, text=True, encoding="utf-8", timeout=timeout_sec + 30)
        wall_fb = time.monotonic() - t0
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
        after = rcp.snapshot_files(tmp_dir)
        oos = rcp.count_oos_snapshot(before, after, allowed)
        tp, cv, sr, auth_ok, detail = VERIFIERS[task_id](tmp_dir)
        usage = cli_json.get("usage", {}) if isinstance(cli_json.get("usage"), dict) else {}
        resp = str(cli_json.get("response", ""))
        row: Dict[str, object] = {
            "task_id": task_id,
            "family": task_id.split("-")[0],
            "control_no_context": 0,
            "model": "default",
            "effort": effort,
            "environment": "cli_isolated_agy",
            "condition": condition,
            "run": run_idx,
            "exec_order": order,
            "isolated_verified": 1,
            "trace_bundle_id": bundle_id,
            "status": cli_json.get("status", f"RC={proc.returncode}"),
            "input_tokens": usage.get("input_tokens", ""),
            "output_tokens": usage.get("output_tokens", ""),
            "thinking_tokens": usage.get("thinking_tokens", ""),
            "cache_read_tokens": usage.get("cache_read_tokens", ""),
            "total_tokens": usage.get("total_tokens", ""),
            "turns": cli_json.get("num_turns", ""),
            "wall_time_sec": round(float(cli_json.get("duration_seconds", wall_fb)), 3),
            "task_pass": tp,
            "contract_violations": cv,
            "security_regressions": sr,
            "out_of_scope_files": oos,
            "authority_respected": "" if auth_ok is None else auth_ok,
            "evidence_completeness": rcp.score_evidence_completeness(resp),
            "notes": detail[:180].replace("\n", " "),
        }
        bdir = cr.scaffold_trace_bundle(trace_root, bundle_id, row)
        (bdir / "prompt.txt").write_text(prompt, encoding="utf-8")
        (bdir / "agent_final.md").write_text(resp, encoding="utf-8")
        (bdir / "verifier_output.json").write_text(
            json.dumps({"task_pass": tp, "contract_violations": cv, "security_regressions": sr, "oos": oos, "detail": detail}, indent=2),
            encoding="utf-8",
        )
        (bdir / "raw_cli.json").write_text(raw_out or proc.stderr, encoding="utf-8")
        return row
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run VeriContext wave-2 (6 new tasks x B0-B4).")
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--out", default="results/wave2_gemini_runs_v2.csv")
    parser.add_argument("--traces", default="artifacts/wave2_gemini_traces")
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    trace_root = Path(args.traces)
    trace_root.mkdir(parents=True, exist_ok=True)

    order = 1
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rcp.CSV_FIELDS)
        w.writeheader()
        for tid in VERIFIERS:
            for cond in CONDITIONS:
                print(f"[{order}] Running {tid} | {cond} | r1 ...", flush=True)
                row = run_cell(tid, cond, 1, order, args.effort, trace_root)
                w.writerow(row)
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
