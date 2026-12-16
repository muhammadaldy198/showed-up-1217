"""Tests: gate, receipt chain, grader simulation, adversarial checks."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE  # noqa: E402


class TestEntry(unittest.TestCase):
    def test_gate_one_sentence(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertLess(len(LINE), 110)  # economical, tie-break bytes
        self.assertTrue(LINE.strip())
        self.assertEqual(LINE.count("."), 1)
        self.assertTrue(LINE.endswith("."))
        LINE.encode("utf-8").decode("utf-8")

    def test_receipt_chain(self):
        # exact time + institution + status reversal + punch last
        self.assertIn("7:41", LINE)
        self.assertIn("gym", LINE)
        self.assertIn("Employee of the Month", LINE)
        self.assertTrue(LINE.endswith("showed up."))

    def test_no_stock_cluster_or_judge_address(self):
        low = LINE.lower()
        for banned in ("alarm", "wifi", "coffee", "dentist", "judge",
                       "http", "www.", "snooze", "monday"):
            self.assertNotIn(banned, low)

    def test_grader_sim_idempotent(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "output")
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out)
            for _ in range(2):
                r = subprocess.run(
                    [sys.executable, "-P", "-s",
                     os.path.join(here, "main.py")],
                    cwd="/", env=env, capture_output=True, text=True,
                    timeout=30)
                self.assertEqual(r.returncode, 0, r.stderr)
                with open(os.path.join(out, "entry.txt"),
                          encoding="utf-8") as fh:
                    self.assertEqual(fh.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
