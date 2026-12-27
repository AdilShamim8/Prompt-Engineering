"""Tests for curated-collection ingestion."""
import unittest
from pathlib import Path

from prompt_engineering.library import (
    CuratedPrompt, load_collections, parse_collection_file)

ROOT = Path(__file__).resolve().parent.parent


class TestIngestion(unittest.TestCase):
    def test_all_collections_parsed(self):
        prompts = load_collections(ROOT)
        by_coll = {}
        for p in prompts:
            by_coll.setdefault(p.collection, []).append(p)
        for coll in ["business", "datascience", "researchers",
                     "students", "teachers", "hr", "marketing"]:
            self.assertIn(coll, by_coll, f"missing {coll}")
            self.assertGreater(len(by_coll[coll]), 25,
                               f"{coll} suspiciously small")

    def test_prompt_has_metadata_and_text(self):
        prompts = load_collections(ROOT)
        with_text = [p for p in prompts if p.prompt_text]
        self.assertGreater(len(with_text), 200)   # nearly all carry text
        for p in with_text[:50]:
            self.assertTrue(p.title)
            self.assertTrue(p.number)

    def test_registry_ids_unique(self):
        prompts = load_collections(ROOT)
        ids = [p.registry_id() for p in prompts]
        self.assertEqual(len(ids), len(set(ids)))

    def test_placeholder_extraction(self):
        p = CuratedPrompt(collection="t", file="f", number="1",
                          title="x", prompt_text="Analyze [DATA TABLE] for [N] rows")
        self.assertEqual(p.placeholders, ["data", "n"])

    def test_purpose_and_limits_parsed(self):
        text = ("## 1. Demo\n\n**Prompt:**\n>Do [THING].\n\n"
                "- **Purpose:** Saves time.\n"
                "- **Use Case:** Weekly reviews.\n"
                "**Limitations & verification:** Model cannot know X.\n")
        path = Path("/tmp/_coll_test.md")
        path.write_text(text, encoding="utf-8")
        try:
            got = parse_collection_file(path, "test")
        finally:
            path.unlink()
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0].purpose, "Saves time.")
        self.assertIn("cannot know X", got[0].limitations)
        self.assertIn("THING", got[0].prompt_text)


if __name__ == "__main__":
    unittest.main()
