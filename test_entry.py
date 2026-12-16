import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = (
    "Coat-Check Day: hand your coat to nobody, keep ticket No. 7, "
    "and claim it at 9:47 like a total stranger."
)


class EntryTest(unittest.TestCase):
    def run_entry(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
            cwd="/", env=env, check=True, timeout=60,
        )
        with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
            return f.read()

    def test_gate_and_exact_text(self):
        with tempfile.TemporaryDirectory() as d:
            text = self.run_entry(d)
        self.assertEqual(text, EXPECTED)
        self.assertTrue(1 <= len(text) <= 140)
        self.assertTrue(text.strip())
        self.assertIn("Coat-Check Day:", text)

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            first = self.run_entry(d)
            second = self.run_entry(d)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
