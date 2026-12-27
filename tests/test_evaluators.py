"""Unit tests for metrics and the experiment harness."""
import unittest

from prompt_engineering.evaluators import (
    Case, exact_match, contains, json_valid, json_field_match, set_f1,
    run_experiment)
from prompt_engineering.providers import DeterministicProvider
from prompt_engineering.registry import PromptVersion


class TestMetrics(unittest.TestCase):
    def test_exact_match_strips_whitespace(self):
        self.assertEqual(exact_match("billing", "  billing  "), 1.0)
        self.assertEqual(exact_match("billing", "outage"), 0.0)

    def test_contains_substring_grounding(self):
        self.assertEqual(contains("2026", "Reported 2026 revenue"), 1.0)
        self.assertEqual(contains("2027", "Reported 2026 revenue"), 0.0)

    def test_json_valid_format_only(self):
        self.assertEqual(json_valid('{"a": 1}'), 1.0)
        self.assertEqual(json_valid('{"a":'), 0.0)

    def test_json_field_match(self):
        self.assertEqual(json_field_match("billing",
            '{"category": "billing"}', "category"), 1.0)
        self.assertEqual(json_field_match("billing",
            '{"category": "outage"}', "category"), 0.0)
        self.assertEqual(json_field_match("billing", "not json", "category"), 0.0)

    def test_set_f1_extraction_scoring(self):
        self.assertEqual(set_f1("a, b, c", "a, b, c"), 1.0)
        # 2 of 3 right: tp=2, p=r=2/3 → 2/3
        self.assertAlmostEqual(set_f1("a, b, c", "a, b, d"), 2 / 3)
        self.assertEqual(set_f1("a", ""), 0.0)
        self.assertEqual(set_f1("", ""), 1.0)  # both empty


class TestExperiment(unittest.TestCase):
    def _prompt(self):
        return PromptVersion(
            prompt_id="t", version="1.0",
            body="Classify the ticket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def test_run_experiment_scores_and_records(self):
        provider = DeterministicProvider(
            default="howto",
            rules=[lambda pr: "billing" if "refund" in pr else None])
        cases = [Case(inputs={"ticket_text": "refund failed"}, expected="billing"),
                 Case(inputs={"ticket_text": "service down"}, expected="billing"),
                 Case(inputs={"ticket_text": "export csv"}, expected="howto")]
        res = run_experiment(self._prompt(), cases, provider,
                             dataset_version="triage@2026-12-27")
        self.assertEqual(res.n, 3)
        # case 2 returns default "howto" but expected "billing" → miss
        self.assertAlmostEqual(res.mean_score, 2 / 3, places=4)
        self.assertIn("N=3", res.score_line)
        self.assertIn("pipeline-verified", res.notes)
        self.assertEqual(res.dataset_version, "triage@2026-12-27")

    def test_failure_counted_not_swallowed(self):
        provider = DeterministicProvider(default="wrong")
        cases = [Case(inputs={"ticket_text": "x"}, expected="billing")]
        res = run_experiment(self._prompt(), cases, provider)
        self.assertEqual(res.failures, 1)
        self.assertEqual(res.mean_score, 0.0)

    def test_render_failure_recorded(self):
        provider = DeterministicProvider(default="x")
        cases = [Case(inputs={"wrong_var": "x"}, expected="billing")]
        res = run_experiment(self._prompt(), cases, provider)
        self.assertEqual(res.failures, 1)
        self.assertIn("render", res.case_results[0].failure)

    def test_by_category_breakdown(self):
        provider = DeterministicProvider(
            default="howto",
            rules=[lambda pr: "billing" if "refund" in pr else None])
        cases = [Case(inputs={"ticket_text": "refund a"}, expected="billing", category="clear"),
                 Case(inputs={"ticket_text": "refund b"}, expected="howto", category="boundary"),
                 Case(inputs={"ticket_text": "how to x"}, expected="howto", category="clear")]
        res = run_experiment(self._prompt(), cases, provider)
        self.assertEqual(res.by_category["clear"], 1.0)
        self.assertEqual(res.by_category["boundary"], 0.0)

    def test_unknown_metric_rejected(self):
        provider = DeterministicProvider(default="x")
        with self.assertRaises(ValueError):
            run_experiment(self._prompt(), [Case(inputs={"ticket_text": "x"}, expected="y")],
                           provider, metric="nope")


if __name__ == "__main__":
    unittest.main()
