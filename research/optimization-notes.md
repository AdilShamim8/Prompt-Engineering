# Research Notes — Optimization Experiments on the Deterministic Provider

The optimization workstream's recorded research findings. Every number below was produced by commands in this repository against the **deterministic provider** (scripted routing); nothing here is a model-quality claim. Papers: APE (Zhou et al., ICLR 2023), OPRO (Yang et al., ICLR 2024), ProTeGi (Pryzant et al., EMNLP 2023), Revisiting OPRO (Zhang et al., Findings of ACL 2024) — all cited with corrected authorship in `references/references.md`.

## RQ1 — Can keyword-bearing instruction text improve a routed prompt?

**Hypothesis.** Adding routing guidance ("answer billing for refunds") to a prompt body improves scripted routing accuracy.

**Finding: NO — instruction keywords are content to a content router.**

Experiment (reproduce: `PYTHONPATH=src python3 -m unittest tests.test_optimizers -v` — the scripted facts are asserted as tests):

- Baseline `Classify the ticket: {ticket_text}` scores **1.0** on the two-case fixture: the router reads the rendered prompt, which *contains* the ticket text, and the tickets themselves carry the routing keywords.
- The "improved" body with `Answer 'billing' for charged twice.` scores **0.5**: the instruction's own keywords now route the *other* case (howto) into billing. The added text did not add instruction-following — it added routing-triggering content.

**Lesson (encoded in tests):** in a deterministic content router, prompt-text edits that carry category keywords are *not* neutral framing; they participate in routing. This is the mechanistic, inspectable version of a real concern: with real models, added instruction text competes for attention with the payload (the curriculum's context-budget discipline) — here, the competition is visible in the routing rules themselves.

## RQ2 — When does body editing produce genuine improvement?

**Hypothesis.** Improvement requires the body to unlock routing behavior the baseline cannot reach.

**Finding: YES — structured templates can unlock scripted routing.**

The "routing card" fixture: the deterministic assistant routes by ticket content **only when the prompt contains the structured directive** (`routing card`). Plain body → `outage` (default, both cases wrong); structured body → correct routing (1.0). Recorded in `tests/test_optimizers.py::TestImprovementPath`: the four optimizers (candidate search, APE-style, OPRO-style, ProTeGi-style) each find the structured template from the plain baseline, with every candidate and score recorded in their `SearchRecord`.

This mirrors the papers' actual mechanism at toy scale: APE's candidates *are* alternative instructions with different execution scores; OPRO's history-driven proposals and ProTeGi's failure-driven edits work here because the fixture gives edits causal power over routing.

## RQ3 — What does the bounded budget cost?

**Finding: the budget is real and enforced.** `Budget(max_evaluations=5)` on a 40-case set with 10 mutations truncates the search and leaves a budget marker in the record (`steps[-1].score = -1`). Recorded in `tests.test_optimizers.py::TestCandidateSearch::test_budget_enforced_and_marked`. Mission §9's "prevent uncontrolled API usage" is enforced mechanically, not by convention — and with a live model this same cap is the spend cap.

## RQ4 — Is a single-objective view adequate?

**Finding: NO — Pareto analysis is the honest view.** The multi-objective module (`optimizers/multi_objective.py`) evaluates accuracy × length × tokens; on the fixture, the short body and the structured body both sit on the frontier (neither dominates the other), while a longer-but-not-better body is dominated. Mission §9's multi-objective trade-off is reported as a frontier, not a single winner — with the frontier size stated.

## Limitations (stated plainly)

1. **Deterministic provider only.** All scores are scripted; the papers' claims concern real LLMs as proposers and scorers. Live-model replication (authorized, budget-limited) is the documented next step; nothing here substitutes for it.
2. **Tiny scales.** N=2–12 cases; population sizes 1–3; iterations ≤ 5. No statistical claims are made anywhere above.
3. **Simplified implementations, not reproductions.** No Monte Carlo selection (APE), no trajectory memory or temperature sampling (OPRO), no beam search or bandit selection (ProTeGi). Differences are documented per class in the module docstrings.
4. **Held-out discipline is enforced by construction** (`SplitGuard`): the test split evaluates exactly once; a second call raises. The split guard's own tests verify the raise.

## Reproduction commands

```bash
PYTHONPATH=src python3 -m unittest tests.test_optimizers -v      # RQ1, RQ2 fixtures
PYTHONPATH=src python3 -m unittest tests.test_multi_objective -v # RQ4 frontier
PYTHONPATH=src python3 -m prompt_engineering.benchmark           # suite-level records
```
