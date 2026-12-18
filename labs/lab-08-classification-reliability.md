# Lab 8 — Classification Reliability: Boundaries and Sensitivity

**Objective** — find out where a classifier prompt *breaks*, not just where it works: class-boundary failures, sensitivity to wording, and variance across runs. You leave with an error taxonomy — the artifact that tells you whether your fix should be examples, abstention, or redesign — and with the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md)'s Step 0 table filled from your own data.

**Prerequisites** — [Lab 3](./lab-03-evaluation-and-regression-testing.md) (test sets, rubrics — assumed); [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md). **Time:** 60–90 minutes. **Works with:** any major chat model.

**Materials** — a 4-class support-ticket triage task (billing / outage / hardware / howto), 30 synthetic tickets you write yourself: 6 clear per class, plus 6 *boundary pairs* — tickets deliberately straddling two classes ("charged twice after cancelling" = billing or outage?). The boundary pairs are the point of this lab.

## Step 1 — Baseline with an output contract

Classify all 30 tickets with the router prompt from the [optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md)'s experiment section, three runs each, schema-constrained output (`{"category": "..."}`). Record accuracy on clear tickets vs. boundary tickets separately — the two numbers *are* the diagnosis.

**Checkpoint:** if your clear-ticket accuracy is not ≥ 95%, fix the basics first (per the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) Step 0) — boundary analysis on a broken baseline is noise.

## Step 2 — Sensitivity probe

For 5 clear tickets, create wording variants that preserve the meaning but change register: angrier, more polite, more verbose, with irrelevant details added, and with the key fact buried mid-paragraph. Re-run. Score flips: same class / different class per variant. This is your prompt's **sensitivity profile** — a prompt that flips class on register alone is fragile in a way accuracy alone never showed.

## Step 3 — Boundary map and abstention design

For each boundary pair, run both classes' *labels* — does the prompt waver (different runs pick different classes)? Then add an abstention rule to the contract: `{"category": "billing|outage|hardware|howto", "confidence": "high|low", "if_low_then": "escalate"}`. Re-run the pairs. The design question: does explicit abstention on boundary tickets route them to a human more often than it misroutes them? Record the 2×2: correct-route / misroute / abstain-on-boundary (good) / abstain-on-clear (bad — you over-tuned the threshold).

## Step 4 — Fix and re-measure

Apply exactly **one** fix — the top entry of your taxonomy — and re-run the 30-ticket set. Candidate fixes, matched to causes: boundary examples (few-shot on the worst pair), decision rules (the explicit routing rules), or the abstention threshold. The discipline is the [Few-Shot guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)'s: one change, one measured delta.

## Self-assessment

You are done when you can hand someone: (1) the two-number accuracy split (clear vs. boundary), (2) the sensitivity profile (which registers flip it), (3) the abstention 2×2, and (4) a one-line conclusion of the form "the boundary X/Y confusions are caused by [cause], so the fix is [intervention], which moved boundary accuracy from A to B at the cost of [what]."

## Going further

Add a fifth class (`account`) with only 3 examples — class-imbalance effects on rare classes are the next failure layer. And run the whole set on a second model if you have access: the boundary map *is* the portability test for classifier prompts.
