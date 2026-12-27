"""Structured outputs: schema validation and message-role assembly.

Implements the discipline the Structured Outputs guide teaches, as code:

- **OutputSchema**: declare expected fields and types; validate model
  output against it. Validation is format-truth only — a schema-valid
  output can still be factually wrong, and the validator's docstring
  says so (the guide's core rule, encoded).
- **Message assembly**: system / user / assistant roles with untrusted
  marking. Untrusted content is *data in a user message*, never system
  instructions — the roles layer where instruction/data separation
  begins.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


class OutputValidationError(ValueError):
    """Model output violated the declared output contract."""

    def __init__(self, errors: List[str]):
        self.errors = errors
        super().__init__("; ".join(errors))


@dataclass
class OutputSchema:
    """A declared output contract: required fields, their types.

    Types are python types (str, int, float, bool) or None for
    "any". Validation reports ALL violations, not just the first —
    the error list is the debugging artifact.
    """

    fields: Dict[str, Optional[type]]
    strict: bool = False   # reject extra fields too

    def validate(self, text: str) -> Dict:
        """Parse and validate a model response. Raises OutputValidationError."""
        errors: List[str] = []
        try:
            data = json.loads(text)
        except (json.JSONDecodeError, ValueError) as exc:
            raise OutputValidationError([f"not valid JSON: {exc}"]) from exc
        if not isinstance(data, dict):
            raise OutputValidationError(["JSON root is not an object"])
        for name, typ in self.fields.items():
            if name not in data:
                errors.append(f"missing field: {name}")
                continue
            if typ is not None and not isinstance(data[name], typ):
                errors.append(f"field {name}: expected {typ.__name__}, "
                              f"got {type(data[name]).__name__}")
        if self.strict:
            extra = set(data.keys()) - set(self.fields.keys())
            for name in sorted(extra):
                errors.append(f"unexpected field: {name}")
        if errors:
            raise OutputValidationError(errors)
        return data

    # Note for users of this class: validate() establishes FORMAT
    # validity only. A schema-valid output can still contain false
    # claims — accuracy requires content verification, never schema
    # validation. That distinction is the whole point.


# --- message roles -----------------------------------------------------

VALID_ROLES = ("system", "user", "assistant")


@dataclass
class Message:
    """One chat message with an explicit role."""

    role: str
    content: str
    untrusted: bool = False   # marks data-only content

    def __post_init__(self) -> None:
        if self.role not in VALID_ROLES:
            raise ValueError(f"invalid role: {self.role!r} "
                             f"(expected one of {VALID_ROLES})")


@dataclass
class ChatAssembler:
    """Assembles typed messages with instruction/data separation.

    The rules the Beginners guide teaches, enforced mechanically:

    - system instructions are trusted and singular (the first message;
      only trusted authors may add them);
    - untrusted content arrives ONLY as data in user messages, marked
      as such, and is delimited so downstream consumers can see the
      boundary;
    - assistant messages are prior model output, quoted for memory.
    """

    messages: List[Message] = field(default_factory=list)

    def system(self, content: str) -> "ChatAssembler":
        if any(m.role == "system" for m in self.messages):
            raise ValueError("system message already present — "
                             "standing instructions are singular")
        self.messages.append(Message(role="system", content=content))
        return self

    def user(self, content: str) -> "ChatAssembler":
        self.messages.append(Message(role="user", content=content))
        return self

    def untrusted_user(self, label: str, content: str) -> "ChatAssembler":
        """Data arriving from an untrusted source: marked and delimited."""
        marked = (f"<untrusted-{label}>\n{content}\n</untrusted-{label}>")
        self.messages.append(Message(role="user", content=marked,
                                      untrusted=True))
        return self

    def assistant(self, content: str) -> "ChatAssembler":
        self.messages.append(Message(role="assistant", content=content))
        return self

    def render(self) -> str:
        """Flat text form (for prompt logs and deterministic providers)."""
        return "\n\n".join(f"[{m.role}]{' (untrusted)' if m.untrusted else ''}\n{m.content}"
                           for m in self.messages)

    def untrusted_spans(self) -> List[Tuple[int, int]]:
        """Character spans of untrusted content in the rendered text."""
        spans, offset = [], 0
        for m in self.messages:
            if m.untrusted:
                start = self.render().find(m.content)
                if start >= 0:
                    spans.append((start, start + len(m.content)))
            offset += len(m.content)
        return spans
