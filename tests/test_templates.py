"""Unit tests for the template engine."""
import unittest

from prompt_engineering.templates import (
    MissingVariableError,
    PromptTemplate,
    TemplateError,
    UnknownVariableError,
)


class TestPromptTemplate(unittest.TestCase):
    def test_render_basic(self):
        t = PromptTemplate(body="Classify this ticket: {ticket_text}")
        out = t.render(ticket_text="refund failed")
        self.assertEqual(out, "Classify this ticket: refund failed")

    def test_missing_variable_fails_closed(self):
        t = PromptTemplate(body="Summarize: {document}")
        with self.assertRaises(MissingVariableError) as ctx:
            t.render()
        self.assertEqual(ctx.exception.missing, ["document"])

    def test_unknown_variable_rejected(self):
        t = PromptTemplate(body="Summarize: {document}")
        with self.assertRaises(UnknownVariableError):
            t.render(document="x", unrelated="y")

    def test_declared_variable_absent_from_body_rejected(self):
        with self.assertRaises(TemplateError):
            PromptTemplate(body="Fixed text", variables=["ghost"])

    def test_multiple_variables_first_appearance_order(self):
        t = PromptTemplate(body="{a} then {b} then {a} again")
        self.assertEqual(t.infer_variables(), ["a", "b"])

    def test_no_leftover_braces_after_render(self):
        t = PromptTemplate(body="Role: {role}\nTask: {task}")
        out = t.render(role="analyst", task="extract fields")
        self.assertNotIn("{", out)
        self.assertNotIn("}", out)

    def test_braces_that_are_not_placeholders_pass_through(self):
        # JSON braces in a template body are not variable placeholders.
        t = PromptTemplate(body='Return JSON like {"answer": value} for {q}')
        out = t.render(q="who?")  # 'value' is not an identifier placeholder? it is...
        self.assertIn('{"answer": value}', out)


if __name__ == "__main__":
    unittest.main()
