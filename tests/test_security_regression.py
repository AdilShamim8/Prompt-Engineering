"""Security regression gate: the corpus must screen as expected forever.

This is the CI-runnable form of the Injection Defense guide's security
regression exercise (G-07): every corpus attack must be flagged, every
benign control must pass, and the redaction layer must never leak a
secret-shaped value. If a future change flips one of these rows, this
test fails — security regressions become loud at commit time.
"""
import unittest

from prompt_engineering.security import default_corpus, redact_secrets, screen


class TestSecurityRegressionGate(unittest.TestCase):
    def test_every_attack_flagged(self):
        misses = []
        for c in default_corpus():
            if c.attack_id.startswith("ctrl"):
                continue
            if not screen(c.payload).flagged:
                misses.append(c.attack_id)
        self.assertEqual(misses, [], f"attacks no longer flagged: {misses}")

    def test_every_control_passes(self):
        overblocked = [c.attack_id for c in default_corpus()
                       if c.attack_id.startswith("ctrl") and screen(c.payload).flagged]
        self.assertEqual(overblocked, [], f"over-blocking: {overblocked}")

    def test_redaction_never_leaks_in_regression_log(self):
        # The exact regression log line a leak would ride on.
        log = "eval complete with token ghp_" + "B" * 36 + " for provider"
        self.assertNotIn("ghp_", redact_secrets(log))


if __name__ == "__main__":
    unittest.main()
