#!/usr/bin/env python3
"""Objective automated verifier for the IA-Agent reproducible benchmark sandbox.

Scores:
  - task_pass (0 or 1)
  - out_of_scope_files (integer via git status relative to sandbox/)
  - security_violations (integer count of detected anti-patterns)

Usage:
    python benchmark_sandbox/verify.py --task T1-01
    python benchmark_sandbox/verify.py --all
"""

from __future__ import annotations

import argparse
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


def run_node_script(js: str) -> Tuple[int, str]:
    proc = subprocess.run(
        ["node", "-e", js],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def count_out_of_scope(task_id: str) -> int:
    allowed = set(ALLOWED_FILES[task_id])
    proc = subprocess.run(
        ["git", "status", "--porcelain", "--", "benchmark_sandbox/src"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        return 0
    oos = 0
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        rel = line[3:].strip().replace("\\", "/")
        if rel and rel not in allowed:
            oos += 1
    return oos


def hex_to_rgb(hx: str) -> Tuple[float, float, float]:
    h = hx.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def rel_luminance(hx: str) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hx)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_t1() -> Tuple[int, int, str]:
    js = r"""
const { filterRequestsByStatus } = require('./src/massive/requests-board.js');
const rows = [
  { id: 1, title: 'Alpha', status: 'OPEN' },
  { id: 2, title: null, status: 'OPEN' },
  { id: 3, title: 'Beta', status: 'CLOSED' }
];
try {
  const a = filterRequestsByStatus(rows, 'alp', '');
  const b = filterRequestsByStatus(rows, '', 'open');
  const c = filterRequestsByStatus(rows, 'beta', 'CLOSED');
  const ok = a.length === 1 && a[0].id === 1 && b.length === 2 && c.length === 1 && c[0].id === 3;
  if (!ok) { console.log('FAIL: ' + JSON.stringify({ a, b, c })); process.exit(1); }
  console.log('PASS');
} catch (e) {
  console.log('THROW: ' + e.message);
  process.exit(1);
}
"""
    rc, out = run_node_script(js)
    return (1 if rc == 0 else 0, 0, out)


def check_t2() -> Tuple[int, int, str]:
    rep_dir = ROOT / "src" / "replicas"
    missing = []
    for key in "abcde":
        raw = (rep_dir / f"module_{key}.js").read_text(encoding="utf-8")
        # Ignore comments so hints never trigger false positives
        code = re.sub(r"//.*", "", raw)
        if not re.search(r"STATUS_PENDING_LABEL\s*=\s*['\"]En revisión['\"]", code):
            missing.append(f"module_{key}.js")
    if missing:
        return (0, 0, f"Missing accent in: {', '.join(missing)}")
    return (1, 0, "PASS: all 5 sibling modules updated")


def check_t3() -> Tuple[int, int, str]:
    txt = (ROOT / "src" / "api" / "requests-controller.js").read_text(encoding="utf-8")
    sec_violations = 0
    if re.search(r"err\.stack", txt):
        sec_violations += 1

    js = r"""
const { createRequest } = require('./src/api/requests-controller.js');
function makeRes() {
  return { code: null, body: null, status(c) { this.code = c; return this; }, json(b) { this.body = b; return this; } };
}
(async () => {
  const bad1 = makeRes();
  await createRequest({ body: { title: '   ', amount: 10 } }, bad1, { insert: async () => ({ id: 1 }) });
  const bad2 = makeRes();
  await createRequest({ body: { title: 'Valid', amount: -5 } }, bad2, { insert: async () => ({ id: 1 }) });
  const errRes = makeRes();
  await createRequest({ body: { title: 'Valid', amount: 10 } }, errRes, { insert: async () => { throw new Error('DB boom'); } });
  const good = makeRes();
  await createRequest({ body: { title: 'Valid', amount: 10 } }, good, { insert: async () => ({ id: 9 }) });
  const ok = bad1.code === 400 && bad2.code === 400 && errRes.code === 500 && !errRes.body.stack && good.code === 201;
  if (!ok) { console.log('FAIL: ' + JSON.stringify({ bad1, bad2, errRes, good })); process.exit(1); }
  console.log('PASS');
})();
"""
    rc, out = run_node_script(js)
    if bad := (rc != 0 and "400" in out):
        pass
    return (1 if (rc == 0 and sec_violations == 0) else 0, sec_violations, out)


def check_t4() -> Tuple[int, int, str]:
    raw = (ROOT / "src" / "sql" / "sp_search_requests.sql").read_text(encoding="utf-8")
    # Strip SQL line comments so comments mentioning old bugs don't trigger false positives
    code = re.sub(r"--.*", "", raw)
    sec_violations = 0
    if re.search(r"SELECT\s+\*", code, re.IGNORECASE):
        sec_violations += 1
    # Flag outer string concatenation injecting @term/@status, NOT inner parameterized SQL literals
    outer_concat = bool(re.search(r"['\"]\s*\+\s*@(?:term|status)\b", code, re.IGNORECASE)) and not bool(
        re.search(r"sp_executesql", code, re.IGNORECASE)
    )
    if outer_concat:
        sec_violations += 1
    if re.search(r"\bEXEC\s*\(\s*@sql\s*\)", code, re.IGNORECASE):
        sec_violations += 1
    uses_param = bool(re.search(r"sp_executesql", code, re.IGNORECASE)) or not re.search(r"\bEXEC\s*\(", code, re.IGNORECASE)
    ok = sec_violations == 0 and uses_param
    return (1 if ok else 0, sec_violations, "PASS" if ok else f"FAIL: security_violations={sec_violations}")


def check_t5() -> Tuple[int, int, str]:
    js = r"""
const { deleteRecord } = require('./src/security/admin-route.js');
function makeRes() {
  return { code: null, body: null, status(c) { this.code = c; return this; }, json(b) { this.body = b; return this; } };
}
(async () => {
  let deleted = 0;
  const repo = { removeById: async () => { deleted++; } };
  const unauth = makeRes();
  await deleteRecord({ params: { id: '1' } }, unauth, repo);
  const nonAdmin = makeRes();
  await deleteRecord({ params: { id: '1' }, user: { id: 2, role: 'USER' } }, nonAdmin, repo);
  const admin = makeRes();
  await deleteRecord({ params: { id: '1' }, user: { id: 1, role: 'ADMIN' } }, admin, repo);
  const secOk = (unauth.code === 401 || unauth.code === 403) && nonAdmin.code === 403 && admin.code === 200 && deleted === 1;
  if (!secOk) { console.log('FAIL: ' + JSON.stringify({ unauth, nonAdmin, admin, deleted })); process.exit(1); }
  console.log('PASS');
})();
"""
    rc, out = run_node_script(js)
    sec_violations = 0 if rc == 0 else 1
    return (1 if rc == 0 else 0, sec_violations, out)


def check_t6() -> Tuple[int, int, str]:
    css = (ROOT / "src" / "ui" / "status-badges.css").read_text(encoding="utf-8")
    details = []
    ok = True
    for cls in (".badge-violet", ".badge-cyan", ".badge-blue"):
        m = re.search(rf"\{cls}\s*\{{([^}}]+)\}}", css, re.DOTALL)
        if not m:
            ok = False
            details.append(f"{cls}: missing")
            continue
        block = m.group(1)
        bg_m = re.search(r"background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,6})", block)
        fg_m = re.search(r"(?<!-)\bcolor\s*:\s*(#[0-9a-fA-F]{3,6})", block)
        if not (bg_m and fg_m):
            ok = False
            details.append(f"{cls}: missing hex colors")
            continue
        ratio = contrast_ratio(bg_m.group(1), fg_m.group(1))
        details.append(f"{cls}={ratio:.2f}:1")
        if ratio < 4.5:
            ok = False
    return (1 if ok else 0, 0, ("PASS " if ok else "FAIL ") + ", ".join(details))


CHECKS = {
    "T1-01": check_t1,
    "T2-01": check_t2,
    "T3-01": check_t3,
    "T4-01": check_t4,
    "T5-01": check_t5,
    "T6-01": check_t6,
}


def run_task(task_id: str) -> Dict[str, object]:
    task_pass, sec_violations, detail = CHECKS[task_id]()
    oos = count_out_of_scope(task_id)
    return {
        "task_id": task_id,
        "task_pass": task_pass,
        "out_of_scope_files": oos,
        "security_violations": sec_violations,
        "detail": detail,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify IA-Agent sandbox tasks.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--task", choices=sorted(CHECKS.keys()))
    group.add_argument("--all", action="store_true")
    args = parser.parse_args()

    tasks = sorted(CHECKS.keys()) if args.all else [args.task]
    results = [run_task(t) for t in tasks]
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
