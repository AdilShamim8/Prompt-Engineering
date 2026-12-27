"""Tests for the CLI surface."""
import unittest
from pathlib import Path

from prompt_engineering.cli import main
from prompt_engineering.registry import PromptVersion, Registry

BODY = "Classify into billing/outage/hardware/howto: {ticket_text}"


def make_registry() -> Registry:
    reg = Registry()
    reg.register(PromptVersion(prompt_id="triage", version="1.0", body=BODY,
                                variables=["ticket_text"], required=["ticket_text"]))
    reg.register(PromptVersion(
        prompt_id="triage", version="1.1",
        body="Classify the ticket into exactly one category.\n"
             "Reply with the word only.\nTicket: {ticket_text}",
        variables=["ticket_text"], required=["ticket_text"],
        parent_version="1.0"))
    return reg


class TestCLI(unittest.TestCase):
    def test_validate_command(self):
        tmp = Path(self.id().replace("::", "_") + ".txt")
        tmp.write_text("Summarize: {doc}", encoding="utf-8")
        try:
            self.assertEqual(main(["validate", str(tmp)]), 0)
        finally:
            tmp.unlink()

    def test_render_command(self):
        reg = make_registry()
        from prompt_engineering.cli import cmd_render
        import argparse
        ns = argparse.Namespace(id="triage", version=None, set=["ticket_text=refund failed"])
        self.assertEqual(cmd_render(ns, reg), 0)

    def test_render_missing_var_errors(self):
        reg = make_registry()
        from prompt_engineering.cli import cmd_render
        import argparse
        ns = argparse.Namespace(id="triage", version=None, set=[])
        self.assertEqual(cmd_render(ns, reg), 1)

    def test_diff_command(self):
        reg = make_registry()
        from prompt_engineering.cli import cmd_diff
        import argparse
        ns = argparse.Namespace(id="triage", old="1.0", new="1.1")
        self.assertEqual(cmd_diff(ns, reg), 0)

    def test_lineage_command(self):
        reg = make_registry()
        from prompt_engineering.cli import cmd_lineage
        import argparse
        ns = argparse.Namespace(id="triage", version="1.1")
        self.assertEqual(cmd_lineage(ns, reg), 0)

    def test_list_command(self):
        reg = make_registry()
        from prompt_engineering.cli import cmd_list
        import argparse
        ns = argparse.Namespace(command="list")
        self.assertEqual(cmd_list(ns, reg), 0)

    def test_estimate_command(self):
        tmp = Path("est_test.txt")
        tmp.write_text("Analyze: {doc}", encoding="utf-8")
        try:
            self.assertEqual(main(["estimate", str(tmp), "--window", "1000",
                                    "--reserve", "200", "--var", "doc=hello world"]), 0)
        finally:
            tmp.unlink()


if __name__ == "__main__":
    unittest.main()
