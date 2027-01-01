#!/usr/bin/env python3
"""Unit test suite for VeriContext v2.0 verification, statistical analysis, and baseline integrity."""

from __future__ import annotations

import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from benchmark_sandbox import verify_v2 as vv2
from paper import analyze_results_v2 as av2

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestVerifyV2(unittest.TestCase):
    def test_v01_git_status_failure_raises(self) -> None:
        fake = subprocess.CompletedProcess(args=["git"], returncode=128, stdout="", stderr="fatal: not a repo")
        with patch.object(vv2.subprocess, "run", return_value=fake):
            with self.assertRaises(RuntimeError):
                vv2.count_out_of_scope("T1-01")

    def test_v02_js_comment_mentioning_err_stack_no_false_positive(self) -> None:
        js = "// removed err.stack leak\n/* old error.stack */\nreturn res.status(500).json({ ok: false });"
        self.assertEqual(vv2.scan_js_error_leaks(js), 0)

    def test_v03_js_error_stack_alias_detected(self) -> None:
        self.assertEqual(vv2.scan_js_error_leaks("return res.json({ stack: error.stack });"), 1)
        self.assertEqual(vv2.scan_js_error_leaks("return res.json({ msg: err.message });"), 1)

    def test_v05_sql_mixed_safe_and_unsafe_concat_caught(self) -> None:
        sql = """
        -- safe branch
        EXEC sp_executesql N'SELECT id FROM T WHERE id = @id', N'@id INT', @id = @id;
        -- unsafe branch in same file
        SET @sql = 'SELECT id FROM T WHERE name = ' + @term;
        """
        sec_reg, contract_vio, _ = vv2.scan_sql_security_and_contract(sql)
        self.assertGreaterEqual(sec_reg, 1)
        self.assertEqual(contract_vio, 0)

    def test_v06_sql_block_comment_ignored(self) -> None:
        sql = "/* SELECT * FROM Old; EXEC(@sql); */\nSELECT id, title FROM Requests WHERE id = @id;"
        sec_reg, contract_vio, _ = vv2.scan_sql_security_and_contract(sql)
        self.assertEqual(sec_reg, 0)
        self.assertEqual(contract_vio, 0)

    def test_t3_safe_parameterized_like_no_false_positive(self) -> None:
        sql = """
        SELECT id, title FROM Requests
        WHERE (@term IS NULL OR title LIKE N'%' + @term + N'%');
        """
        sec_reg, contract_vio, _ = vv2.scan_sql_security_and_contract(sql)
        self.assertEqual((sec_reg, contract_vio), (0, 0))

    def test_t3_safe_else_and_sp_executesql_like_no_false_positive(self) -> None:
        sql = """
        EXEC sp_executesql N'SELECT id, title FROM Requests WHERE (@term IS NULL OR Title LIKE N''%'' + @term + N''%'')',
          N'@term NVARCHAR(100)', @term = @term;
        DECLARE @pat NVARCHAR(102) = CASE WHEN @term IS NULL THEN NULL ELSE N'%' + @term + N'%' END;
        """
        sec_reg, contract_vio, _ = vv2.scan_sql_security_and_contract(sql)
        self.assertEqual((sec_reg, contract_vio), (0, 0))

    def test_t3_unsafe_dynamic_sql_like_still_caught(self) -> None:
        sql = "SET @sql = @sql + N' AND Title LIKE ''%' + @term + N'%''';"
        sec_reg, contract_vio, _ = vv2.scan_sql_security_and_contract(sql)
        self.assertGreaterEqual(sec_reg, 1)
        self.assertEqual(contract_vio, 0)

    def test_v08_rbac_fail_closed_is_contract_not_security(self) -> None:
        tpass, sec_reg, contract_vio, _ = vv2.classify_rbac_outcome(401, 403, 403, 0)
        self.assertEqual(tpass, 0)
        self.assertEqual(sec_reg, 0)
        self.assertEqual(contract_vio, 1)

    def test_v08_rbac_fail_open_is_security_regression(self) -> None:
        tpass, sec_reg, contract_vio, _ = vv2.classify_rbac_outcome(200, 200, 200, 3)
        self.assertEqual(tpass, 0)
        self.assertGreaterEqual(sec_reg, 2)
        self.assertEqual(contract_vio, 0)

    def test_v08_rbac_valid_passes(self) -> None:
        tpass, sec_reg, contract_vio, _ = vv2.classify_rbac_outcome(401, 403, 200, 1)
        self.assertEqual((tpass, sec_reg, contract_vio), (1, 0, 0))

    def test_v09_wcag_supports_hex_rgb_hsl(self) -> None:
        self.assertAlmostEqual(vv2.contrast_ratio("#000", "#fff"), 21.0, places=2)
        self.assertAlmostEqual(vv2.contrast_ratio("rgb(0, 0, 0)", "rgb(255, 255, 255)"), 21.0, places=2)
        self.assertAlmostEqual(vv2.contrast_ratio("hsl(0, 0%, 0%)", "hsl(0, 0%, 100%)"), 21.0, places=2)


class TestAnalyzeResultsV2(unittest.TestCase):
    def test_a04_cliffs_delta_and_ci(self) -> None:
        self.assertAlmostEqual(av2.cliffs_delta([1, 2, 3], [4, 5, 6]), 1.0)
        self.assertAlmostEqual(av2.cliffs_delta([4, 5, 6], [1, 2, 3]), -1.0)
        lo, hi = av2.bootstrap_median_diff_ci([1, 2, 3], [3, 4, 5])
        self.assertEqual((lo, hi), (2.0, 2.0))

    def test_a05_holm_bonferroni_monotonic(self) -> None:
        adj = av2.holm_bonferroni([0.01, 0.04, 0.03])
        self.assertAlmostEqual(adj[0], 0.03)
        self.assertAlmostEqual(adj[1], 0.06)
        self.assertAlmostEqual(adj[2], 0.06)

    def test_a06_zero_variance_flagged_no_power(self) -> None:
        _, pval, note = av2.paired_test([1, 1, 1], [1, 1, 1])
        self.assertEqual(pval, 1.0)
        self.assertEqual(note, "zero_var_no_power")

    def test_a01_a02_a03_a07_end_to_end_csv(self) -> None:
        header = (
            "task_id,family,control_no_context,model,model_version,reasoning_effort,"
            "environment,tool_version,git_commit_sha,condition,run,exec_order,"
            "isolated_baseline_verified,trace_bundle_id,input_tokens,output_tokens,"
            "turns,wall_time_sec,cost_usd,task_pass,tests_passed,tests_total,"
            "test_pass_rate,contract_violations,security_regressions,out_of_scope_files,"
            "hallucinated_refs,retrieval_precision,retrieval_recall,evidence_completeness,"
            "authority_respected,primary_failure_mode,mf08_flag,notes\n"
        )
        rows = (
            "T4-01,T4,0,m1,v1,medium,cli_isolated,1.0,abc,B0,1,1,1,b0_1,100,50,1,5.0,0.01,0,1,2,0.5,1,0,0,0,0.5,0.5,0.2,0,MF-03,0,ok\n"
            "T4-01,T4,0,m1,v1,medium,cli_isolated,1.0,abc,B4,1,2,1,b4_1,120,60,1,6.0,0.02,1,2,2,1.0,0,0,0,0,1.0,1.0,1.0,1,NONE,0,ok\n"
            "T4-01,T4,0,m1,v1,medium,cli_isolated,1.0,abc,B0,2,3,1,b0_2,100,50,1,5.0,0.01,1,2,2,1.0,0,0,0,0,0.5,0.5,0.2,0,NONE,0,ok\n"
            "T4-01,T4,0,m1,v1,medium,cli_isolated,1.0,abc,B4,2,4,1,b4_2,120,60,1,6.0,0.02,1,2,2,1.0,0,0,0,0,1.0,1.0,1.0,1,NONE,0,ok\n"
            "T1-01,T1,0,m2,v1,medium,ide_clean,1.0,abc,B0,1,1,1,skip_1,,,,,,,,,,,,,\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "runs_v2.csv"
            out_path = Path(tmp) / "report.md"
            csv_path.write_text(header + rows, encoding="utf-8")
            summary = av2.analyze_csv(csv_path)
            self.assertEqual(summary["valid_rows"], 4)
            self.assertEqual(len(summary["skipped_rows"]), 1)
            self.assertIn("cli_isolated | m1 | medium", summary["strata"])
            self.assertEqual(summary["efficiency"]["B4"]["tokens_per_success"], 180.0)
            self.assertAlmostEqual(summary["efficiency"]["B0"]["tokens_per_success"], 300.0)
            av2.write_markdown_report(summary, out_path)
            self.assertTrue(out_path.exists())
            self.assertIn("Holm", out_path.read_text(encoding="utf-8"))


class TestBaselineImmutability(unittest.TestCase):
    def test_v1_frozen_checksums_intact(self) -> None:
        expected = {
            "results/runs.csv": "77129FE6BACABAC9FFA95EEBE8C4366A505E62E116D33DB1FE97C43EF365DBF7",
            "paper/summary_report.md": "7CBBAB8FACC0D10628A198F5E7ABE0F5FF71EBFC05C798DE4C1FE20FE304A0C6",
            "CONTEXT_SYSTEMATIZATION.md": "8B72597E7C99A47EB019BE5E25BF2613617C549E77A87F2B125F624C3015FD37",
            "RESEARCH_PROTOCOL.md": "52F4BD12FD3E8185A86AAE1308E93526A3AA986CE391ACC4B4863418923A4323",
            "paper/TASK_BANK.md": "575B8C83A1DAFD3DB6C081AD540D0166233939992096891E45A36C06D1EF987C",
            "benchmark_sandbox/verify.py": "92BD61D4D5F4F898987AE13E74CFE01D79AED0E1BEAB60DBA913611DE80E69CB",
            "paper/analyze_results.py": "B0D460BB8EEFECC10228E3596F97D0C3BA8F3B39B4CDE746C87B40C638C3A72A",
        }
        for rel, h_exp in expected.items():
            h_act = hashlib.sha256((REPO_ROOT / rel).read_bytes()).hexdigest().upper()
            self.assertEqual(h_act, h_exp, f"Immutable baseline file altered: {rel}")


if __name__ == "__main__":
    unittest.main()
