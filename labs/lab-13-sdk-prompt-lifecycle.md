# Lab 13 — SDK Lab: The Prompt Lifecycle, Executed

The repository's first fully runnable lab: every stage of the prompt lifecycle — register, render, evaluate, version, compare, optimize (bounded), inspect failures, security-check, decide, roll back — executed in Python with the SDK's deterministic provider. No API keys, no network, no cost. Where the other labs teach the judgment, this lab teaches the *mechanics that make the judgment cheap*.

**Prerequisites** — [Lab 3](./lab-03-evaluation-and-regression-testing.md) (test sets and rubrics) and the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md). **Time:** 45–60 minutes, entirely offline. **Works with:** Python 3.8+; zero dependencies (stdlib-only SDK by scope decision).

## Step 1 — Build a fixture router (10 min)

The deterministic provider is your "model": write routing rules that classify support tickets by content keywords, like the ones below:

```python
from prompt_engineering.providers import DeterministicProvider

router = DeterministicProvider(default="howto", rules=[
    lambda p: "billing" if any(k in p.lower() for k in ("refund", "charged")) else None,
    lambda p: "outage" if any(k in p.lower() for k in ("down", "timing out", "failing")) else None,
    lambda p: "hardware" if any(k in p.lower() for k in ("mouse", "keyboard", "trackpad")) else None,
])
```

**Checkpoint:** run the same ticket through twice and confirm identical outputs — determinism is the property that makes everything downstream reproducible. That is the lab's first lesson, felt rather than read.

## Step 2 — Register and evaluate (10 min)

Register `triage@1.0` (the [quickstart](../docs/quickstart.md) shows the exact commands), then evaluate it on the `ticket-triage` dataset:

```bash
PYTHONPATH=src python3 -m prompt_engineering.benchmark | head -8
```

Record: N, mean score, failure count, token total — the four numbers every honest evaluation carries. Identify the two failing cases by reading `case_results`: they are the dataset's boundary canaries.

## Step 3 — Version, optimize, compare (15 min)

Register `triage@1.1` with a clarified body; diff and evaluate it:

```bash
PYTHONPATH=src python3 -m prompt_engineering.cli diff --id triage --old 1.0 --new 1.1
```

Then run a bounded candidate search (Budget max 10 evaluations) on the optimization split. **Record the honest outcome either way**: in the recorded runs, the mutations did not improve scripted routing (the added text was routing-neutral) — an honest no-gain result, reported as such. Your router's rules determine whether yours differs; the discipline is identical.

## Step 4 — Failure analysis (10 min)

Pull the failing cases and write one line each: *which* keyword interaction caused the miss, and *which* intervention the [decision guide's Step 0 table](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) recommends. Boundary canaries resolve by precedence rule in the prompt — not by more examples.

## Step 5 — Security gate and rollback drill (10 min)

Run the security regression gate (`PYTHONPATH=src python3 -m unittest tests.test_security_regression -v`) — the release row every version must pass. Then the rollback: repoint the alias to the last known-good version and verify `rollback_target()`. The whole move is one recorded line — that immediacy is the payoff of registry discipline.

## Self-assessment

You are done when you can: (1) state the four-number evaluation record (N, mean, failures, tokens) for your version pair; (2) name the two boundary failures and their causes; (3) show the optimizer's honest outcome with its budget spent; (4) demonstrate the rollback in one command; and (5) explain — in one sentence each — which steps a live-model deployment would make *slower or costlier* and why the offline lab still teaches the right habits (the answer: split discipline, sealed tests, and recorded budgets are model-independent; only the scores change).

## Going further

Swap in a *second* router with different rules and re-run Step 3 — you have now simulated a model change: re-optimization, re-evaluation, and the regression comparison, exactly the [Versioning guide's model-change trigger](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md), at zero cost. Then write your own three-rule router for a domain you know (email triage? incident severity?) and repeat the whole lab — the fixture you build is the transferable skill.
