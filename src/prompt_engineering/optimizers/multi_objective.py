"""Multi-objective optimization and leak-proof splits (mission §9).

Prompt optimization is never single-objective in production: accuracy,
token cost, and length trade off. This module:

1. Evaluates candidates on multiple objectives and reports the Pareto
   frontier (no candidate dominated on every axis) instead of a single
   winner — "best" is a frontier, not a point.
2. Guards the split discipline the curriculum teaches: optimizer sees
   ONLY the optimization split; the held-out split is sealed at design
   time and evaluated exactly once, at the end (never exposed to the
   optimizer's selection loop).
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Dict, List, Sequence, Tuple

from ..evaluators import Case, run_experiment
from ..providers import DeterministicProvider
from ..registry import PromptVersion

# Objectives are either maximized (True) or minimized (False).
OBJECTIVE_DIRECTIONS = {
    "accuracy": True,
    "length": False,        # prompt body characters (proxy for tokens)
    "tokens": False,        # measured tokens across the eval run
}


@dataclass
class ObjectiveProfile:
    """One candidate's measured objectives."""

    body: str
    accuracy: float
    length: int
    tokens: int


def evaluate_candidate(body: str, cases: Sequence[Case],
                       provider: DeterministicProvider,
                       prompt_id: str, dataset_version: str) -> ObjectiveProfile:
    prompt = PromptVersion(prompt_id=prompt_id, version="multi",
                            body=body, variables=list(cases[0].inputs.keys()))
    result = run_experiment(prompt, cases, provider, "exact_match", dataset_version)
    return ObjectiveProfile(body=body, accuracy=result.mean_score,
                            length=len(body), tokens=result.token_total)


def pareto_frontier(profiles: List[ObjectiveProfile]) -> List[ObjectiveProfile]:
    """Non-dominated candidates under (max accuracy, min length, min tokens).

    A candidate is dominated if another is at least as good on every
    objective and strictly better on at least one.
    """
    frontier: List[ObjectiveProfile] = []
    for cand in profiles:
        dominated = False
        for other in profiles:
            if other is cand:
                continue
            if (_dominates(other, cand)):
                dominated = True
                break
        if not dominated:
            frontier.append(cand)
    return frontier


def _dominates(a: ObjectiveProfile, b: ObjectiveProfile) -> bool:
    """True if a dominates b: >= accuracy, <= length, <= tokens, one strict."""
    ge = (a.accuracy >= b.accuracy) and (a.length <= b.length) and (a.tokens <= b.tokens)
    strict = (a.accuracy > b.accuracy) or (a.length < b.length) or (a.tokens < b.tokens)
    return ge and strict


@dataclass
class SplitGuard:
    """Leak-proof dataset split for optimization experiments.

    Encapsulates the discipline from Lab 10: optimize on train split
    only; select on validation; test is sealed and evaluated ONCE.
    The guard's job is mechanical enforcement: any attempt to evaluate
    on the test split more than once raises.
    """

    train: List[Case]
    validation: List[Case]
    test: List[Case]
    _test_opened: bool = False

    @classmethod
    def from_cases(cls, cases: Sequence[Case], n_train: int, n_val: int) -> "SplitGuard":
        return cls(train=list(cases[:n_train]),
                    validation=list(cases[n_train:n_train + n_val]),
                    test=list(cases[n_train + n_val:]))

    def evaluate_on_test(self, profile_body_fn, provider: DeterministicProvider,
                         prompt_id: str, dataset_version: str) -> float:
        """The single permitted test evaluation. Second call raises."""
        if self._test_opened:
            raise RuntimeError(
                "leakage guard: test split already evaluated — a second "
                "evaluation turns the test set into a selection set")
        self._test_opened = True
        prompt = PromptVersion(prompt_id=prompt_id, version="final",
                                body=profile_body_fn,
                                variables=list(self.test[0].inputs.keys()))
        result = run_experiment(prompt, self.test, provider,
                                "exact_match", dataset_version)
        return result.mean_score

    def report(self) -> str:
        return (f"split: train={len(self.train)} val={len(self.validation)} "
                f"test={len(self.test)} (sealed={'no' if self._test_opened else 'yes'})")


def multi_objective_report(profiles: List[ObjectiveProfile]) -> str:
    """Human-readable frontier report with the honest trade-off view."""
    frontier = pareto_frontier(profiles)
    lines = ["multi-objective Pareto analysis (accuracy↑, length↓, tokens↓):"]
    for p in frontier:
        lines.append(f"  acc={p.accuracy:.3f} len={p.length} tokens={p.tokens} "
                     f":: {p.body[:60]!r}")
    lines.append(f"frontier size {len(frontier)} of {len(profiles)} candidates "
                 "(others dominated on every axis)")
    return "\n".join(lines)
