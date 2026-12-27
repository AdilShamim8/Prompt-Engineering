"""Optimizers: bounded, measured prompt search (Workstream D, G-06).

Implements educational, clearly-simplified versions of the automatic
prompt optimization line (references in references/references.md):

- Candidate search (random + beam): generate/keep/compare variants with
  an explicit evaluation budget (mission §9 "candidate search").
- APE-inspired (Zhou et al., ICLR 2023): a *proposer* generates
  instruction candidates; *execution scores* select among them.
- OPRO-inspired (Yang et al., ICLR 2024): iterative search where the
  meta-prompt carries the history of candidates and scores.
- ProTeGi-inspired (Pryzant et al., EMNLP 2023): textual gradients —
  failure feedback on the current best prompt becomes edit directions.

These are SIMPLIFIED IMPLEMENTATIONS, not paper reproductions: no LLM
proposer (the deterministic provider proposes from templates), no
bandit search, population sizes are tiny, and the object being scored
is scripted routing. Every run records candidates tried, their scores,
and the budget spent — including failures. The point is to make the
search *mechanism* inspectable; papers are cited for the ideas, and
the differences are documented per class below.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence

from ..evaluators import Case, run_experiment
from ..providers import DeterministicProvider
from ..registry import PromptVersion

CandidateFn = Callable[[str, float], List[str]]   # (best_body, best_score) -> new bodies


class BudgetExceeded(RuntimeError):
    """Evaluation budget exhausted — the bounded-search guarantee."""


@dataclass
class SearchRecord:
    """Full history: every candidate, every score, budget spent."""

    name: str
    steps: List[Dict[str, float]] = field(default_factory=list)   # {score, tokens}
    evaluations: int = 0
    tokens_spent: int = 0
    best_body: str = ""
    best_score: float = -1.0
    baseline_score: float = 0.0
    found_improvement: bool = False

    def to_json(self) -> str:
        return json.dumps({
            "name": self.name, "steps": self.steps,
            "evaluations": self.evaluations, "tokens_spent": self.tokens_spent,
            "best_score": self.best_score, "baseline_score": self.baseline_score,
            "found_improvement": self.found_improvement,
        }, indent=2, ensure_ascii=False)


@dataclass
class Budget:
    """Hard caps on evaluations and tokens — enforced, not advisory."""

    max_evaluations: int = 30
    max_tokens: int = 100_000

    def spend(self, evaluations: int, tokens: int) -> None:
        if evaluations > self.max_evaluations or tokens > self.max_tokens:
            raise BudgetExceeded(
                f"budget exceeded: {evaluations} evals / {tokens} tokens "
                f"(caps {self.max_evaluations} / {self.max_tokens})")


def _score_body(body: str, cases: Sequence[Case], provider: DeterministicProvider,
                prompt_id: str, metric: str, dataset_version: str):
    prompt = PromptVersion(prompt_id=prompt_id, version="search",
                            body=body, variables=list(cases[0].inputs.keys()))
    result = run_experiment(prompt, cases, provider, metric, dataset_version)
    return result.mean_score, result.token_total


def candidate_search(base_body: str, cases: Sequence[Case],
                     provider: DeterministicProvider,
                     mutations: List[Callable[[str], str]],
                     budget: Budget, prompt_id: str = "search",
                     metric: str = "exact_match",
                     dataset_version: str = "unversioned") -> SearchRecord:
    """Iterative candidate search over mutation operators.

    Not a paper method — this is the mission's "candidate search" core:
    each step applies each mutation to the current best body, evaluates
    all candidates, keeps the winner, and records everything (including
    candidates that lost). Stops when budget is hit or no mutation
    improves for a full round.
    """
    record = SearchRecord(name="candidate_search")
    record.best_body = base_body
    record.best_score, tokens = _score_body(base_body, cases, provider,
                                            prompt_id, metric, dataset_version)
    record.baseline_score = record.best_score
    record.evaluations = 1
    record.tokens_spent = tokens
    record.steps.append({"score": record.best_score, "tokens": tokens})

    try:
        while True:
            candidates = [m(record.best_body) for m in mutations]
            round_best_score, round_best_body = record.best_score, record.best_body
            for cand in candidates:
                score, tokens = _score_body(cand, cases, provider, prompt_id,
                                            metric, dataset_version)
                record.evaluations += 1
                record.tokens_spent += tokens
                record.steps.append({"score": score, "tokens": tokens})
                budget.spend(record.evaluations, record.tokens_spent)
                if score > round_best_score:
                    round_best_score, round_best_body = score, cand
            if round_best_body == record.best_body:
                break   # no improvement this round
            record.best_body, record.best_score = round_best_body, round_best_score
    except BudgetExceeded:
        record.steps.append({"score": -1.0, "tokens": -1.0})  # budget marker
    record.found_improvement = record.best_score > record.baseline_score
    return record


def ape_inspired(base_body: str, cases: Sequence[Case],
                 provider: DeterministicProvider,
                 instruction_candidates: List[str],
                 budget: Budget, prompt_id: str = "ape",
                 metric: str = "exact_match",
                 dataset_version: str = "unversioned") -> SearchRecord:
    """Simplified APE (Zhou et al. 2023): propose → execute-score → select.

    Differences from the paper: our 'proposer' is a supplied list (a real
    LLM proposes in the paper); scoring is exact-match on scripted routing
    (paper uses task score functions on held-out data); selection is
    max-score, no Monte Carlo. The mechanism preserved: many instruction
    candidates, all evaluated, best selected by execution score.
    """
    record = SearchRecord(name="ape_inspired")
    for cand in instruction_candidates:
        score, tokens = _score_body(cand, cases, provider, prompt_id,
                                    metric, dataset_version)
        record.evaluations += 1
        record.tokens_spent += tokens
        record.steps.append({"score": score, "tokens": tokens})
        budget.spend(record.evaluations, record.tokens_spent)
        if score > record.best_score:
            record.best_score, record.best_body = score, cand
    record.baseline_score, _ = _score_body(base_body, cases, provider,
                                           prompt_id, metric, dataset_version)
    record.found_improvement = record.best_score > record.baseline_score
    return record


def opro_inspired(base_body: str, cases: Sequence[Case],
                  provider: DeterministicProvider,
                  proposer: CandidateFn,
                  iterations: int,
                  budget: Budget, prompt_id: str = "opro",
                  metric: str = "exact_match",
                  dataset_version: str = "unversioned") -> SearchRecord:
    """Simplified OPRO (Yang et al. 2024): score history drives proposals.

    Differences from the paper: the 'LLM optimizer' is the supplied
    proposer function seeing (best_body, best_score); no temperature
    sampling, no trajectory of *all* history, tiny iterations. Mechanism
    preserved: candidates are proposed *conditioned on previous scores*,
    and the search keeps the best-so-far.
    """
    record = SearchRecord(name="opro_inspired")
    record.best_body = base_body
    record.best_score, tokens = _score_body(base_body, cases, provider,
                                            prompt_id, metric, dataset_version)
    record.baseline_score = record.best_score
    record.evaluations, record.tokens_spent = 1, tokens
    try:
        for _ in range(iterations):
            new_bodies = proposer(record.best_body, record.best_score)
            improved = False
            for body in new_bodies:
                score, tokens = _score_body(body, cases, provider, prompt_id,
                                            metric, dataset_version)
                record.evaluations += 1
                record.tokens_spent += tokens
                record.steps.append({"score": score, "tokens": tokens})
                budget.spend(record.evaluations, record.tokens_spent)
                if score > record.best_score:
                    record.best_score, record.best_body = score, body
                    improved = True
            if not improved:
                break
    except BudgetExceeded:
        record.steps.append({"score": -1.0, "tokens": -1.0})
    record.found_improvement = record.best_score > record.baseline_score
    return record


def protegi_inspired(base_body: str, cases: Sequence[Case],
                     provider: DeterministicProvider,
                     gradient_fn: Callable[[List[str], float], List[str]],
                     budget: Budget, prompt_id: str = "protegi",
                     metric: str = "exact_match",
                     dataset_version: str = "unversioned") -> SearchRecord:
    """Simplified ProTeGi (Pryzant et al. 2023): textual gradients.

    Differences from the paper: our 'gradient' is the supplied function
    turning failing-case texts into edit directions; no beam search, no
    bandit selection, single gradient step. Mechanism preserved: failure
    *feedback* produces targeted edits to the current prompt.
    """
    record = SearchRecord(name="protegi_inspired")
    record.best_body = base_body
    record.best_score, tokens = _score_body(base_body, cases, provider,
                                            prompt_id, metric, dataset_version)
    record.baseline_score = record.best_score
    record.evaluations, record.tokens_spent = 1, tokens

    # Collect failing case texts as gradient input.
    from ..evaluators import run_experiment as _re
    base_prompt = PromptVersion(prompt_id=prompt_id, version="p",
                                 body=base_body, variables=list(cases[0].inputs.keys()))
    result = _re(base_prompt, cases, provider, metric, dataset_version)
    failures = [r.expected for r in result.case_results if r.score < 1.0]

    try:
        edits = gradient_fn(failures, record.best_score)
        for body in edits:
            score, tokens = _score_body(body, cases, provider, prompt_id,
                                        metric, dataset_version)
            record.evaluations += 1
            record.tokens_spent += tokens
            record.steps.append({"score": score, "tokens": tokens})
            budget.spend(record.evaluations, record.tokens_spent)
            if score > record.best_score:
                record.best_score, record.best_body = score, body
    except BudgetExceeded:
        record.steps.append({"score": -1.0, "tokens": -1.0})
    record.found_improvement = record.best_score > record.baseline_score
    return record
