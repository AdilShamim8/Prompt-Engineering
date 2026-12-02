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
