"""Prompt template engine: parsing, variable validation, rendering.

Renders prompt templates with ``{variable}`` placeholders, validates that
every required variable is supplied before any model call, and fails
closed on unknown variables (a typo in a variable name must never silently
produce a prompt with stray braces in it).

Part of the Prompt Engineering SDK (G-01, G-02 in the gap register).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

# Placeholder pattern: {name} where name is a Python identifier.
# Deliberately not str.format() — we control error messages and never
# execute format syntax (a "{{" escape is not needed for prompt text).
_PLACEHOLDER_RE = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


class TemplateError(ValueError):
    """Raised when a template or its inputs are invalid."""


class UnknownVariableError(TemplateError):
    """A supplied variable has no placeholder in the template."""

    def __init__(self, extra: List[str]):
        self.extra = sorted(extra)
        super().__init__(
            "unknown variable(s) supplied: " + ", ".join(self.extra)
        )


class MissingVariableError(TemplateError):
    """A placeholder has no supplied value."""

    def __init__(self, missing: List[str]):
        self.missing = sorted(missing)
        super().__init__(
            "missing variable(s): " + ", ".join(self.missing)
        )


@dataclass
class PromptTemplate:
    """A reusable prompt body with named variables.

    Attributes mirror the registry's metadata model: the body is immutable
    once created (registry stores frozen copies); rendering produces a new
    string each call.
    """

    body: str
    name: str = ""
    description: str = ""
    variables: Optional[List[str]] = None  # None = infer from body
    required: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.variables is None:
            self.variables = _infer_variables(self.body)
        # Every explicitly-declared variable must actually appear in the
        # body — a declared-but-absent variable is a metadata bug.
        absent = [v for v in self.variables if v not in _infer_variables(self.body)]
        if absent:
            raise TemplateError(
                f"declared variable(s) absent from template body: {', '.join(sorted(absent))}"
            )
        if not self.required:
            self.required = list(self.variables)

    # --- inspection -------------------------------------------------

    def infer_variables(self) -> List[str]:
        """Variables used by this template, in first-appearance order."""
        return _infer_variables(self.body)

    def validate_inputs(self, values: Dict[str, str]) -> None:
        """Check supplied values against required and known variables."""
        missing = [v for v in self.required if v not in values]
        if missing:
            raise MissingVariableError(missing)
        extra = [k for k in values if k not in self.variables]
        if extra:
            raise UnknownVariableError(extra)

    # --- rendering --------------------------------------------------

    def render(self, **values: str) -> str:
        """Render the template, failing closed on bad inputs."""
        self.validate_inputs(values)
        out = self.body
        for key, val in values.items():
            out = out.replace("{" + key + "}", str(val))
        # After substitution no placeholders should remain for known vars.
        leftover = _PLACEHOLDER_RE.findall(out)
        if leftover:
            raise TemplateError(
                "unrendered placeholder(s) after substitution: "
                + ", ".join(sorted(set(leftover)))
            )
        return out


def _infer_variables(body: str) -> List[str]:
    """First-appearance order of {placeholders} in a template body."""
    seen: List[str] = []
    for match in _PLACEHOLDER_RE.findall(body):
        if match not in seen:
            seen.append(match)
    return seen
