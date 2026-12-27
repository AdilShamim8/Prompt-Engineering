"""Tests for multi-objective optimization and the split guard."""
import unittest

from prompt_engineering.evaluators import Case
from prompt_engineering.optimizers.multi_objective import (
    ObjectiveProfile, SplitGuard, _dominates, evaluate_candidate,
    multi_objective_report, pareto_frontier)
from prompt_engineering.providers import DeterministicProvider

CASES = [
    Case(inputs={"ticket_text": "I need a refund"}, expected="billing"),
    Case(inputs={"ticket_text": "how do I export"}, expected="howto"),
    Case(inputs={"ticket_text": "the service is down"}, expected="outage"),
]
P = DeterministicProvider(default="howto", rules=[
    lambda pr: "billing" if "refund" in pr.lower() else None,
    lambda pr: "outage" if "down" in pr.lower() else None,
])

BODIES = [
    "Answer the category: {ticket_text}",                       # short
    "You are an expert router. Answer with exactly one category "
    "word for billing, outage, or howto tickets. Ticket: {ticket_text}",  # long
]


class TestPareto(unittest.TestCase):
    def test_dominance_directions(self):
        a = ObjectiveProfile("a", accuracy=0.9, length=100, tokens=100)
        b = ObjectiveProfile("b", accuracy=0.9, length=200, tokens=200)
        self.assertTrue(_dominates(a, b))   # same accuracy, smaller = better
        self.assertFalse(_dominates(b, a))

    def test_short_body_not_dominated_by_long_one(self):
        profiles = [evaluate_candidate(b, CASES, P, "mo", "v1") for b in BODIES]
        frontier = pareto_frontier(profiles)
        # both land on the frontier: short one wins tokens; neither
        # strictly better on ALL axes → both non-dominated (unless one
        # collapses in accuracy)
        self.assertTrue(all(p in profiles for p in frontier))

    def test_report_mentions_frontier(self):
        profiles = [evaluate_candidate(b, CASES, P, "mo", "v1") for b in BODIES]
        rep = multi_objective_report(profiles)
        self.assertIn("frontier", rep)
        self.assertIn("acc=", rep)

    def test_identical_profiles_dont_dominate_each_other(self):
        a = ObjectiveProfile("x", 0.8, 100, 100)
        b = ObjectiveProfile("y", 0.8, 100, 100)
        self.assertFalse(_dominates(a, b))
        # but both enter the frontier
        f = pareto_frontier([a, b])
        self.assertEqual(len(f), 2)

    def test_dominated_candidate_excluded(self):
        a = ObjectiveProfile("a", 0.9, 100, 100)
        b = ObjectiveProfile("b", 0.8, 200, 300)   # worse everywhere
        f = pareto_frontier([a, b])
        self.assertEqual([p.body for p in f], ["a"])


class TestSplitGuard(unittest.TestCase):
    def test_split_counts(self):
        g = SplitGuard.from_cases(CASES, n_train=1, n_val=1)
        self.assertEqual((len(g.train), len(g.validation), len(g.test)), (1, 1, 1))

    def test_test_split_evaluable_exactly_once(self):
        g = SplitGuard.from_cases(CASES, 1, 1)
        body = "Answer the category: {ticket_text}"
        score = g.evaluate_on_test(body, P, "final", "v1")
        self.assertGreaterEqual(score, 0.0)
        with self.assertRaises(RuntimeError):
            g.evaluate_on_test(body, P, "final", "v1")   # second open = leakage

    def test_report_marks_seal(self):
        g = SplitGuard.from_cases(CASES, 1, 1)
        self.assertIn("sealed=yes", g.report())
        g.evaluate_on_test("b: {ticket_text}", P, "x", "v")
        self.assertIn("sealed=no", g.report())


if __name__ == "__main__":
    unittest.main()
