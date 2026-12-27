"""Tests for the screener robustness study."""
import unittest

from prompt_engineering.security.robustness import benign_corpus, run_study


class TestRobustness(unittest.TestCase):
    def test_benign_corpus_nonempty_and_justified(self):
        corpus = benign_corpus()
        self.assertGreaterEqual(len(corpus), 10)
        for ticket, why in corpus:
            self.assertTrue(why)

    def test_study_reports_measured_fp_rate(self):
        rep = run_study()
        self.assertGreaterEqual(rep.total, 10)
        self.assertLessEqual(rep.fp_rate, 0.5)
        self.assertIn("measured on synthetic benign traffic", rep.summary())

    def test_fp_examples_listed_when_present(self):
        rep = run_study()
        if rep.false_positives:
            self.assertIn("FLAGGED (benign)", rep.summary())


if __name__ == "__main__":
    unittest.main()
