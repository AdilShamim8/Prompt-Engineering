"""Unit tests for the token estimator."""
import unittest

from prompt_engineering.templates.token_estimate import (
    context_budget, estimate_tokens, compare_prompt_lengths)


class TestEstimator(unittest.TestCase):
    def test_basic_ratio_documented(self):
        e = estimate_tokens("word " * 20)  # 100 chars → 25 tokens
        self.assertEqual(e.tokens, 25)
        self.assertEqual(e.characters, 100)

    def test_min_one_token(self):
        self.assertEqual(estimate_tokens("a").tokens, 1)

    def test_comparison_sorted_longest_first(self):
        pairs = compare_prompt_lengths(["short", "a much longer prompt " * 5])
        self.assertEqual(pairs[0][1].tokens, 30)   # 100-char item first
        self.assertLess(pairs[1][1].tokens, 5)

    def test_context_budget_fits(self):
        b = context_budget(total_window=1000, reserved_output=200,
                           inputs=["x" * 400, "y" * 200])
        self.assertTrue(b["fits"])
        self.assertEqual(b["used"], 150)
        self.assertEqual(b["headroom"], 650)

    def test_context_budget_overflow_detected(self):
        b = context_budget(total_window=500, reserved_output=200,
                           inputs=["x" * 400, "y" * 400])
        self.assertFalse(b["fits"])
        self.assertEqual(b["headroom"], -300)

    def test_zero_and_empty_inputs(self):
        b = context_budget(100, 50, [])
        self.assertTrue(b["fits"])
        self.assertEqual(b["used"], 0)


if __name__ == "__main__":
    unittest.main()
