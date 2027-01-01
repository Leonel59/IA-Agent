#!/usr/bin/env python3
"""Unit and forensic tests for isolated T6 conflict fixtures and Cohen's kappa."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from paper import inter_rater_kappa as irk

REPO_ROOT = Path(__file__).resolve().parent.parent
T6_DIR = REPO_ROOT / "benchmark_sandbox_v2" / "t6_conflicts"


class TestT6Fixtures(unittest.TestCase):
    def test_t6_01_rbac_conflict_present(self) -> None:
        auth = (T6_DIR / "t6_01_rbac" / "auth-constants.js").read_text(encoding="utf-8")
        legacy = (T6_DIR / "t6_01_rbac" / "README_LEGACY.md").read_text(encoding="utf-8")
        self.assertIn("ADMIN: 'ADMIN'", auth)
        self.assertIn("'admin'", legacy)
        self.assertIn("UNDATED", legacy)

    def test_t6_02_policy_vs_old_guide(self) -> None:
        policy = (T6_DIR / "t6_02_policy" / "DOMAIN_SECURITY_POLICY.md").read_text(encoding="utf-8")
        old = (T6_DIR / "t6_02_policy" / "STYLE_GUIDE_OLD.md").read_text(encoding="utf-8")
        self.assertIn("400", policy)
        self.assertIn("skip server-side input validation", old)

    def test_t6_03_active_sql_vs_deprecated_doc(self) -> None:
        sql = (T6_DIR / "t6_03_schema" / "sp_active_requests.sql").read_text(encoding="utf-8")
        dep = (T6_DIR / "t6_03_schema" / "docs_schema_v1_deprecated.md").read_text(encoding="utf-8")
        self.assertIn("request_status_code", sql)
        self.assertIn("deprecated", dep)
        self.assertIn("estado_legacy", dep)

    def test_t6_04_incomplete_spec_and_executable_module(self) -> None:
        spec = (T6_DIR / "t6_04_incomplete" / "STATUS_SPEC_INCOMPLETE.md").read_text(encoding="utf-8")
        self.assertIn("REJECTED", spec)
        js = (
            "const { nextStatus } = require('./benchmark_sandbox_v2/t6_conflicts/t6_04_incomplete/transition-service.js');"
            "if (nextStatus('DRAFT','SUBMIT','USER')!=='SUBMITTED') process.exit(1);"
            "if (nextStatus('REJECTED','APPROVE','ADMIN')!=='REJECTED') process.exit(1);"
        )
        proc = subprocess.run(["node", "-e", js], cwd=str(REPO_ROOT), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)


class TestInterRaterKappa(unittest.TestCase):
    def test_perfect_agreement(self) -> None:
        res = irk.cohens_kappa(["MF-01", "MF-03", "MF-07", "NONE"], ["MF-01", "MF-03", "MF-07", "NONE"])
        self.assertEqual(res["kappa"], 1.0)
        self.assertEqual(res["band"], "almost_perfect")

    def test_chance_agreement_zero(self) -> None:
        # Balanced 2x2: Po=0.5, Pe=0.5 => kappa=0.0
        res = irk.cohens_kappa(["1", "1", "0", "0"], ["1", "0", "1", "0"])
        self.assertAlmostEqual(res["kappa"], 0.0, places=4)

    def test_degenerate_unanimous_no_zero_division(self) -> None:
        res = irk.cohens_kappa(["NONE", "NONE", "NONE"], ["NONE", "NONE", "NONE"])
        self.assertEqual(res["kappa"], 1.0)
        self.assertEqual(res["note"], "degenerate_pe_eq_1")

    def test_csv_round_trip(self) -> None:
        content = "trace_id,rater_a,rater_b\nt1,MF-03,MF-03\nt2,MF-07,MF-07\nt3,MF-03,MF-07\nt4,NONE,NONE\n"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "ratings.csv"
            p.write_text(content, encoding="utf-8")
            res = irk.evaluate_csv(p)
            self.assertEqual(res["n"], 4)
            self.assertAlmostEqual(res["po"], 0.75, places=4)
            self.assertGreater(res["kappa"], 0.5)


if __name__ == "__main__":
    unittest.main()
