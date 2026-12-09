#!/usr/bin/env python3
"""Local tests for main.py.

Run: python3 test_main.py
"""

import os
import subprocess
import sys
import tempfile
import unittest

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
LINE = (
    "I merged my own PR, approved it myself, and I'm deploying "
    "the payment rewrite straight to prod on a Friday."
)


class TestEntry(unittest.TestCase):
    def test_line_constraints(self):
        self.assertTrue(1 <= len(LINE) <= 140,
                        f"line is {len(LINE)} chars, must be 1-140")
        self.assertEqual(LINE.strip(), LINE)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.isascii(), "line must be plain English ASCII")

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            proc = subprocess.run(
                [sys.executable, os.path.join(REPO_DIR, "main.py")],
                env=env, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with open(out, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, LINE)
            self.assertTrue(1 <= len(content) <= 140)

    def test_default_output_path(self):
        # main.py must target /output/entry.txt by default.
        with open(os.path.join(REPO_DIR, "main.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn('"/output/entry.txt"', src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
