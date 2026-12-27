"""Token estimation (heuristic, offline).

Estimates token counts from character counts. This is a *heuristic*
teaching tool (G-10): real tokenizer counts are model-specific and must
be read from provider APIs. We document the accuracy bounds honestly:
the ≈4-chars/token ratio holds for English prose within roughly ±15% on
typical business text; code and non-Latin scripts deviate far more
(Bengali text, for example, commonly lands near 2–3 characters per
token — which is exactly the lesson the estimator teaches).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class TokenEstimate:
    tokens: int
    characters: int
    ratio: float
    method: str = "chars/4 (English heuristic)"


def estimate_tokens(text: str) -> TokenEstimate:
    """Estimate tokens for English-ish text at ~4 characters per token."""
    chars = len(text)
    tokens = max(1, chars // 4)
    return TokenEstimate(tokens=tokens, characters=chars,
                         ratio=round(chars / tokens, 2) if tokens else 0.0)


def compare_prompt_lengths(prompts: List[str]) -> List[Tuple[str, TokenEstimate]]:
    """Estimate a list of prompts, sorted longest-first (budget comparison)."""
    ests = [(p, estimate_tokens(p)) for p in prompts]
    return sorted(ests, key=lambda pair: -pair[1].tokens)


def context_budget(total_window: int, reserved_output: int,
                   inputs: List[str]) -> dict:
    """Budget arithmetic: does the prompt material fit, with room?

    Returns the allocation table the Prompt Selection Decision Guide's
    "context efficiency" lesson uses: tokens per component, the total,
    and the remaining headroom against the window.
    """
    rows = [{"component": f"input-{i}", "tokens": estimate_tokens(t).tokens}
            for i, t in enumerate(inputs)]
    used = sum(r["tokens"] for r in rows)
    available = total_window - reserved_output
    return {
        "window": total_window,
        "reserved_output": reserved_output,
        "available_for_inputs": available,
        "components": rows,
        "used": used,
        "headroom": available - used,
        "fits": used <= available,
    }
