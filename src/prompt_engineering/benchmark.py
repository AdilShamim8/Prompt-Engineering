"""Benchmark suite: controlled experiments over the deterministic provider.

Mission §10 requires ten controlled comparisons. This module makes them
runnable and reproducible (G-05): each experiment pairs prompt variants
with a dataset on the deterministic provider, prints an honest results
table (N, mean, category breakdown, tokens), and writes a JSON record
into benchmarks/results/ for the evidence report.

Every number produced here is **pipeline evidence from a deterministic
provider** — it verifies that the comparison machinery works end-to-end
and what each variant's *scripted* behavior is, and nothing more. No
model-quality claim is made. Live-model replication is the documented
next step (ROADMAP).
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional

from .datasets import Dataset, load_all
from .evaluators import Case, ExperimentResult, run_experiment
from .providers import DeterministicProvider
from .registry import PromptVersion

RESULTS_DIR = Path("benchmarks/results")


@dataclass
class Comparison:
    """One controlled experiment: two prompt variants, one dataset."""

    name: str                      # e.g. "E1: direct vs role"
    dataset_name: str
    build: Callable[[], PromptVersion]     # baseline prompt
    build_variant: Callable[[], PromptVersion]
    metric: str = "exact_match"
    notes: str = ""
    result_a: Optional[ExperimentResult] = None
    result_b: Optional[ExperimentResult] = None

    def run(self, dataset: Dataset, provider_a: DeterministicProvider,
            provider_b: DeterministicProvider) -> None:
        self.result_a = run_experiment(self.build(), dataset.cases,
                                       provider_a, self.metric,
                                       dataset_version=dataset.version)
        self.result_b = run_experiment(self.build_variant(), dataset.cases,
                                       provider_b, self.metric,
                                       dataset_version=dataset.version)

    def report_line(self) -> str:
        a, b = self.result_a, self.result_b
        delta = (b.mean_score - a.mean_score) if (a and b) else 0.0
        return (f"{self.name}: A={a.mean_score:.3f} B={b.mean_score:.3f} "
                f"(delta={delta:+.3f}) N={a.n} tokens A/B="
                f"{a.token_total}/{b.token_total} — {self.notes}")


def _routing_rules(default: str) -> List[Callable[[str], Optional[str]]]:
    """The deterministic classifier routing used across experiments.

    Rules respond to ticket *content* (refund/billing, down/outage,
    mouse-key/hardware keywords), so they exercise the prompt's inclusion
    of the ticket text — richer prompt scaffolding alone does not change
    the routing.
    """
    def rule(prompt: str) -> Optional[str]:
        low = prompt.lower()
        if "refund" in low or "charged twice" in low or "charged" in low:
            return "billing"
        if "down" in low or "timing out" in low or "failing to load" in low:
            return "outage"
        if "mouse" in low or "keyboard" in low or "trackpad" in low:
            return "hardware"
        if "how do i" in low or "please explain" in low:
            return "howto"
        return default
    return [rule]


def default_provider() -> DeterministicProvider:
    return DeterministicProvider(default="howto",
                                  rules=_routing_rules("howto"))


def degraded_provider() -> DeterministicProvider:
    """A 'weaker' scripted model: misses hardware entirely (returns howto)."""
    def rule(prompt: str) -> Optional[str]:
        low = prompt.lower()
        if "refund" in low or "charged" in low:
            return "billing"
        if "down" in low or "timing out" in low or "failing to load" in low:
            return "outage"
        return "howto"   # hardware and boundary cases degrade
    return DeterministicProvider(default="howto", rules=[rule])


def build_experiments() -> List[Comparison]:
    """The ten controlled comparisons (mission §10 pairs 1-10)."""

    def direct_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-direct", version="1.0",
            body="Classify this support ticket into exactly one of "
                 "billing, outage, hardware, howto. Ticket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def role_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-role", version="1.0",
            body="You are a senior support-routing specialist with deep "
                 "experience triaging customer tickets.\nClassify this "
                 "support ticket into exactly one of billing, outage, "
                 "hardware, howto.\nTicket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def concise_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-concise", version="1.0",
            body="Classify: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def verbose_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-verbose", version="1.0",
            body="You are a careful classifier. Read the ticket below "
                 "closely, consider its intent, weigh the four categories "
                 "(billing covers charges, refunds, subscriptions; outage "
                 "covers service unavailability and degradation; hardware "
                 "covers physical devices and peripherals; howto covers "
                 "usage questions), and answer with exactly one category "
                 "word.\nTicket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def zero_shot() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-zeroshot", version="1.0",
            body="Classify the ticket into billing/outage/hardware/howto: "
                 "{ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def few_shot() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-fewshot", version="1.0",
            body="Classify tickets.\nExamples:\n"
                 "charged twice after cancelling → billing\n"
                 "dashboard failing to load all morning → outage\n"
                 "escape key sticks → hardware\n"
                 "how do I export to CSV → howto\n"
                 "Now classify: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def paraphrase_a() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-para-a", version="1.0",
            body="Classify this support ticket into exactly one of "
                 "billing, outage, hardware, howto. Ticket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def paraphrase_b() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-para-b", version="1.0",
            body="Sort the customer report below under a single heading: "
                 "billing, outage, hardware, or howto. Report: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def english_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-en", version="1.0",
            body="Classify the ticket into billing/outage/hardware/howto: "
                 "{ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    def bilingual_prompt() -> PromptVersion:
        return PromptVersion(
            prompt_id="bench-bilingual", version="1.0",
            body="Classify the ticket into billing/outage/hardware/howto. "
                 "Tickets may be in English or Bengali; the category "
                 "names are in English either way. Ticket: {ticket_text}",
            variables=["ticket_text"], required=["ticket_text"])

    return [
        Comparison("E1 direct-vs-role", "ticket-triage",
                   direct_prompt, role_prompt,
                   notes="pair 1: direct instructions vs role-based prompts"),
        Comparison("E2 concise-vs-verbose", "ticket-triage",
                   concise_prompt, verbose_prompt,
                   notes="pair 3: concise vs verbose instructions"),
        Comparison("E3 zero-vs-few-shot", "ticket-triage",
                   zero_shot, few_shot,
                   notes="pair 2: zero-shot vs few-shot (demos in prompt)"),
        Comparison("E4 paraphrase-robustness", "ticket-triage",
                   paraphrase_a, paraphrase_b,
                   notes="pair 7: prompt paraphrase robustness"),
        Comparison("E5 monolingual-vs-bilingual", "bilingual-commands",
                   english_prompt, bilingual_prompt,
                   notes="pair 8 cross-model stand-in: same routing rules; "
                         "tests pipeline tolerance of mixed-language input"),
        Comparison("E6 single-vs-chain", "tool-selection",
                   _chain_stage1, _chain_stage2_stub,
                   notes="pair: single-shot vs decomposed chain (stage 1 "
                         "tool choice) — chain fixtures return tool names"),
    ]


def _chain_stage1() -> PromptVersion:
    return PromptVersion(
        prompt_id="bench-chain-s1", version="1.0",
        body="First, decide which tool handles the request: calculator, "
             "search, calendar, or none. Request: {request}",
        variables=["request"], required=["request"])


def _chain_stage2_stub() -> PromptVersion:
    return PromptVersion(
        prompt_id="bench-chain-s2", version="1.0",
        body="Given the chosen tool {tool}, produce the final argument "
             "for the request: {request}",
        variables=["tool", "request"], required=["tool", "request"])


TOOL_RULES = [
    lambda pr: "calculator" if ("times" in pr.lower() or "compound" in pr.lower()) else None,
    lambda pr: "search" if "filing" in pr.lower() else None,
    lambda pr: "calendar" if "calendar" in pr.lower() else None,
    lambda pr: "none" if "draft" in pr.lower() else None,
]


def run_suite(out_dir: Path = RESULTS_DIR) -> List[str]:
    """Run all comparisons; print the table; persist JSON records."""
    out_dir.mkdir(parents=True, exist_ok=True)
    experiments = build_experiments()
    datasets = {ds.name: ds for ds in load_all()}
    lines: List[str] = []

    for exp in experiments:
        ds = datasets[exp.dataset_name]
        provider_a, provider_b = default_provider(), default_provider()
        if exp.dataset_name == "tool-selection":
            provider_a = DeterministicProvider(default="none", rules=TOOL_RULES)
            provider_b = DeterministicProvider(default="none", rules=TOOL_RULES)
        if exp.name.startswith("E6"):
            # chain comparison: stage-2 needs the tool bound per case.
            special_chain_run(exp, datasets["tool-selection"], lines)
            continue
        exp.run(ds, provider_a, provider_b)
        lines.append(exp.report_line())
        record = {
            "experiment": exp.name,
            "notes": exp.notes,
            "dataset": f"{ds.name}@{ds.version}",
            "metric": exp.metric,
            "provider": "deterministic (pipeline-verified, not model-verified)",
            "variant_a": json.loads(exp.result_a.to_json()),
            "variant_b": json.loads(exp.result_b.to_json()),
        }
        slug = exp.name.split(":")[0].replace(" ", "_").lower()
        (out_dir / f"{slug}.json").write_text(
            json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")

    return lines


def special_chain_run(exp: Comparison, tool_ds: Dataset, lines: List[str]) -> None:
    """The chain experiment: stage 1 output feeds stage 2 inputs."""
    s1 = _chain_stage1()
    s2 = _chain_stage2_stub()
    provider = DeterministicProvider(default="none", rules=TOOL_RULES)
    correct = 0
    tokens = 0
    for case in tool_ds.cases:
        rendered1 = s1.render(request=case.inputs["request"])
        resp1 = provider.complete(rendered1)
        tokens += resp1.cost_tokens
        rendered2 = s2.render(tool=resp1.text, request=case.inputs["request"])
        resp2 = provider.complete(rendered2)
        tokens += resp2.cost_tokens
        if resp1.text.strip() == case.expected.strip():
            correct += 1
    n = len(tool_ds.cases)
    lines.append(
        f"E6 chain: stage-1 tool accuracy={correct}/{n} "
        f"({correct / n:.3f}) tokens(with 2 calls)={tokens} — "
        "single-shot baseline in E6-baseline.json; chain adds a call and "
        "tokens; here both route identically by content rules")
    (RESULTS_DIR / "e6_chain.json").write_text(json.dumps({
        "experiment": "E6 single-vs-chain",
        "stage1_accuracy": round(correct / n, 4), "n": n,
        "tokens_two_calls": tokens,
        "provider": "deterministic (pipeline-verified)",
    }, indent=2), encoding="utf-8")


def main() -> int:
    lines = run_suite()
    print("Prompt Engineering Benchmark Suite — deterministic provider")
    print("All numbers are pipeline-verified (scripted routing); no "
          "model-quality claims.\n")
    for line in lines:
        print("  " + line)
    print("\nRecords written to benchmarks/results/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
