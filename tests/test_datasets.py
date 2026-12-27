"""Tests for benchmark datasets."""
import json
import unittest

from prompt_engineering.datasets import (
    VERSION, bilingual_commands, load_all, ticket_triage)


class TestDatasets(unittest.TestCase):
    def test_twelve_task_types_covered(self):
        all_ds = load_all()
        self.assertEqual(len(all_ds), 12)
        types = {ds.task_type for ds in all_ds}
        for expected_type in [
                "classification", "information_extraction", "structured_output",
                "summarization", "question_answering", "tool_selection",
                "code_generation", "research_assistance", "business_analysis",
                "educational_feedback", "multilingual_prompting",
                "instruction_following"]:
            self.assertIn(expected_type, types)

    def test_versioned_and_nonempty(self):
        for ds in load_all():
            self.assertTrue(ds.cases, f"{ds.name} empty")
            self.assertTrue(ds.version)

    def test_triage_categories(self):
        ds = ticket_triage()
        cats = {c.category for c in ds.cases}
        self.assertIn("boundary", cats)
        self.assertIn("clear", cats)

    def test_json_roundtrip(self):
        ds = ticket_triage()
        parsed = json.loads(ds.to_json())
        self.assertEqual(parsed["name"], "ticket-triage")
        self.assertEqual(parsed["n"], len(ds.cases))
        self.assertEqual(parsed["cases"][0]["expected"], "billing")

    def test_deterministic_split(self):
        ds = ticket_triage()
        train, test = ds.split(8)
        self.assertEqual(len(train), 8)
        self.assertEqual(len(test), len(ds.cases) - 8)
        # stable order: same split on repeat
        train2, _ = ds.split(8)
        self.assertEqual([c.case_id for c in train], [c.case_id for c in train2])

    def test_bilingual_pairs_are_minimal(self):
        ds = bilingual_commands()
        cats = [c.category for c in ds.cases]
        self.assertEqual(cats.count("bengali"), cats.count("english"))
        # same expected labels across language pairs
        pairs = [(ds.cases[i].expected, ds.cases[i + 1].expected)
                 for i in range(0, len(ds.cases), 2)]
        for beng, eng in pairs:
            self.assertEqual(beng, eng)

    def test_no_personal_data_placeholder_emails(self):
        # synthetic emails use the .example TLD by design
        for ds in load_all():
            for c in ds.cases:
                for val in c.inputs.values():
                    if "@" in val:
                        self.assertIn("example.example", val)


if __name__ == "__main__":
    unittest.main()
