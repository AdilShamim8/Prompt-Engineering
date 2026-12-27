"""Unit tests for the deterministic provider."""
import unittest

from prompt_engineering.providers import DeterministicProvider


class TestDeterministicProvider(unittest.TestCase):
    def test_default_response(self):
        p = DeterministicProvider(default="howto")
        resp = p.complete("Classify: anything at all")
        self.assertEqual(resp.text, "howto")
        self.assertEqual(resp.provider, "deterministic")

    def test_rule_routing_first_match_wins(self):
        p = DeterministicProvider(
            default="howto",
            rules=[
                lambda prompt: "billing" if "refund" in prompt else None,
                lambda prompt: "outage" if "down" in prompt else None,
            ],
        )
        self.assertEqual(p.complete("refund failed").text, "billing")
        self.assertEqual(p.complete("service is down").text, "outage")
        self.assertEqual(p.complete("how do I export?").text, "howto")

    def test_first_matching_rule_wins_even_if_later_also_matches(self):
        p = DeterministicProvider(
            default="howto",
            rules=[
                lambda prompt: "billing" if "refund" in prompt else None,
                lambda prompt: "outage" if "refund down" in prompt else None,
            ],
        )
        # "refund down" matches rule 1 first → billing.
        self.assertEqual(p.complete("refund down twice").text, "billing")

    def test_audit_trail_records_calls(self):
        p = DeterministicProvider(default="x")
        p.complete("first prompt")
        p.complete("second prompt")
        self.assertEqual(p.calls, ["first prompt", "second prompt"])

    def test_token_estimates_populated_and_positive(self):
        p = DeterministicProvider(default="ok")
        resp = p.complete("a" * 40)  # 40 chars → ~10 tokens in
        self.assertGreater(resp.tokens_in, 0)
        self.assertGreater(resp.tokens_out, 0)
        self.assertEqual(resp.cost_tokens, resp.tokens_in + resp.tokens_out)

    def test_reproducible_identical_prompts_identical_responses(self):
        p = DeterministicProvider(default="howto",
                                   rules=[lambda pr: "billing" if "refund" in pr else None])
        self.assertEqual(p.complete("refund now").text, p.complete("refund now").text)


if __name__ == "__main__":
    unittest.main()
