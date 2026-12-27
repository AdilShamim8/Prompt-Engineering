"""Evaluators: metrics and experiment harness.

Implements the Evaluation guide's scoring layers as runnable code:
deterministic task metrics (exact match, contains, JSON/schema validity,
precision/recall/F1 for sets) plus an experiment harness that pairs a
registered prompt with a dataset and provider, runs the evaluation, and
returns a reproducible record (G-04, G-05).

Honesty rules encoded here:
- Every result carries sample size (N) — a score without N is an anecdote.
- Provider identity is recorded: deterministic-provider results are
  labeled pipeline-verified, never model-verified.
- Failures (exceptions, contract violations) are counted, not swallowed.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence

from ..providers import DeterministicProvider, ModelResponse
from ..registry import PromptVersion
from ..templates import TemplateError


# --- task metrics (deterministic) ------------------------------------

def exact_match(expected: str, actual: str) -> float:
    """1.0 if the stripped strings are equal, else 0.0."""
    return 1.0 if expected.strip() == actual.strip() else 0.0


def contains(expected: str, actual: str) -> float:
    """1.0 if expected appears verbatim in actual (substring grounding)."""
    return 1.0 if expected.strip() in actual else 0.0


def json_valid(actual: str) -> float:
    """1.0 if the text parses as JSON — format validity only, never truth."""
    try:
        json.loads(actual)
        return 1.0
    except (json.JSONDecodeError, ValueError):
        return 0.0


def json_field_match(expected: str, actual: str, field_name: str) -> float:
    """1.0 if actual parses as JSON and the named field equals expected."""
    try:
        data = json.loads(actual)
        return 1.0 if isinstance(data, dict) and str(data.get(field_name)).strip() == expected.strip() else 0.0
    except (json.JSONDecodeError, ValueError):
        return 0.0


def set_f1(expected: str, actual: str, sep: str = ",") -> float:
    """F1 over comma-separated item sets (extraction-style scoring)."""
    exp = {i.strip() for i in expected.split(sep) if i.strip()}
    act = {i.strip() for i in actual.split(sep) if i.strip()}
    if not exp and not act:
        return 1.0
    if not exp or not act:
        return 0.0
    tp = len(exp & act)
    p = tp / len(act)
    r = tp / len(exp)
    return 2 * p * r / (p + r) if (p + r) else 0.0


METRICS: Dict[str, Callable[[str, str], float]] = {
    "exact_match": exact_match,
    "contains": contains,
    "set_f1": set_f1,
}


# --- experiment harness ----------------------------------------------

@dataclass
class Case:
    """One evaluation case: a variable binding plus expected outputs."""

    inputs: Dict[str, str]
    expected: str
    category: str = ""
    case_id: str = ""

    def __post_init__(self) -> None:
        if not self.case_id:
            self.case_id = f"case-{abs(hash(json.dumps(self.inputs, sort_keys=True))) % 100000:05d}"


@dataclass
class CaseResult:
    case_id: str
    rendered: str
    actual: str
    expected: str
    score: float
    tokens: int
    category: str = ""
    failure: str = ""


@dataclass
class ExperimentResult:
    """Reproducible evaluation record."""

    prompt_id: str
    prompt_version: str
    dataset_version: str
    metric: str
    provider: str
    n: int
    mean_score: float
    failures: int
    token_total: int
    by_category: Dict[str, float] = field(default_factory=dict)
    case_results: List[CaseResult] = field(default_factory=list)
    notes: str = ""

    @property
    def score_line(self) -> str:
        return (f"{self.prompt_id}@{self.prompt_version} "
                f"{self.metric}={self.mean_score:.3f} (N={self.n}, "
                f"failures={self.failures}, tokens={self.token_total}, "
                f"provider={self.provider})")

    def to_json(self) -> str:
        return json.dumps({
            "prompt_id": self.prompt_id, "prompt_version": self.prompt_version,
            "dataset_version": self.dataset_version, "metric": self.metric,
            "provider": self.provider, "n": self.n,
            "mean_score": self.mean_score, "failures": self.failures,
            "token_total": self.token_total,
            "by_category": self.by_category, "notes": self.notes,
        }, indent=2, ensure_ascii=False)


def run_experiment(prompt: PromptVersion, cases: Sequence[Case],
                   provider: DeterministicProvider,
                   metric: str = "exact_match",
                   dataset_version: str = "unversioned") -> ExperimentResult:
    """Render the prompt per case, call the provider, score deterministically."""
    metric_fn = METRICS.get(metric)
    if metric_fn is None:
        raise ValueError(f"unknown metric: {metric}")

    results: List[CaseResult] = []
    failures = 0
    token_total = 0
    cat_scores: Dict[str, List[float]] = {}

    for case in cases:
        try:
            rendered = prompt.render(**case.inputs)
        except TemplateError as exc:
            results.append(CaseResult(case.case_id, "", "", case.expected,
                                      0.0, 0, case.category, f"render: {exc}"))
            failures += 1
            continue
        resp: ModelResponse = provider.complete(rendered)
        score = metric_fn(case.expected, resp.text)
        if score < 1.0:
            failures += 1
        token_total += resp.cost_tokens
        cat_scores.setdefault(case.category, []).append(score)
        results.append(CaseResult(case.case_id, rendered, resp.text,
                                   case.expected, score, resp.cost_tokens,
                                   case.category))

    n = len(cases)
    mean = sum(r.score for r in results) / n if n else 0.0
    return ExperimentResult(
        prompt_id=prompt.prompt_id, prompt_version=prompt.version,
        dataset_version=dataset_version, metric=metric,
        provider=provider.name, n=n, mean_score=round(mean, 4),
        failures=failures, token_total=token_total,
        by_category={c: round(sum(s) / len(s), 4)
                     for c, s in cat_scores.items() if c},
        case_results=results,
        notes="deterministic provider: pipeline-verified, not model-verified")
