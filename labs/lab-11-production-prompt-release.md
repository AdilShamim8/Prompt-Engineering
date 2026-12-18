# Lab 11 — Production Prompt Release: Regression and the Rollback Decision

**Objective** — take a prompt change through the production release decision: regression checks before shipping, monitoring hooks after, and a written rollback decision. The engineering skill is not writing prompts — it is *deciding when to ship one*, with evidence.

**Prerequisites** — [Lab 3](./lab-03-evaluation-and-regression-testing.md) and [Lab 10](./lab-10-evaluation-dataset-design.md) (you need a test set with splits and canaries); [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md). **Time:** 60–90 minutes. **No live product needed** — the "production" here is a table of runs you keep, which is exactly what the discipline looks like at small scale.

**Materials** — the triage prompt from [Lab 8](./lab-08-classification-reliability.md) or [Lab 9](./lab-09-dspy-optimization.md) as v1.0; the improved candidate as v1.1 (your one fix from Lab 8's Step 4, or the optimized program from Lab 9).

## Step 1 — Write the prompt spec (the release record)

Fill the spec template from the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) for v1.0 — ID, version, owner, task, inputs, output contract, model config, evaluation dataset, acceptance criteria, known limitations. The spec *is* the difference between a prompt that ships and text that gets pasted. If the acceptance-criteria line is empty, stop: you are not ready to evaluate a change, only to watch one.

## Step 2 — The regression gate

Run v1.0 and v1.1 side by side on your full test set, three runs each, and fill the release table:

| Version | Clear accuracy | Boundary accuracy | Canary set (5 straddlers) | Tokens/call | p95 latency (if measurable) |
|---|---|---|---|---|---|
| v1.0 | | | | | |
| v1.1 | | | | | |

**Checkpoint — the three gates, in order:** (1) **no-regression gate**: v1.1 beats or ties v1.0 on *every* row a customer feels — a prompt that gains 3 points on clear tickets while losing boundary tickets has traded visible wins for invisible losses; (2) **cost gate**: tokens/call within budget (an optimized prompt's demos are exactly the cost that creeps); (3) **canary gate**: all 5 canaries pass — straddlers fail first in production, so they gate the release here, not the averages.

## Step 3 — The rollback decision, written

Write the one-paragraph decision, in this exact shape:

```text
RELEASE v1.1: [ship | hold | rollback]
Evidence:      [the table's deltas]
Rollback when: [the observable condition that reverts it] — e.g., boundary
               accuracy in weekly runs drops below [v1.0 number − 2] for
               two consecutive checks
Owner:         [who watches], cadence: [when]
```

The rollback *condition* is the whole point — decided now, while you are calm, not during the incident when you are not. A release without a pre-declared rollback condition is a bet, not a decision.

## Step 4 — Simulate the regression event

Ship v1.1 (in your table world). Then simulate: create five "next week" tickets (new vocabulary, one new failure mode), run them under both versions, and act on your Step 3 condition exactly as written. Did the condition fire when it should? Did it stay silent when it should? A rollback rule that never fires is as broken as one that always does — tune the threshold and note the change (this is threshold calibration, and it deserves its own line in the spec's change history).

## Step 5 — Post-release: what monitoring actually watches

Write the three monitoring lines a real deployment of this prompt needs (the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md)'s production section has the full list): the accuracy proxy (abstention and escalation rates — *not* raw accuracy, which needs labels), the cost line (tokens/call trend), and the drift tripwire (class-distribution shift, the earliest signal of vocabulary drift). Each line: what is watched, what threshold, what happens at threshold.

## Self-assessment

You are done when the package exists and is internally consistent: spec (with acceptance criteria and rollback condition), release table, decision paragraph, and the simulated regression drill with its observed outcome — and you can answer "would you ship this?" in one sentence pointing at the table, not at your gut.

## Going further

Add a **model-change regression** to the drill: run v1.1 on a second model (or a colleague's different model), and write the model-change trigger note from the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) — the same regression table, now with a model-swap row, is the artifact that catches "the provider updated us silently" before customers do.
