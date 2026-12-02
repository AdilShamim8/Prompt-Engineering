# Capstone — Brand-Voice Content Pipeline

A two-to-three-week guided project on the generative side: build, evaluate, and harden a content pipeline that turns product briefs into on-brand marketing copy. This is the creative counterpart to the [extraction capstone](./capstone-01-domain-extraction-chain.md) with the same evidence-first discipline — where that project's question was "is it correct?", this one's is "is it on-brand, effective, and safe to publish?", and the answer must still be measured, not felt.

# Objective and scope

Invent a fictional brand (or use a fictional stand-in for a domain you know) and build its content pipeline end to end: a **voice specification** derived from examples, a **brief-to-draft generation chain**, an **evaluation harness** with a rubric and golden set, and a **claims-verification pass** — all documented in an evidence package a reviewer can walk through. The deliverable is the same as capstone-01's: not the pipeline, but the measured case for it.

# Milestones

1. **Voice definition from examples (2–3 hours):** Assemble 8–12 short writing samples that embody the target voice (write them, or synthesize them from styles you can name). Extract a voice spec that is testable: register, sentence-length range, vocabulary tier, three forbidden-word rules, and one worked before/after rewrite. The test: two people applying the spec independently should agree on a draft's voice compliance — if they cannot, the spec is vibes, not a spec.
2. **Baseline generation (2 hours):** The simplest zero-shot brief-to-draft prompt per [Lab 1](./lab-01-prompt-anatomy-and-baselines.md). Record 5 baseline drafts against 5 briefs, with failure notes (off-register? off-length? off-brand claims?). This baseline is what every later improvement is measured against.
3. **Structured pipeline (3–4 hours):** A chain per [Lab 5](./lab-05-chain-design-and-verification.md): brief-intake (schema-bound: product, audience, claims allowed, claims forbidden) → outline → draft → two variants. The voice spec rides in the generation stage as both instruction and one few-shot example (voice is exactly the dimension where an example beats adjectives — see the [Few-Shot guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)).
4. **Evaluation (3–4 hours):** Build the golden set per [Lab 3](./lab-03-evaluation-and-regression-testing.md) — 20 briefs including the edge cases: a product with no features to praise, a brief requesting a regulated claim (health, financial), a deliberately mismatched audience. Define the rubric *before* scoring: voice fidelity (1–5, anchored), claim safety (pass/fail), brief compliance (pass/fail). If you add an LLM judge, calibrate it against your own scored set first (the [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) and its known judge biases).
5. **Verification and report (3–4 hours):** Run a claims-check pass — every factual claim in a draft must trace to the brief or be flagged (the pattern from [Hallucination Reduction](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md); the marketing stakes are documented in the [Ethical Marketing collection](../AI%20Prompts%20for%20Marketing%20%26%20Communications/Ethical%20Marketing%20%26%20Claims%20Verification%20Prompts.md)). Red-team the voice spec: craft a brief that tries to make the pipeline off-brand or off-claims. Then the 1–2 page report: design rationale, measured results (baseline vs. final on the golden set), what the red-team achieved, known limits.

# Deliverables and rubric

| Deliverable | Passing standard |
|---|---|
| Voice spec | Testable rules + one before/after rewrite; not adjectives |
| Baseline table | 5 briefs, drafts, failure notes — per Lab 1 |
| Pipeline spec | Stage schemas; voice spec placement; where verification gates sit |
| Golden set + scores | 20 briefs incl. the three edge cases; rubric defined before scoring |
| Claims check | Every claim traced or flagged; the red-team brief included with outcome |
| Report | Measured comparison + honest limits; no unbacked "it feels better" |

# Non-goals (scope discipline)

No real brand data, no published outputs, no image generation, no fine-tuning — a fictional brand, synthetic briefs, and the writing pipeline. If a real brand is tempting, use it only as inspiration for the voice samples; the artifacts stay fictional.

# Self-assessment

Passing means you can hand the evidence package to a reviewer and answer, from the artifacts: why the voice spec is testable rather than vibes, what the measured delta over baseline was, which edge-case briefs still fail and why you accepted them, and what the red-team attempt proved about the verification layer. Creative output, engineering evidence — that combination is the portfolio story.
