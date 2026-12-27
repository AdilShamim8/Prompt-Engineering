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
        long_text = "a much longer prompt body, " * 16   # 432 chars → 108 tokens
        pairs = compare_prompt_lengths(["short", long_text])
        self.assertEqual(pairs[0][1].tokens, 108)
        self.assertLess(pairs[1][1].tokens, 5)

    def test_context_budget_fits(self):
        b = context_budget(total_window=1000, reserved_output=200,
                           inputs=["x" * 400, "y" * 200])
        self.assertTrue(b["fits"])
        self.assertEqual(b["used"], 150)   # 400/4 + 200/4 tokens
        self.assertEqual(b["headroom"], 650)

    def test_context_budget_overflow_detected(self):
        b = context_budget(total_window=400, reserved_output=100,
                           inputs=["x" * 800, "y" * 800])  # 400 tokens > 300
        self.assertFalse(b["fits"])
        self.assertEqual(b["headroom"], -100)

    def test_zero_and_empty_inputs(self):
        b = context_budget(100, 50, [])
        self.assertTrue(b["fits"])
        self.assertEqual(b["used"], 0)


if __name__ == "__main__":
    unittest.main()
