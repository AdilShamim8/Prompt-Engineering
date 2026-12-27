"""Unit tests for the prompt registry."""
import unittest

from prompt_engineering.registry import PromptVersion, Registry, RegistryError


def make_v1():
    return PromptVersion(
        prompt_id="ticket-triage", version="1.0",
        body="Classify this ticket into billing/outage/hardware/howto: {ticket_text}",
        description="Support triage classifier", task="classification",
        variables=["ticket_text"], required=["ticket_text"],
        output_contract="one word", known_limits="boundary tickets ambiguous")


def make_v2():
    return PromptVersion(
        prompt_id="ticket-triage", version="1.1",
        body="Classify the ticket below into exactly one of "
             "billing/outage/hardware/howto.\nReply with the word only.\nTicket: {ticket_text}",
        description="Support triage classifier (clarified rules)",
        task="classification", variables=["ticket_text"], required=["ticket_text"],
        output_contract="one word", known_limits="boundary tickets ambiguous",
        parent_version="1.0")


class TestRegistry(unittest.TestCase):
    def test_register_and_get(self):
        reg = Registry()
        reg.register(make_v1())
        got = reg.get("ticket-triage", "1.0")
        self.assertEqual(got.prompt_id, "ticket-triage")

    def test_immutability_double_register_rejected(self):
        reg = Registry()
        reg.register(make_v1())
        with self.assertRaises(RegistryError):
            reg.register(make_v1())

    def test_content_hash_stable_and_sensitive(self):
        v1a, v1b = make_v1(), make_v1()
        self.assertEqual(v1a.compute_hash(), v1b.compute_hash())  # identical content
        v1b.body += "\nExtra rule."
        self.assertNotEqual(v1a.compute_hash(), v1b.compute_hash())  # body change = new hash

    def test_alias_resolution(self):
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        reg.register_alias("stable", "ticket-triage", "1.0")
        self.assertEqual(reg.get("stable").version, "1.0")

    def test_latest_version(self):
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        self.assertEqual(reg.latest_version("ticket-triage"), "1.1")

    def test_lineage_chain(self):
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        self.assertEqual(reg.lineage("ticket-triage", "1.1"), ["1.0", "1.1"])

    def test_diff_shows_changed_lines(self):
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        d = reg.diff("ticket-triage", "1.0", "1.1")
        self.assertTrue(any(line.startswith("-") for line in d))
        self.assertTrue(any(line.startswith("+") for line in d))

    def test_rollback_target(self):
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        self.assertEqual(reg.rollback_target("ticket-triage", "1.1").version, "1.0")
        with self.assertRaises(RegistryError):  # root has no parent
            reg.rollback_target("ticket-triage", "1.0")

    def test_persistence_roundtrip(self):
        import tempfile, pathlib
        reg = Registry()
        reg.register(make_v1())
        reg.register(make_v2())
        reg.register_alias("stable", "ticket-triage", "1.1")
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "registry.json"
            reg.save(p)
            reg2 = Registry.load(p)
            self.assertEqual(reg2.get("stable").version, "1.1")
            self.assertEqual(reg2.get("ticket-triage", "1.0").content_hash,
                             reg.get("ticket-triage", "1.0").content_hash)

    def test_invalid_template_rejected_at_register(self):
        # Declared variable absent from body — a metadata bug the registry
        # must refuse at construction (validation happens in
        # PromptVersion.__post_init__, before register() is even callable).
        with self.assertRaises(RegistryError):
            PromptVersion(prompt_id="broken", version="1.0",
                          body="no placeholders here", variables=["ghost"])

    def test_render_through_registry(self):
        reg = Registry()
        reg.register(make_v1())
        out = reg.get("ticket-triage", "1.0").render(ticket_text="charged twice")
        self.assertIn("charged twice", out)


if __name__ == "__main__":
    unittest.main()
