# Lab 12 — Coding-Agent Instruction Optimization

**Objective** — apply the evaluation-driven optimization loop to the *instruction layer* of a coding agent: the AGENTS.md-style file and task prompts that steer repository automation. You will freeze a task set, write a baseline instruction file, measure first-run pass rates, optimize the instruction against the top failure category, and report the delta — the same loop as [Lab 9](./lab-09-dspy-optimization.md) with a different artifact under test.

**Prerequisites** — [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) §5 (coding-agent method); [Lab 3](./lab-03-evaluation-and-regression-testing.md). **Time:** 90–120 minutes. **Materials:** any coding agent you can run locally (CLI agent, IDE agent) against a *locally controlled example project* — nothing public, nothing with real credentials.

## Step 0 — Build the example project (synthetic, original)

Create a small throwaway repo (~5 files: a module with a failing test, a requirements file, a README with a stated convention like "all functions have docstrings"). This is your **fixed world**: deterministic, checkable, safe. The harness that runs the agent is out of scope here — it belongs to the companion [Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering); this lab owns what the *instructions* say.

## Step 1 — Freeze the task set (the test set)

Write 10 small, unambiguous tasks with **deterministic acceptance checks** — each is a natural-language instruction plus a check that passes or fails: "add a `round2()` function; tests must pass", "fix the doctest in utils.py; `python -m doctest utils.py` exits 0", "add docstrings to module `stats`; grep confirms docstrings on all functions". Freeze the set (write it to a file, commit it): **changing tasks mid-optimization invalidates every measurement** — the same sealed-box rule as [Lab 10](./lab-10-evaluation-dataset-design.md).

## Step 2 — Baseline instruction file

Write the AGENTS.md-style baseline the way you would today — role, scope, constraints, definition of done — including at least: test-before-done ("never claim a task is done without running the acceptance check"), scope discipline ("touch only what the task requires"), and a fallback rule ("if a task is ambiguous, stop and ask, do not guess"). Keep it honest and ordinary; a strawman baseline proves nothing.

## Step 3 — Run and score first-attempt pass rate

Run each task in a fresh agent session (fresh context per task — instruction effects are context effects), and record:

```text
pass-on-first-run | pass-after-retries | fail |  + failure category:
  wrong-file / test-ignored / scope-creep / hallucinated-API / asked-unnecessarily
```

The metric is **fraction of tasks passing on the first run** — first-run matters because in production, retries cost budget and latency; score retries separately so an instruction that merely needs five loops shows its cost. Three runs per task if your agent is stochastic; the [Lab 6](./lab-06-long-context-position-effects.md) anti-anecdote rule applies to agents doubly.

## Step 4 — Failure taxonomy, then one targeted change

Tally the categories. Pick the **top one only** — the same one-cause-one-fix discipline as [Lab 8](./lab-08-classification-reliability.md) — and write the instruction change aimed at it: a concrete rule with an example (e.g., if "test-ignored" dominates, add "run the acceptance check *in the repo* and paste its output into your completion message", plus one worked demo of a completed task with its pasted check output — the demo-in-instruction move that mirrors few-shot examples). Diff discipline per the [Meta-Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Meta-Prompting%20and%20Prompt%20Optimization.md): change the minimum, keep the rest byte-identical.

## Step 5 — Re-run the frozen set and report the honest delta

| Instruction | First-run pass rate | Retries used | Failure categories (count) | Notes |
|---|---|---|---|---|
| baseline v1 | x/10 | | | |
| optimized v2 | x/10 | | | |

**Checkpoint — the two-way honesty rule:** if v2 fixed the targeted category but a *new* category appeared (scope-creep vanished, hallucinated-API appeared), that is the result: report both numbers and resist the urge to iterate into a fourth measurement on the same frozen set — re-optimizing against the same tasks after seeing their results is the [optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md)'s test-set leakage in miniature. If you want another iteration, write *new* tasks.

## Step 6 — Version the winning instruction

Treat the instruction file as the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) treats any prompt asset: spec fields, change history, and the frozen task set recorded as its evaluation dataset. "v2 beat v1 by 3 first-run passes on tasks@commit-abc" is the line that makes the file maintainable by the next person.

## Self-assessment

You are done when you can hand over: the frozen task set with checks, the two instruction versions as a clean diff, the pass-rate table with failure categories, and one sentence of the form "the dominant failure was [category]; the rule that fixed it was [rule]; the cost was [side effect or none measured]."

## Going further

The programmatic version: if you have labeled task/outcome data from many runs, the same Bootstrap-style logic applies — worked demos become instruction-file examples, and an optimizer can propose instruction variants you score on the frozen set. That bridge (from hand-optimized instructions to searched ones) is exactly the [optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md)'s §5 frontier; the [Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering) owns the runner that collects the data.
