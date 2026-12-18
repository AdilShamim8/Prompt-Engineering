# Lab 10 — Evaluation Dataset Design: Splits, Leakage, and Drift

**Objective** — build the dataset that makes every other lab honest: a labeled set with designed splits, a leakage audit, and a drift story. A prompt is only ever as good as the dataset it was judged on; this lab is where "60/20/40" stops being folklore and becomes a *decision* you can defend.

**Prerequisites** — [Lab 3](./lab-03-evaluation-and-regression-testing.md); [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) (test-set construction, judge calibration). **Time:** 90–120 minutes. **No framework needed** — this lab is paper and Python (stdlib only), and its output is a dataset spec.

## Step 1 — Define the label space before writing examples

Write the class definitions *first*, with decision rules — for the ticket-triage task: what makes a ticket "billing" vs. "outage" when both could apply? A one-line precedence rule ("charge problems beat availability problems when both appear"). Ambiguity is inevitable; *undocumented* ambiguity is what corrupts labels. Your label spec is the dataset's first artifact.

## Step 2 — Write examples to a design, not to convenience

80 tickets across 4 classes, drawn against an explicit **coverage grid**: (class) × (surface form: short/angry, verbose/polite) × (boundary: clear, straddling). Fill every cell — the straddling cells matter twice as much as their size suggests, because they are where the model's *decision rule* is tested, not its vocabulary. Convenience sampling (whatever you feel like writing) produces datasets that flatter prompts — every class gets easy examples.

## Step 3 — Split with intent

```text
train 60 (75%) — fuels optimization; stratified by class AND by surface form
val   20 (25%) — selection; same stratification
test  40 (held) — sealed at design time, opened once, at the end
```

Split decisions to write down and defend: (1) **stratify by both dimensions** — a valset with no angry tickets cannot detect angry-ticket regressions; (2) **boundary pairs go in the same split** — a straddler in train and its twin in test is a leak; (3) **dedupe first** — near-duplicate tickets across splits inflate every score silently; (4) if you can timestamp, split **temporally** as well (train on older tickets, test on newer): random splits flatter prompts on stationary data while production data drifts.

## Step 4 — The leakage audit (the heart of this lab)

Walk this checklist against your actual files — each is a real failure mode from the [optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md#the-evaluation-driven-optimization-loop):

| Audit | Test | Status |
|---|---|---|
| Exact duplicates across splits | hash/normalize + set intersection | ☐ |
| Near-duplicates (same incident reworded) | manual scan of boundary pairs | ☐ |
| Boundary twins split apart | same underlying issue, two labels → same split | ☐ |
| Test labels leaked into demos/metric | grep test-set strings in train materials | ☐ |
| Temporal inversion (future informing past) | timestamp ordering | ☐ |
| Metric itself gameable | can a trivial cheat pass it? (e.g., always "billing" on your class balance) | ☐ |

The last row deserves its own probe: compute the **majority-class baseline** on your test set. If your prompt scores below majority-class, the honest report starts there — a dataset where 50% is one class makes "50% accuracy" a coin.

## Step 5 — Drift story and canary set

Write the two-paragraph drift story for your dataset: what changes in production (new products → new ticket types; angry spikes after outages; vocabulary churn) and which drift your test set would *miss* by design. Then mark 5 canaries: straddlers whose correct label depends on the precedence rule — they are the earliest-warning failure cells in a regression run, per the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md)'s monitoring hooks.

## Step 6 — Version the dataset

Write a dataset card (in a comment block or README next to your files): label spec, coverage grid counts, split rule and seed, audit results, date, and known skew ("no non-English tickets; register skews formal"). Datasets are versioned assets exactly like prompts — a number without its dataset version is already stale.

## Self-assessment

You are done when another person can regenerate your exact splits from your card (seed + rule), your leakage audit table has every box checked with evidence, your majority-class baseline is computed and stated, and you can name one thing your dataset *cannot* detect and why (the honest-skew line).

## Going further

Hand-label 10 tickets twice, a week apart (or have a colleague do it) and measure **your own inter-rater agreement** — the number that tells you how much of your metric's noise is label noise. Then design the 20-ticket *interview* variant of this dataset for a new domain you know: the transfer of the method is the real skill.
