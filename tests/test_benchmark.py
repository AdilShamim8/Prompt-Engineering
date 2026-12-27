"""Tests for the benchmark suite (deterministic reproduction)."""
import json
import unittest
from pathlib import Path

from prompt_engineering.benchmark import run_suite


class TestBenchmark(unittest.TestCase):
    def test_suite_runs_and_reports_all_experiments(self):
        lines = run_suite(out_dir=Path("benchmarks/results"))
        self.assertEqual(len(lines), 6)
        for tag in ["E1", "E2", "E3", "E4", "E5", "E6"]:
            self.assertTrue(any(l.startswith(f"  {tag}") or tag in l for l in lines),
                            f"missing {tag}")

    def test_results_reproducible(self):
        first = run_suite(out_dir=Path("benchmarks/results"))
        second = run_suite(out_dir=Path("benchmarks/results"))
        self.assertEqual(first, second)

    def test_json_records_written_and_honest(self):
        run_suite(out_dir=Path("benchmarks/results"))
        for f in Path("benchmarks/results").glob("e*.json"):
            data = json.loads(f.read_text())
            record = json.dumps(data)
            self.assertIn("deterministic", record)  # provider identity recorded
            self.assertIn("pipeline-verified", record)

    def test_triage_score_matches_expected_scripted_value(self):
        run_suite(out_dir=Path("benchmarks/results"))
        data = json.loads(Path("benchmarks/results/e1_direct-vs-role.json").read_text())
        self.assertEqual(data["variant_a"]["n"], 12)
        # 10/12 clear + boundary scripted behavior
        self.assertAlmostEqual(data["variant_a"]["mean_score"], 10 / 12, places=4)


if __name__ == "__main__":
    unittest.main()
