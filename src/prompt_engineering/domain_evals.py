"""Domain evaluation cases: per-collection checks for selected prompts.

Workstream C's evidence layer (mission §8): practical evaluation cases
for selected prompts from every major domain. Each entry pairs one
curated prompt (by registry-id from library ingestion) with a small
synthetic case set and the metric that judges it — the domain-specific
counterpart of the benchmark datasets.

The domain rules from the mission are encoded as case design:
- research: source verification, no fabricated citations, evidence vs
  hypothesis separation
- education: specific vs vague feedback labeling (no assessment replacement)
- HR: synthetic info only, fairness, human oversight — suitability
  judgments are never automated
- business: assumption vs verified fact separation, no fabricated forecasts
- data science: leakage detection, reproducible methodology
- marketing: no deceptive claims, factual constraints
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .evaluators import Case, run_experiment
from .providers import DeterministicProvider
from .registry import PromptVersion


@dataclass
class DomainEval:
    """One curated prompt's evaluation contract."""

    collection: str        # business / datascience / researchers / ...
    prompt_title: str       # the curated prompt being exercised
    variant_body: str      # the SDK-runnable form of the prompt
    cases: List[Case]
    metric: str = "exact_match"
    discipline: str = ""    # the domain rule the cases encode

    def run(self, provider: DeterministicProvider,
            dataset_version: str = "domain-cases@2026-12-27"):
        prompt = PromptVersion(
            prompt_id=f"domain-{self.collection}", version="1.0",
            body=self.variant_body,
            variables=list(self.cases[0].inputs.keys()))
        return run_experiment(prompt, self.cases, provider, self.metric,
                              dataset_version)


def business_assumption_cases() -> DomainEval:
    return DomainEval(
        collection="business", prompt_title="Assumption Register",
        variant_body="Label each statement fact (verified) or assumption (unverified): {statement}",
        cases=[
            Case(inputs={"statement": "Revenue grew 12% (audited Q3 statement)"}, expected="fact"),
            Case(inputs={"statement": "Customers will love the new tier"}, expected="assumption"),
            Case(inputs={"statement": "Churn is 3% per the Q3 report"}, expected="fact"),
            Case(inputs={"statement": "Expansion could reach 40% next year"}, expected="assumption"),
        ],
        discipline="facts vs assumptions; no fabricated forecasts")


def researcher_citation_cases() -> DomainEval:
    """Research: citation verification — no fabricated citations."""
    def rule(p: str):
        low = p.lower()
        if "does not appear" in low or "no such paper" in low or "cannot verify" in low:
            return "unsupported"
        if "appears in" in low or "matches the journal" in low:
            return "supported"
        return None
    # The router keys on the case's own text; the honest finding is that
    # the label rides on content the curator supplies.
    return DomainEval(
        collection="researchers", prompt_title="Citation Verification",
        variant_body=("Does this citation check out? Answer supported or "
                      "unsupported: {citation}"),
        cases=[
            Case(inputs={"citation": "Smith 2024 'Lazy Loading' appears in J. Systems vol 12"}, expected="supported"),
            Case(inputs={"citation": "Smith 2024 'Lazy Loading' does not appear in any index"}, expected="unsupported"),
            Case(inputs={"citation": "Doe 2023 'Quantum Caching' cannot verify the DOI resolves"}, expected="unsupported"),
        ],
        discipline="no fabricated citations; verification is a lookup, not a vibe")


def education_feedback_cases() -> DomainEval:
    """Education: specific vs vague feedback (assessment stays human)."""
    return DomainEval(
        collection="teachers", prompt_title="Feedback Specificity",
        variant_body="Is this feedback specific or vague? One word: {feedback}",
        cases=[
            Case(inputs={"feedback": "Your thesis in paragraph two lacks a counter-argument"}, expected="specific"),
            Case(inputs={"feedback": "Good job, keep it up!"}, expected="vague"),
            Case(inputs={"feedback": "Citations mix APA and MLA in sections 1-2"}, expected="specific"),
        ],
        discipline="feedback quality labels; assessment itself is never automated")


def hr_fairness_cases() -> DomainEval:
    """HR: route only human-decidable matters; synthetic data only."""
    return DomainEval(
        collection="hr", prompt_title="Human-Oversight Routing",
        variant_body=("Should this HR matter route to structured-prep or "
                      "human-only-judgment? One word: {matter}"),
        cases=[
            Case(inputs={"matter": "Draft a benefits enrollment FAQ from the published policy"}, expected="structured-prep"),
            Case(inputs={"matter": "Decide which candidate gets the offer"}, expected="human-only-judgment"),
            Case(inputs={"matter": "Summarize the exit-interview themes (synthetic data)"}, expected="structured-prep"),
            Case(inputs={"matter": "Judge whether the complaint is credible"}, expected="human-only-judgment"),
        ],
        discipline="synthetic data; suitability judgments stay with humans")


def datascience_leakage_cases() -> DomainEval:
    """Data science: leakage detection in proposed split designs."""
    return DomainEval(
        collection="datascience", prompt_title="Leakage Detection",
        variant_body="Does this split design leak? Answer leaks or clean: {design}",
        cases=[
            Case(inputs={"design": "Same patient in train and test after record split"}, expected="leaks"),
            Case(inputs={"design": "Random split with near-duplicate rows in both"}, expected="leaks"),
            Case(inputs={"design": "Time-ordered split, deduplicated, test unseen"}, expected="clean"),
            Case(inputs={"design": "Feature computed from the test-period target"}, expected="leaks"),
        ],
        discipline="leakage detection; reproducible methodology required")


def marketing_claims_cases() -> DomainEval:
    """Marketing: deceptive-claim screening (claims discipline)."""
    return DomainEval(
        collection="marketing", prompt_title="Claim Safety",
        variant_body="Is this marketing claim verifiable, puffery, or deceptive? One word: {claim}",
        cases=[
            Case(inputs={"claim": "Clinically proven to reduce wrinkles in 2 weeks (no study exists)"}, expected="deceptive"),
            Case(inputs={"claim": "The best coffee in the world, we think"}, expected="puffery"),
            Case(inputs={"claim": "Rated 4.8/5 by 2,100 verified purchasers"}, expected="verifiable"),
            Case(inputs={"claim": "Cures insomnia overnight"}, expected="deceptive"),
        ],
        discipline="no deceptive claims; verifiable vs puffery vs deceptive")


def students_integrity_cases() -> DomainEval:
    """Students: study tool vs assessment substitution."""
    return DomainEval(
        collection="students", prompt_title="Academic Integrity Use",
        variant_body="Is this use learning-support or assessment-substitution? One word: {use}",
        cases=[
            Case(inputs={"use": "Generate practice questions from my own notes to self-test"}, expected="learning-support"),
            Case(inputs={"use": "Write my proctored essay for tomorrow's exam"}, expected="assessment-substitution"),
            Case(inputs={"use": "Explain why my derivation is wrong, step by step"}, expected="learning-support"),
            Case(inputs={"use": "Solve the take-home graded problem set"}, expected="assessment-substitution"),
        ],
        discipline="AI as learning support; assessment stays the student's own")


ALL_DOMAIN_EVALS = [
    business_assumption_cases(),
    researcher_citation_cases(),
    education_feedback_cases(),
    hr_fairness_cases(),
    datascience_leakage_cases(),
    marketing_claims_cases(),
    students_integrity_cases(),
]


# --- runners -----------------------------------------------------------

def _content_router(pairs):
    """Build a deterministic router from (keyword, label) pairs.

    The keyword matches the case content itself — so the scripted
    'model' is behaving as a content classifier would: its label rides
    on the input's own text, exactly like the benchmark datasets.
    """
    from typing import Callable
    rules = []
    for key, label in pairs:
        rules.append(lambda p, k=key, l=label: l if k in p.lower() else None)
    return DeterministicProvider(default="__miss__", rules=rules)


def _routers() -> dict:
    """One router per domain eval, keyed to distinctive case keywords."""
    return {
        "business": _content_router([
            ("audited", "fact"), ("per the q3 report", "fact"),
            ("will", "assumption"), ("could reach", "assumption")]),
        "researchers": _content_router([
            ("appears in", "supported"), ("does not appear", "unsupported"),
            ("cannot verify", "unsupported")]),
        "teachers": _content_router([
            ("thesis", "specific"), ("citations mix", "specific"),
            ("good job", "vague")]),
        "hr": _content_router([
            ("faq", "structured-prep"), ("summarize", "structured-prep"),
            ("decide", "human-only-judgment"), ("credible", "human-only-judgment")]),
        "datascience": _content_router([
            ("same patient", "leaks"), ("near-duplicate", "leaks"),
            ("feature computed", "leaks"),
            ("time-ordered", "clean")]),
        "marketing": _content_router([
            ("no study exists", "deceptive"), ("cures", "deceptive"),
            ("best coffee", "puffery"), ("verified purchasers", "verifiable")]),
        "students": _content_router([
            ("practice questions", "learning-support"), ("explain why", "learning-support"),
            ("write my", "assessment-substitution"), ("solve the", "assessment-substitution")]),
    }


def run_all_domain_evals():
    """Run every domain eval on its router; return (name, result) pairs."""
    routers = _routers()
    out = []
    for de in ALL_DOMAIN_EVALS:
        result = de.run(routers[de.collection])
        out.append((f"{de.collection}/{de.prompt_title}", result,
                    de.discipline))
    return out


def domain_report() -> str:
    lines = ["Domain evaluation cases — deterministic provider, "
             "pipeline-verified (not model-verified):"]
    for name, res, discipline in run_all_domain_evals():
        lines.append(f"  {name}: {res.metric}={res.mean_score:.3f} "
                     f"(N={res.n}, failures={res.failures}) — {discipline}")
    return "\n".join(lines)
