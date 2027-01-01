#!/usr/bin/env python3
"""Unit and forensic tests for Phase 5 calibration and statistical power tooling."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from benchmark_sandbox import calibration_runner as cr
from paper import power_analysis_v2 as pa


class TestPowerAnalysisV2(unittest.TestCase):
    def test_continuous_sample_size_monotonic_with_effect_and_alpha(self) -> None:
        n_small = pa.paired_continuous_sample_size(0.30, alpha=0.05, power=0.80)
        n_med = pa.paired_continuous_sample_size(0.50, alpha=0.05, power=0.80)
        n_large = pa.paired_continuous_sample_size(0.80, alpha=0.05, power=0.80)
        self.assertGreater(n_small, n_med)
        self.assertGreater(n_med, n_large)
        n_holm = pa.paired_continuous_sample_size(0.50, alpha=0.01, power=0.80)
        self.assertGreater(n_holm, n_med)

    def test_mcnemar_sample_size_monotonic(self) -> None:
        n_moderate = pa.mcnemar_sample_size(0.30, 3.0, alpha=0.05, power=0.80)
        n_strong = pa.mcnemar_sample_size(0.30, 5.0, alpha=0.05, power=0.80)
        self.assertGreater(n_moderate, n_strong)
        with self.assertRaises(ValueError):
            pa.mcnemar_sample_size(0.30, 1.0)

    def test_v1_pilot_triggers_ceiling_effect(self) -> None:
        res = pa.detect_ceiling_effect(baseline_pass=12, total_pairs=12)
        self.assertTrue(res["ceiling_effect_detected"])
        self.assertEqual(res["baseline_rate"], 1.0)

    def test_non_ceiling_rate_passes(self) -> None:
        res = pa.detect_ceiling_effect(baseline_pass=8, total_pairs=12)
        self.assertFalse(res["ceiling_effect_detected"])


class TestCalibrationRunner(unittest.TestCase):
    def test_isolation_detects_ancestor_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            child = root / "nested" / "b0_run"
            child.mkdir(parents=True)
            (root / "AGENTS.md").write_text("# leak", encoding="utf-8")
            leaks = cr.check_directory_isolation(child)
            self.assertEqual(len(leaks), 1)
            self.assertTrue(leaks[0].endswith("AGENTS.md"))

    def test_isolation_clean_directory_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            child = Path(tmp) / "clean_b0"
            child.mkdir()
            self.assertEqual(cr.check_directory_isolation(child), [])

    def test_schedule_deterministic_and_balanced(self) -> None:
        tasks = ["T1-01", "T2-02", "T3-01", "T4-01", "T5-01", "T6-01"]
        s1 = cr.build_counterbalanced_schedule(tasks, runs_per_cell=2, seed=2026)
        s2 = cr.build_counterbalanced_schedule(tasks, runs_per_cell=2, seed=2026)
        self.assertEqual(s1, s2)
        self.assertEqual(len(s1), len(tasks) * 5 * 2)
        for cond in cr.CONDITIONS:
            self.assertEqual(sum(1 for r in s1 if r["condition"] == cond), len(tasks) * 2)

    def test_trace_bundle_scaffold_contains_all_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bdir = cr.scaffold_trace_bundle(Path(tmp), "T4-01_B4_r1", {"condition": "B4"})
            for fname in (
                "metadata.json",
                "prompt.txt",
                "retrieved_sources.json",
                "diff.patch",
                "verifier_output.json",
                "agent_final.md",
            ):
                self.assertTrue((bdir / fname).exists(), f"Missing {fname}")


if __name__ == "__main__":
    unittest.main()
