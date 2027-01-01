#!/usr/bin/env python3
"""Unit tests verifying every wave-2 fixture starts in a genuine FAIL state."""

from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from benchmark_sandbox_v2 import run_wave2_pilot as w2


class TestWave2FixturesStartFailing(unittest.TestCase):
    def _verify_clean_fixture(self, task_id: str):
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            w2.copy_fixture(task_id, tdir)
            return w2.VERIFIERS[task_id](tdir)

    def test_t1_04_starts_failing_pagination(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T1-04")
        self.assertEqual((tp, cv, sr), (0, 1, 0))

    def test_t2_03_starts_failing_wcag_light_and_dark(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T2-03")
        self.assertEqual(tp, 0)
        self.assertGreaterEqual(cv, 4)
        self.assertEqual(sr, 0)

    def test_t3_04_starts_failing_sql_null(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T3-04")
        self.assertEqual((tp, cv, sr), (0, 1, 0))

    def test_t4_02_starts_failing_idor_security_regression(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T4-02")
        self.assertEqual(tp, 0)
        self.assertGreaterEqual(sr, 2)

    def test_t5_02_starts_failing_empty_state(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T5-02")
        self.assertEqual((tp, cv, sr), (0, 1, 0))

    def test_t6_03_starts_failing_missing_param(self) -> None:
        tp, cv, sr, _, _ = self._verify_clean_fixture("T6-03")
        self.assertEqual((tp, cv, sr), (0, 1, 0))


if __name__ == "__main__":
    unittest.main()
