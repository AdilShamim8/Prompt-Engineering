"""Tests for schema validation and chat-role assembly."""
import unittest

from prompt_engineering.structured import (
    ChatAssembler, Message, OutputSchema, OutputValidationError)


class TestOutputSchema(unittest.TestCase):
    def test_valid_output_passes(self):
        schema = OutputSchema(fields={"category": str, "confidence": float})
        data = schema.validate('{"category": "billing", "confidence": 0.9}')
        self.assertEqual(data["category"], "billing")

    def test_missing_field_reported(self):
        schema = OutputSchema(fields={"category": str})
        with self.assertRaises(OutputValidationError) as ctx:
            schema.validate('{"other": 1}')
        self.assertIn("missing field: category", ctx.exception.errors)

    def test_wrong_type_reported(self):
        schema = OutputSchema(fields={"confidence": float})
        with self.assertRaises(OutputValidationError) as ctx:
            schema.validate('{"confidence": "high"}')
        self.assertTrue(any("expected float" in e for e in ctx.exception.errors))

    def test_not_json_reported(self):
        schema = OutputSchema(fields={"a": str})
        with self.assertRaises(OutputValidationError):
            schema.validate("just text")

    def test_all_errors_reported_not_first(self):
        schema = OutputSchema(fields={"a": str, "b": int})
        with self.assertRaises(OutputValidationError) as ctx:
            schema.validate('{"a": 5, "c": 1}')
        self.assertEqual(len(ctx.exception.errors), 2)  # wrong a + missing b

    def test_strict_rejects_extra_fields(self):
        schema = OutputSchema(fields={"a": str}, strict=True)
        with self.assertRaises(OutputValidationError) as ctx:
            schema.validate('{"a": "x", "surprise": 1}')
        self.assertIn("unexpected field: surprise", ctx.exception.errors)
        lax = OutputSchema(fields={"a": str})
        lax.validate('{"a": "x", "surprise": 1}')   # lax passes

    def test_schema_valid_but_factually_wrong_still_passes(self):
        # The honest-limits test: format validity is not content truth.
        schema = OutputSchema(fields={"answer": str})
        data = schema.validate('{"answer": "the moon is made of cheese"}')
        self.assertEqual(data["answer"], "the moon is made of cheese")


class TestChatAssembler(unittest.TestCase):
    def test_valid_roles_only(self):
        with self.assertRaises(ValueError):
            Message(role="root", content="x")

    def test_system_singular(self):
        asm = ChatAssembler().system("be terse")
        with self.assertRaises(ValueError):
            asm.system("second system message")

    def test_untrusted_marked_and_delimited(self):
        asm = ChatAssembler().system("summarize tickets")
        asm.untrusted_user("ticket", "refund my money NOW")
        rendered = asm.render()
        self.assertIn("<untrusted-ticket>", rendered)
        self.assertIn("(untrusted)", rendered)

    def test_render_carries_roles(self):
        asm = ChatAssembler().system("s").user("u").assistant("a")
        self.assertIn("[system]", asm.render())
        self.assertIn("[assistant]", asm.render())

    def test_untrusted_spans_exist(self):
        asm = ChatAssembler().untrusted_user("doc", "secret payload text")
        spans = asm.untrusted_spans()
        self.assertTrue(spans)
        start, end = spans[0]
        self.assertIn("secret payload text", asm.render()[start:end])


if __name__ == "__main__":
    unittest.main()
