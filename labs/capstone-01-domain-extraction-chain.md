# Capstone — Domain Extraction Chain

A two-to-three-week guided project that combines Labs 1–5 into one end-to-end system and one written report. It is designed as the portfolio centerpiece: the artifact set interviewers can walk through with you (see [portfolio and take-home](../interview-prep/portfolio-and-takehome.md)).

# Objective and scope

Pick a domain you know or invent one (support tickets, recipes, medical intake notes — synthetic data only). Build a small domain extraction chain — the pattern from [Lab 5](./lab-05-chain-design-and-verification.md) — evaluated and documented to the standard of [Lab 3](./lab-03-evaluation-and-regression-testing.md) and hardened with the attack log from [Lab 4](./lab-04-injection-red-teaming.md). The deliverable is not the chain; it is the *evidence package*: baseline, schema, golden set, scores, failure log, and an honest limits section.

# Milestones

1. **Data and baseline (2–3 hours):** Gather 25–40 synthetic inputs in your domain, including edge cases and at least two inputs the system should decline. Record the zero-shot baseline per [Lab 1](./lab-01-prompt-anatomy-and-baselines.md).
2. **Extraction stage (2–3 hours):** Schema with escape values and `source_quote` anchors; few-shot set chosen per [Lab 2](./lab-02-few-shot-and-structured-outputs.md); measured against the baseline.
3. **Chain and gates (3–4 hours):** Add the classification stage and drafting stage per Lab 5; add the schema-validation gate and the rule gate; sabotage once and log the catch.
4. **Evaluation and hardening (3–4 hours):** Build the 20-case golden set with a rubric per Lab 3; run the attack corpus per Lab 4; record scores, regressions, and one accepted-risk decision.
5. **Report (2–3 hours):** 1–2 pages: design rationale, measured results, failure modes the system catches, known limits, and what you would do next with another week. The limits section is what a reviewer reads first — write it first, not last.

# Deliverables and rubric

| Deliverable | Passing standard |
|---|---|
| Input set | 25+ synthetic inputs incl. declines and edge cases |
| Baseline table | Vague vs. structured prompt, measured, per Lab 1 |
| Chain spec | Three stages, written schemas, gates named |
| Golden set scores | Per-field accuracy; failure classes, not just counts |
| Failure log | One propagation sabotage caught by a gate, plus ≥3 injection attacks with outcomes |
| Report | Design rationale + honest limits; no unbacked claims |

# Non-goals (scope discipline)

No fine-tuning, no retrieval infrastructure (simulated retrieval is fine), no production code — this is a learning artifact. If the domain needs real personal data, pick a different domain.

# Self-assessment

Passing the capstone means you can hand the evidence package to a prompt-engineering interviewer and answer, from the artifacts: why this schema, where a failure gets caught, what the score was and was not, and what you accepted as a known limit — the four questions that define production judgment.
