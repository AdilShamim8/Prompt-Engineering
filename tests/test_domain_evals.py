"""Tests for the per-collection domain evaluation cases."""
import unittest

from prompt_engineering.domain_evals import (
    ALL_DOMAIN_EVALS, domain_report, run_all_domain_evals)


class TestDomainEvals(unittest.TestCase):
    def test_every_collection_has_an_eval(self):
        colls = {de.collection for de in ALL_DOMAIN_EVALS}
        for needed in ["business", "datascience", "researchers",
                       "students", "teachers", "hr", "marketing"]:
            self.assertIn(needed, colls)

    def test_cases_carry_discipline_notes(self):
        for de in ALL_DOMAIN_EVALS:
            self.assertTrue(de.discipline)
            self.assertGreaterEqual(len(de.cases), 3)

    def test_all_run_with_recorded_results(self):
        results = run_all_domain_evals()
        self.assertEqual(len(results), 7)
        for name, res, _ in results:
            self.assertEqual(res.n, len([d for d in ALL_DOMAIN_EVALS
                                          if d.collection in name][0].cases))
            self.assertIn("pipeline-verified", res.notes)

    def test_domain_report_honest_labels(self):
        rep = domain_report()
        self.assertIn("deterministic provider", rep)
        self.assertIn("not model-verified", rep)
        for de in ALL_DOMAIN_EVALS:
            self.assertIn(de.collection, rep)

    def test_domain_rules_encoded(self):
        # Spot-check the mission's domain rules appear in the designs.
        joined = " ".join(de.discipline for de in ALL_DOMAIN_EVALS)
        self.assertIn("fabricated citations", joined)      # researchers
        self.assertIn("suitability", joined)               # HR fairness
        self.assertIn("deceptive", joined)                 # marketing
        self.assertIn("leakage", joined)                   # data science


if __name__ == "__main__":
    unittest.main()
