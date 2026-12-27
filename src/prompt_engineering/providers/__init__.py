"""Providers: model interfaces for rendering prompts into responses.

The deterministic provider (below) is the default: it makes prompt
evaluation runnable offline and in CI with zero network, zero cost, and
reproducible scores (G-03). A real-model adapter is deliberately NOT in
this package: per the repository's scope decisions, live-model work is
optional, isolated, and must never be imported by default.

Deterministic scoring is honest about what it measures: it evaluates the
*pipeline* (template rendering, contract validation, metric plumbing),
not model quality. Any result produced with it is labeled
pipeline-verified, never model-verified.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional


@dataclass
class ModelResponse:
    """One completed model response."""

    text: str
    prompt: str = ""
    provider: str = "deterministic"
    tokens_in: int = 0
    tokens_out: int = 0

    @property
    def cost_tokens(self) -> int:
        return self.tokens_in + self.tokens_out


class DeterministicProvider:
    """Scripted-response provider for offline evaluation and CI.

    Routes by rule: each rule maps a matcher over the rendered prompt to a
    canned response. Rules are checked in order; the first match wins.
    A ``default`` response is required so unmatched prompts fail loudly
    rather than silently.

    The token counts are the deterministic estimate documented in
    templates.token_estimate (≈ chars/4) — labeled as estimates, not
    provider measurements.
    """

    name = "deterministic"

    def __init__(self, default: str,
                 rules: Optional[List[Callable[[str], Optional[str]]]] = None):
        self.default = default
        self.rules: List[Callable[[str], Optional[str]]] = rules or []
        self.calls: List[str] = []   # audit trail of prompts seen

    def add_rule(self, matcher: Callable[[str], Optional[str]]) -> None:
        self.rules.append(matcher)

    def complete(self, prompt: str, **_: Dict) -> ModelResponse:
        """Return the scripted response for this prompt."""
        self.calls.append(prompt)
        text = self.default
        for rule in self.rules:
            hit = rule(prompt)
            if hit is not None:
                text = hit
                break
        return ModelResponse(
            text=text, prompt=prompt, provider=self.name,
            tokens_in=_estimate_tokens(prompt),
            tokens_out=_estimate_tokens(text),
        )


def _estimate_tokens(text: str) -> int:
    """Rough deterministic estimate: ~4 characters per token for English."""
    return max(1, len(text) // 4)
