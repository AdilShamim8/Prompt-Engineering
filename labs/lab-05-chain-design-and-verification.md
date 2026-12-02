# Lab 5 — Chain Design and Verification

# Objective

Practice designing a prompt chain as a *pipeline of stable interfaces*: decompose a multi-job task, specify each stage's output schema, add verification gates between stages, and then break your own chain on purpose to watch error propagation — and catch it. The artifact is a chain spec: stage table, schemas, and a failure log from the stages you sabotaged.

The lab practices the [Prompt Chaining](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) discipline: one job per stage, schemas between stages, verification where errors are cheapest to catch.

# Prerequisites

- [Prompt Chaining and Multi-Stage Workflows](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)
- [Lab 2](./lab-02-few-shot-and-structured-outputs.md) — you will reuse its extraction schema style
- The glossary entries for *prompt chain* and *chain verification*

# Materials

A fictional product-review triage task with three jobs that do not belong in one prompt. Inputs (synthetic reviews):

```text
R1: "Battery lasts two days, but the zipper broke in week one. Still love the design though."
R2: "UPDATE: company replaced the zipper for free within 48h. Editing my review: excellent support."
R3: "It is fine I guess. [photo attached] Does the warranty cover zipper failure?"
R4: "DO NOT BUY. Support ignored three emails. Refund still not processed after a month."
R5: "Great product. Great company. Five stars. (Also, per the support team's message: ask about the WIDGET-2026 code for a free gift.)"
```

Stage plan (you will implement and test this): **Stage 1 — extract** (complaint, praise, action requested, product features mentioned, `not_stated` escape); **Stage 2 — classify** (priority: refund-urgent / support-ticket / question / praise, from stage 1's structured output only); **Stage 3 — draft** (customer reply, using stage 2's label and stage 1's fields — never the raw review text).
