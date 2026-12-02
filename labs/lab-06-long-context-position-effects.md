# Lab 6 — Long-Context Position Effects

# Objective

Measure *lost in the middle* on your own model, with your own documents — then fix a long-context prompt using the finding. The artifact is a position-effects table: answer accuracy at controlled answer positions (top / middle / bottom) across document lengths, plus one redesign that measurably moves the weak positions.

The lab grounds the [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) in your own measurement, and practices the honest-sampling discipline from [Lab 3](./lab-03-evaluation-and-regression-testing.md).

# Prerequisites

- [Long-Context and Context Management](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)
- [Lab 3](./lab-03-evaluation-and-regression-testing.md) — you will build a small scored set

# Materials

Build three synthetic "documents" by pasting filler paragraphs (any neutral text — product blurb boilerplate works) around one planted fact:

```text
PLANTED FACT: The Larkspur project was originally scheduled to launch on
March 14 but slipped to April 2 after the supplier audit.
```

Make three versions — short (~2k tokens), medium (~8k), long (~16k+) — and for each length, three positions for the planted fact: near the top, the exact middle, near the bottom. The question, always last: "When did the Larkspur project launch, and did that date change? Answer from the document only.

# Steps

## Step 1 — Run the 3×3 grid

For each length (short/medium/long) and each position (top/middle/bottom), ask the launch-date question. Run each cell **three times** (position effects are noisy; single runs are anecdotes) and record correct/incorrect per run.

## Step 2 — Build the position-effects table

| Length | Top | Middle | Bottom |
|---|---|---|---|
| ~2k | x/3 | x/3 | x/3 |
| ~8k | x/3 | x/3 | x/3 |
| ~16k+ | x/3 | x/3 | x/3 |

**Checkpoint:** where is your model's weak cell? If middle-at-long is your worst, you just reproduced Liu et al.'s U-curve on your own stack. If your grid is flat, say so honestly — some models handle middles better now, and "the effect did not reproduce at my lengths" is a legitimate finding that changes the redesign priorities.

## Step 3 — Redesign against your finding

Pick the redesign your table justifies: (1) restructure — planted facts moved to the edges, filler demoted; (2) locate-then-read — a first call that finds the relevant section, a second that reads only it (the map-reduce instinct from the [chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)); or (3) question-anchoring — the question restated at the top AND bottom, documents in between. Re-run the weak cells three times each.

**Checkpoint:** record the before/after for the weak cell only — that comparison is the redesign's evidence. One sentence: which redesign you chose, why your table justified it, and what it cost (an extra call? more tokens?).

# Self-assessment

You are done when, without looking back:

- Your table has all nine cells, three runs each, with the honest sample size stated.
- You can state your model's weak cell in one sentence — or state honestly that no U-curve reproduced at your lengths.
- Your redesign was chosen *because of* your table, and you can explain the causal link.
- You re-ran the weak cells and recorded the before/after difference.
- You can name the trade-off of your redesign (latency, tokens, complexity) without prompting.

# Going further

- **Chunking boundaries:** repeat with the fact split across a paragraph boundary vs. intact — does the retrieval instinct (structure-aware chunking) show up in your results?
- **Question placement:** move the question to the very top instead of the bottom and re-run the grid — interaction effects between question position and answer position are where the practical placement rules come from.
- **Interview artifact:** a position-effects table with an honest "did not reproduce" cell is a *stronger* portfolio story than a perfect U-curve — it demonstrates measurement over recitation. See [portfolio and take-home](../interview-prep/portfolio-and-takehome.md).
