# Lab 7 — Prompt Assembly: Placement and Budget

**Objective** — build the skill of *assembling* a prompt deliberately: what goes in, in what order, and at what token budget. You will take one task, build three structurally different assemblies of the same components, measure them against each other, and leave with a placement table — the same artifact the [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) argues from and this lab produces.

**Prerequisites** — Stage 1 of the curriculum; [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) (position effects); [Lab 6](./lab-06-long-context-position-effects.md) if you have not already measured position effects on your own stack. **Time:** 45–60 minutes. **Works with:** any major chat model.

**Materials** — a task with real assembly choices: a 1-page policy document (synthetic — write any fictional expense policy, ~600 words), a 3-question FAQ block, and this request: "Answer the employee's question using the policy; cite the section you used."

## Step 1 — Component inventory

Write down the components your prompt needs: instruction, the policy document, the FAQ, the question, output contract (answer + citation), and any missing-information rule. Estimate each component's token count (a token ≈ ¾ of a word for English prose — rough but consistent). This inventory is the budget: the question is never what fits, but what earns its tokens.

## Step 2 — Build three assemblies

```text
A — Instruction-first:  instruction → contract → policy → FAQ → question
B — Question-anchored:  question → instruction → policy → FAQ → contract
C — Sandwich:           instruction → policy → FAQ → question → contract →
                        question restated in one line
```

Assembly C exists because [Lab 6](./lab-06-long-context-position-effects.md) and Liu et al. found position effects at the *edges* of long inputs — the question at both ends is the counter-move when the context is long.

## Step 3 — Measure (3 runs each)

Ask the same three questions (one answerable from policy, one answerable from FAQ, one answerable from neither — the abstention case) under each assembly, three runs each, recording correct/incorrect/cited correctly. Your table:

| Assembly | Q1 (policy) | Q2 (FAQ) | Q3 (neither) | Notes |
|---|---|---|---|---|
| A | x/3 | x/3 | x/3 | |
| B | x/3 | x/3 | x/3 | |
| C | x/3 | x/3 | x/3 | |

**Checkpoint:** record your prediction *before* running (which assembly wins where?) — and compare after. Predicting is the skill; confirming is the evidence.

## Step 4 — Budget arithmetic

For the winning assembly, compute: tokens of relevant material per total tokens sent (the context-efficiency ratio from the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md)). Then test one budget cut: remove the FAQ (does Q2 still resolve — was it earning its tokens?). Record the trade.

## Self-assessment

You are done when you can answer, from your table: which component order your model favors for this length, whether the sandwich paid for its extra tokens, and which component you cut without losing a correct answer — with numbers, not impressions.

## Going further

Design the *worst* assembly you can (question buried mid-policy, contract last) and measure the damage — the failure catalogue is as instructive as the win column. Then vary length: double the policy with filler sections and see whether the ranking flips (position effects are length-dependent — the honest result "ranking held at this length" is a finding too).
