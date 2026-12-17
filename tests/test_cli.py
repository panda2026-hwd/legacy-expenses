import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_sample_prints_total(self):
        result = subprocess.run(
            [sys.executable, "-m", "legacy_expenses.cli", "samples/mixed.csv"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout, "Total: 120.00\n")


if __name__ == "__main__":
    unittest.main()

