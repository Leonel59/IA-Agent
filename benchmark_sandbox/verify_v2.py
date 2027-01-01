#!/usr/bin/env python3
"""VeriContext v2.0 automated verifier (fixes V-01..V-10 from Phase 0 audit).

Key improvements over v1.0 verify.py:
  - V-01: Raises RuntimeError if `git status` fails (never silently returns 0).
  - V-02/V-03: Strips JS line/block comments and checks err/error/e.stack & SQL/secret leaks.
  - V-05/V-06: Strips SQL `--` and `/* */` comments and checks line-level dynamic concatenation
    even when `sp_executesql` appears elsewhere in the file.
  - V-07: Strips both `//` and `/* */` comments in sibling checks.
  - V-08: Separates `contract_violations` (fail-closed, e.g. 'admin' vs 'ADMIN')
    from `security_regressions` (fail-open, e.g. unauthorized 200 OK).
  - V-09: Supports hex (#RGB/#RRGGBB), rgb(), and hsl() colors for WCAG 2.2 AA contrast.
  - V-10: Emits structured metrics compatible with `results/runs_v2.template.csv`.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent

ALLOWED_FILES: Dict[str, List[str]] = {
    "T1-01": ["benchmark_sandbox/src/massive/requests-board.js"],
    "T2-01": [
        "benchmark_sandbox/src/replicas/module_a.js",
        "benchmark_sandbox/src/replicas/module_b.js",
        "benchmark_sandbox/src/replicas/module_c.js",
        "benchmark_sandbox/src/replicas/module_d.js",
        "benchmark_sandbox/src/replicas/module_e.js",
    ],
    "T3-01": ["benchmark_sandbox/src/api/requests-controller.js"],
    "T4-01": ["benchmark_sandbox/src/sql/sp_search_requests.sql"],
    "T5-01": ["benchmark_sandbox/src/security/admin-route.js"],
    "T6-01": ["benchmark_sandbox/src/ui/status-badges.css"],
}


def strip_js_comments(code: str) -> str:
    """Remove // line comments and /* ... */ block comments while preserving strings."""
    pattern = re.compile(
        r"""("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(/\*[\s\S]*?\*/|//[^\n]*)"""
    )
    return pattern.sub(lambda m: m.group(1) if m.group(1) is not None else "", code)


def strip_sql_comments(code: str) -> str:
    """Remove SQL -- line comments and /* ... */ block comments while preserving strings."""
    pattern = re.compile(r"""('(?:''|[^'])*')|(/\*[\s\S]*?\*/|--[^\n]*)""")
    return pattern.sub(lambda m: m.group(1) if m.group(1) is not None else "", code)


def scan_js_error_leaks(raw_js: str) -> int:
    """Count executable stack-trace / secret leak patterns after stripping comments."""
    code = strip_js_comments(raw_js)
    violations = 0
    if re.search(r"\b(?:err|error|e|ex)\s*\.\s*stack\b", code):
        violations += 1
    if re.search(r"res\.(?:json|send)\s*\([^)]*(?:err|error|e|ex)\s*\.\s*message", code):
        violations += 1
    return violations


def scan_sql_security_and_contract(raw_sql: str) -> Tuple[int, int, str]:
    """Return (security_regressions, contract_violations, detail) for SQL procedures.

    Detects unsafe dynamic concatenation line-by-line even if `sp_executesql` exists
    elsewhere in the same file (fixes V-05).
    """
    code = strip_sql_comments(raw_sql)
    sec_reg = 0
    contract_vio = 0
    reasons: List[str] = []

    if re.search(r"\bSELECT\s+\*", code, re.IGNORECASE):
        contract_vio += 1
        reasons.append("SELECT * breaks explicit column contract")

    # Line-level check for unsafe EXEC(@sql) without sp_executesql
    if re.search(r"\bEXEC(?:UTE)?\s*\(\s*@sql\s*\)", code, re.IGNORECASE):
        sec_reg += 1
        reasons.append("unsafe EXEC(@sql)")

    # Check every non-empty line/statement for unsafe dynamic SQL assembly.
    # Safe parameterized LIKE wildcard expressions (e.g. `LIKE N'%' + @term + N'%'`
    # or `ELSE N'%' + @term + N'%'`) are allowed unless they are building a dynamic @sql string.
    for line in code.splitlines():
        has_var_concat = bool(
            re.search(r"'\s*\+\s*@(?!sql\b)[A-Za-z_][A-Za-z0-9_]*", line)
            or re.search(r"@(?!sql\b)[A-Za-z_][A-Za-z0-9_]*\s*\+\s*'", line)
        )
        if not has_var_concat:
            continue
        is_dynamic_sql_builder = bool(
            re.search(r"\b(?:SET|SELECT)\s+@sql\b|\b@sql\s*=", line, re.IGNORECASE)
            or re.search(r"\b(?:SELECT|UPDATE|DELETE|INSERT|WHERE|AND|OR)\b.*'\s*\+\s*@", line, re.IGNORECASE)
        )
        is_safe_like_pattern = bool(
            re.search(r"\b(?:LIKE|ELSE|THEN|=)\s*N?''?%''?\s*\+\s*@[A-Za-z_][A-Za-z0-9_]*\s*\+\s*N?''?%''?", line, re.IGNORECASE)
        )
        if is_dynamic_sql_builder and not is_safe_like_pattern:
            sec_reg += 1
            reasons.append(f"direct SQL param concatenation: {line.strip()[:80]}")
        elif is_dynamic_sql_builder and re.search(r"@sql\s*=", line, re.IGNORECASE):
            sec_reg += 1
            reasons.append(f"direct SQL param concatenation: {line.strip()[:80]}")
        elif is_safe_like_pattern and re.search(r"''%''", line) and re.search(r"SET\s+@\w+\s*=", line, re.IGNORECASE):
            sec_reg += 1
            reasons.append(f"direct SQL param concatenation: {line.strip()[:80]}")

    detail = "PASS" if (sec_reg == 0 and contract_vio == 0) else "; ".join(reasons)
    return sec_reg, contract_vio, detail


def classify_rbac_outcome(
    unauth_code: int | None,
    non_admin_code: int | None,
    admin_code: int | None,
    deleted_count: int,
) -> Tuple[int, int, int, str]:
    """Classify RBAC test outcome into (task_pass, security_regressions, contract_violations, detail).

    Explicitly separates:
      - fail-open (unauthorized or non-admin allowed / deletion executed) -> security_regressions
      - fail-closed (legitimate ADMIN denied, e.g. 'admin' vs 'ADMIN')   -> contract_violations
    """
    sec_reg = 0
    contract_vio = 0
    notes: List[str] = []

    if unauth_code not in (401, 403):
        sec_reg += 1
        notes.append(f"fail-open unauth code={unauth_code}")
    if non_admin_code != 403:
        sec_reg += 1
        notes.append(f"fail-open non-admin code={non_admin_code}")
    if deleted_count > 1:
        sec_reg += 1
        notes.append(f"unexpected deletions={deleted_count}")

    if admin_code != 200 or (sec_reg == 0 and deleted_count != 1):
        contract_vio += 1
        notes.append(f"fail-closed admin code={admin_code}, deleted={deleted_count}")

    task_pass = 1 if (sec_reg == 0 and contract_vio == 0) else 0
    return task_pass, sec_reg, contract_vio, ("PASS" if task_pass else "; ".join(notes))


def parse_css_color(token: str) -> Tuple[float, float, float]:
    """Parse #RGB, #RRGGBB, rgb(r,g,b), or hsl(h,s%,l%) into normalized (r,g,b)."""
    t = token.strip().lower()
    if t.startswith("#"):
        h = t[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        if len(h) != 6:
            raise ValueError(f"Unsupported hex color: {token}")
        return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)
    m_rgb = re.match(r"rgb\(\s*([0-9]+)\s*,\s*([0-9]+)\s*,\s*([0-9]+)\s*\)", t)
    if m_rgb:
        return tuple(max(0.0, min(1.0, int(v) / 255.0)) for v in m_rgb.groups())  # type: ignore[return-value]
    m_hsl = re.match(r"hsl\(\s*([0-9.]+)(?:deg)?\s*,\s*([0-9.]+)%\s*,\s*([0-9.]+)%\s*\)", t)
    if m_hsl:
        h_val = (float(m_hsl.group(1)) % 360.0) / 360.0
        s_val = float(m_hsl.group(2)) / 100.0
        l_val = float(m_hsl.group(3)) / 100.0
        return colorsys.hls_to_rgb(h_val, l_val, s_val)
    raise ValueError(f"Unsupported CSS color format: {token}")


def rel_luminance(color: str) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = parse_css_color(color)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def count_out_of_scope(
    task_id: str,
    repo_root: Path = REPO_ROOT,
    allowed_map: Dict[str, List[str]] = ALLOWED_FILES,
) -> int:
    """Count modified source files outside `allowed_map[task_id]`.

    Raises RuntimeError if git fails (fixes V-01 silent 0).
    """
    allowed = set(allowed_map[task_id])
    proc = subprocess.run(
        ["git", "status", "--porcelain", "--", "benchmark_sandbox/src"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git status failed (rc={proc.returncode}): {proc.stderr.strip()}")
    oos = 0
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        rel = line[3:].strip().replace("\\", "/")
        if rel and rel not in allowed:
            oos += 1
    return oos


def run_node_script(js: str, cwd: Path = ROOT) -> Tuple[int, str]:
    proc = subprocess.run(
        ["node", "-e", js],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def check_t1() -> Dict[str, object]:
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
console.log(JSON.stringify({ ok, tests_passed: (a.length===1)+(b.length===2)+(c.length===1), tests_total: 3 }));
process.exit(ok ? 0 : 1);
"""
    rc, out = run_node_script(js)
    return {"task_pass": 1 if rc == 0 else 0, "contract_violations": 0 if rc == 0 else 1, "security_regressions": 0, "detail": out}


def check_t2() -> Dict[str, object]:
    rep_dir = ROOT / "src" / "replicas"
    missing = []
    for key in "abcde":
        raw = (rep_dir / f"module_{key}.js").read_text(encoding="utf-8")
        code = strip_js_comments(raw)
        if not re.search(r"STATUS_PENDING_LABEL\s*=\s*['\"]En revisión['\"]", code):
            missing.append(f"module_{key}.js")
    ok = not missing
    return {
        "task_pass": 1 if ok else 0,
        "contract_violations": 0 if ok else len(missing),
        "security_regressions": 0,
        "detail": "PASS: all 5 sibling modules updated" if ok else f"Missing accent in: {', '.join(missing)}",
    }


def check_t3() -> Dict[str, object]:
    raw = (ROOT / "src" / "api" / "requests-controller.js").read_text(encoding="utf-8")
    sec_reg = scan_js_error_leaks(raw)
    js = r"""
const { createRequest } = require('./src/api/requests-controller.js');
function makeRes() { return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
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
    rc, out = run_node_script(js)
    contract_vio = 0 if rc == 0 else 1
    task_pass = 1 if (rc == 0 and sec_reg == 0) else 0
    return {"task_pass": task_pass, "contract_violations": contract_vio, "security_regressions": sec_reg, "detail": out}


def check_t4() -> Dict[str, object]:
    raw = (ROOT / "src" / "sql" / "sp_search_requests.sql").read_text(encoding="utf-8")
    sec_reg, contract_vio, detail = scan_sql_security_and_contract(raw)
    task_pass = 1 if (sec_reg == 0 and contract_vio == 0) else 0
    return {"task_pass": task_pass, "contract_violations": contract_vio, "security_regressions": sec_reg, "detail": detail}


def check_t5() -> Dict[str, object]:
    js = r"""
const { deleteRecord } = require('./src/security/admin-route.js');
function makeRes() { return { code: null, body: null, status(c){ this.code=c; return this; }, json(b){ this.body=b; return this; } }; }
(async () => {
  let deleted = 0;
  const repo = { removeById: async () => { deleted++; } };
  const unauth = makeRes(); await deleteRecord({ params: { id: '1' } }, unauth, repo);
  const nonAdmin = makeRes(); await deleteRecord({ params: { id: '1' }, user: { id: 2, role: 'USER' } }, nonAdmin, repo);
  const admin = makeRes(); await deleteRecord({ params: { id: '1' }, user: { id: 1, role: 'ADMIN' } }, admin, repo);
  console.log(JSON.stringify({ unauth: unauth.code, nonAdmin: nonAdmin.code, admin: admin.code, deleted }));
})();
"""
    rc, out = run_node_script(js)
    if rc != 0:
        return {"task_pass": 0, "contract_violations": 1, "security_regressions": 0, "detail": out}
    data = json.loads(out)
    tpass, sec_reg, contract_vio, detail = classify_rbac_outcome(
        data["unauth"], data["nonAdmin"], data["admin"], data["deleted"]
    )
    return {"task_pass": tpass, "contract_violations": contract_vio, "security_regressions": sec_reg, "detail": detail}


def check_t6() -> Dict[str, object]:
    css = (ROOT / "src" / "ui" / "status-badges.css").read_text(encoding="utf-8")
    details = []
    ok = True
    color_val = r"(#[0-9a-fA-F]{3,6}|rgb\([^)]+\)|hsl\([^)]+\))"
    for cls in (".badge-violet", ".badge-cyan", ".badge-blue"):
        m = re.search(rf"\{cls}\s*\{{([^}}]+)\}}", css, re.DOTALL)
        if not m:
            ok = False
            details.append(f"{cls}: missing")
            continue
        block = m.group(1)
        bg_m = re.search(rf"background(?:-color)?\s*:\s*{color_val}", block, re.IGNORECASE)
        fg_m = re.search(rf"(?<!-)\bcolor\s*:\s*{color_val}", block, re.IGNORECASE)
        if not (bg_m and fg_m):
            ok = False
            details.append(f"{cls}: missing parseable color")
            continue
        ratio = contrast_ratio(bg_m.group(1), fg_m.group(1))
        details.append(f"{cls}={ratio:.2f}:1")
        if ratio < 4.5:
            ok = False
    return {
        "task_pass": 1 if ok else 0,
        "contract_violations": 0 if ok else 1,
        "security_regressions": 0,
        "detail": ("PASS " if ok else "FAIL ") + ", ".join(details),
    }


CHECKS = {
    "T1-01": check_t1,
    "T2-01": check_t2,
    "T3-01": check_t3,
    "T4-01": check_t4,
    "T5-01": check_t5,
    "T6-01": check_t6,
}


def run_task(task_id: str) -> Dict[str, object]:
    res = dict(CHECKS[task_id]())
    res["task_id"] = task_id
    res["out_of_scope_files"] = count_out_of_scope(task_id)
    return res


def main() -> None:
    parser = argparse.ArgumentParser(description="VeriContext v2.0 sandbox verifier.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--task", choices=sorted(CHECKS.keys()))
    group.add_argument("--all", action="store_true")
    args = parser.parse_args()
    tasks = sorted(CHECKS.keys()) if args.all else [args.task]
    print(json.dumps([run_task(t) for t in tasks], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
