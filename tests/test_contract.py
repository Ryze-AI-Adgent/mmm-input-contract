from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ContractTest(unittest.TestCase):
    def run_contract(self, observation="observations", mapping="channel_map"):
        return subprocess.run(
            [sys.executable, "contract.py", "examples/calendar.csv",
             f"examples/{mapping}.csv", f"examples/{observation}.csv",
             "--geos", "north", "south"],
            cwd=ROOT, capture_output=True, text=True,
        )

    def test_complete_grid(self):
        result = self.run_contract()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("16/16", result.stdout)

    def test_missing_cell(self):
        result = self.run_contract("observations_missing")
        self.assertEqual(result.returncode, 1)
        self.assertIn("MISSING_CELL south/2026-03-23/video", result.stderr)

    def test_duplicate_cell(self):
        result = self.run_contract("observations_duplicate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("DUPLICATE_CELL north/2026-03-02/search", result.stderr)

    def test_unmapped_channel(self):
        result = self.run_contract(mapping="channel_map_unmapped")
        self.assertEqual(result.returncode, 1)
        self.assertIn("UNMAPPED_CHANNEL channel=search", result.stderr)
