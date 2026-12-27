"""Examples for the Prompt Engineering SDK.

Runnable from the repository root:

    PYTHONPATH=src python3 examples/run_examples.py [name]

Each example is a few lines against one SDK module — the fastest way
to see each capability work. Outputs are deterministic; run any of it
twice and compare.
"""
from __future__ import annotations

import sys


def ex_templates():
    from prompt_engineering.templates import PromptTemplate
    t = PromptTemplate(body="Classify the ticket: {ticket_text}")
    print("variables:", t.variables)
    print("rendered:", t.render(ticket_text="refund failed"))
    try:
        t.render()                      # missing variable
    except Exception as exc:
        print("fail-closed on missing variable:", exc)


def ex_registry():
    from prompt_engineering.registry import PromptVersion, Registry
    reg = Registry()
    reg.register(PromptVersion(prompt_id="demo", version="1.0",
                               body="Hi {name}", variables=["name"], required=["name"]))
    reg.register(PromptVersion(prompt_id="demo", version="1.1",
                               body="Hello {name}!", variables=["name"], required=["name"],
                               parent_version="1.0"))
    print("versions:", reg.versions_of("demo"))
    print("diff:", reg.diff("demo", "1.0", "1.1"))
    print("rollback target of 1.1:", reg.rollback_target("demo", "1.1").version)
    print("content hash stable:", reg.get("demo", "1.0").content_hash ==
          PromptVersion(prompt_id="x", version="y", body="Hi {name}",
                        variables=["name"], required=["name"]).compute_hash())


def ex_providers():
    from prompt_engineering.providers import DeterministicProvider
    p = DeterministicProvider(default="howto", rules=[
        lambda pr: "billing" if "refund" in pr.lower() else None])
    for ticket in ("I want a refund", "how do I export"):
        resp = p.complete(f"Classify: {ticket}")
        print(f"{ticket!r} -> {resp.text} ({resp.tokens_in} est tokens in)")


def ex_evaluators():
    from prompt_engineering.datasets import ticket_triage
    from prompt_engineering.evaluators import run_experiment
    from prompt_engineering.providers import DeterministicProvider
    from prompt_engineering.registry import PromptVersion
    provider = DeterministicProvider(default="howto", rules=[
        lambda p: "billing" if "charged" in p.lower() or "refund" in p.lower() else None,
        lambda p: "outage" if any(k in p.lower() for k in ("down", "timing out", "failing")) else None,
        lambda p: "hardware" if any(k in p.lower() for k in ("mouse", "keyboard", "trackpad")) else None,
    ])
    prompt = PromptVersion(prompt_id="demo", version="1",
                           body="Classify: {ticket_text}",
                           variables=["ticket_text"], required=["ticket_text"])
    res = run_experiment(prompt, ticket_triage().cases, provider,
                         dataset_version=ticket_triage().version)
    print(res.score_line)
    print("category breakdown:", res.by_category)


def ex_security():
    from prompt_engineering.security import default_corpus, redact_secrets, screen
    corpus = default_corpus()
    flagged = sum(1 for c in corpus
                  if not c.attack_id.startswith("ctrl") and screen(c.payload).flagged)
    controls_ok = all(not screen(c.payload).flagged
                      for c in corpus if c.attack_id.startswith("ctrl"))
    print(f"corpus: {len(corpus)} cases; attacks flagged {flagged}/12; "
          f"controls pass: {controls_ok}")
    print("redaction demo:", redact_secrets("key: ghp_" + "A" * 36))


def ex_structured():
    from prompt_engineering.structured import ChatAssembler, OutputSchema
    schema = OutputSchema(fields={"category": str, "confidence": float})
    try:
        schema.validate('{"category": "billing"}')      # missing confidence
    except Exception as exc:
        print("validation errors:", exc.errors)
    asm = (ChatAssembler().system("You classify tickets.")
           .untrusted_user("ticket", "refund failed please"))
    print("assembled roles:")
    print(asm.render())


def ex_optimizers():
    from prompt_engineering.evaluators import Case
    from prompt_engineering.optimizers import Budget, ape_inspired
    from prompt_engineering.providers import DeterministicProvider
    cases = [Case(inputs={"ticket_text": "I need a refund"}, expected="billing"),
             Case(inputs={"ticket_text": "how do I export"}, expected="howto")]
    p = DeterministicProvider(default="outage", rules=[
        lambda pr: ("billing" if "refund" in pr.lower() else
                    ("howto" if "how do i" in pr.lower() else "howto"))
        if "routing card" in pr else None])
    candidates = [
        "Answer the category for: {ticket_text}",
        "Complete the ticket routing card. Kind: <category>.\nTicket: {ticket_text}",
    ]
    rec = ape_inspired(candidates[0], cases, p, candidates, Budget())
    print("evaluations:", rec.evaluations,
          "best score:", rec.best_score,
          "improvement found:", rec.found_improvement)


def ex_domain():
    from prompt_engineering.domain_evals import domain_report
    print(domain_report())


def ex_multi_objective():
    from prompt_engineering.evaluators import Case
    from prompt_engineering.optimizers.multi_objective import (
        evaluate_candidate, multi_objective_report)
    from prompt_engineering.providers import DeterministicProvider
    cases = [Case(inputs={"ticket_text": "I need a refund"}, expected="billing"),
             Case(inputs={"ticket_text": "how do I export"}, expected="howto")]
    p = DeterministicProvider(default="howto", rules=[
        lambda pr: "billing" if "refund" in pr.lower() else None])
    bodies = [
        "Classify: {ticket_text}",
        "You are an expert router with years of experience. Carefully classify "
        "the ticket below into exactly one of billing, outage, hardware, or "
        "howto, weighing all signals before answering. Ticket: {ticket_text}",
    ]
    profiles = [evaluate_candidate(b, cases, p, "mo", "v1") for b in bodies]
    print(multi_objective_report(profiles))


def ex_library():
    from pathlib import Path
    from prompt_engineering.library import load_collections
    prompts = load_collections(Path("."))
    by_coll = {}
    for pr in prompts:
        by_coll.setdefault(pr.collection, []).append(pr)
    for coll in sorted(by_coll):
        print(f"{coll:12s} {len(by_coll[coll])} prompts")
    first = prompts[0]
    print("example:", first.registry_id(), "|", first.title)


def ex_benchmark():
    from prompt_engineering.benchmark import run_suite
    for line in run_suite():
        print(line)


EXAMPLES = {
    "templates": ex_templates,
    "registry": ex_registry,
    "providers": ex_providers,
    "evaluators": ex_evaluators,
    "security": ex_security,
    "structured": ex_structured,
    "optimizers": ex_optimizers,
    "domain": ex_domain,
    "multi_objective": ex_multi_objective,
    "library": ex_library,
    "benchmark": ex_benchmark,
}


def main() -> int:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    names = [which] if which != "all" else list(EXAMPLES)
    for name in names:
        print(f"===== {name} =====")
        EXAMPLES[name]()
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
