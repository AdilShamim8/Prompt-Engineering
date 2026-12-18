# Lab 9 — DSPy Optimization: Manual Baseline vs. Optimized Program

**Objective** — run the complete evaluation-driven optimization loop from the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) on the support-ticket triage task: a manual baseline prompt versus a programmatically optimized program, compared on a sealed test set. This is the guide's original experiment, made runnable — and the point is the *discipline* (splits, sealed test, honest reporting) as much as the framework.

**Prerequisites** — [Lab 3](./lab-03-evaluation-and-regression-testing.md); [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) (all of it). **Time:** 2–3 hours with an API key, or ~60 minutes in fixture mode. **Framework:** DSPy 3.5.0 (pin it: `pip install dspy==3.5.0`); Python 3.10–3.15.

## Setup — two modes, one honest path

This repository is dependency-free by scope decision; this lab is the **isolated, optional exception** — create a virtual environment, do not add anything to the repository's validation path:

```bash
python -m venv .dspy-lab && .dspy-lab/bin/pip install "dspy==3.5.0"
```

- **Live mode** (an API key for any major provider, or a local model via Ollama / an OpenAI-compatible endpoint): `dspy.LM("openai/gpt-5-nano")` or `dspy.LM("ollama_chat/llama3.2:1b")`. Record model, version, date, and settings per [CONTRIBUTING](../CONTRIBUTING.md).
- **Fixture mode** (no key, no network): `DummyLM` from `dspy.utils` supplies canned outputs, so every *workflow* step below still runs deterministically. Fixture-mode results are marked illustrative; only live-mode numbers count as observations. In fixture mode you are practicing the pipeline, not measuring a model.

## Step 1 — Dataset (synthetic, original)

Write (or take from the [guide's spec](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md#an-original-optimization-experiment)) 120 tickets, three per (category × surface form): short/angry, verbose/polite, boundary-straddling. Label them `billing|outage|hardware|howto`. Split **once**, stratified by category: 60 train / 20 val / 40 test. Sealed box: write the test set to a file, commit it, and do not look at it again until Step 6.

```python
import dspy

ticket = dspy.Example(ticket_text="charged twice after cancelling",
                       category="billing").with_inputs("ticket_text")
```

## Step 2 — Signature and baseline program

```python
class TicketClassify(dspy.Signature):
    """Classify a customer support ticket into exactly one category."""
    ticket_text: str = dspy.InputField()
    category: str = dspy.OutputField(desc="One of: billing, outage, hardware, howto")

baseline = dspy.Predict(TicketClassify)   # zero-shot: the manual-prompt equivalent
```

The guide's hand-written router prompt is the *other* baseline — run both if you want the full comparison (manual prompt vs. zero-shot signature vs. optimized).

## Step 3 — Metric (deterministic)

```python
def exact_match(example, pred, trace=None):
    return pred.category.strip().lower() == example.category.strip().lower()
```

Strict because the output is a single constrained token — no judge needed. (For open-ended tasks you would design a graded or calibrated-judge metric; that path is the [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md).)

## Step 4 — Optimize on train, select on val

```python
optimizer = dspy.BootstrapFewShot(metric=exact_match)
optimized = optimizer.compile(baseline, trainset=trainset, valset=valset)
optimized.save("triage_optimized.json")     # the tuned program is an artifact
```

Run `BootstrapFewShot` first (the safe first try per the guide's table). If you have budget, add a second compile with `BootstrapFewShotWithRandomSearch` and note the valset delta — that is the demo-variance fix paying for its extra calls.

## Step 5 — Error analysis on validation

Build the confusion matrix over the valset for the optimized program: which boundary pairs swapped? Read it against your ticket design — the straddlers you planted should be the failures you see. This is where you decide whether to iterate (new compile with more demos targeted at the worst pair) or accept.

## Step 6 — The sealed test (once)

Evaluate baseline **and** optimized on the 40-ticket test set, and record the honest table:

| Program | Val accuracy | Test accuracy | Tokens/call (avg) | Notes |
|---|---|---|---|---|

**Checkpoint — the two honesty rules from the guide:** the valset number is a claim, the test number is the verdict; and if the gain did not survive, *that is the result* — write "did not survive the test set" as your finding, not as your shame. Then compute tokens-per-call (optimized prompts are usually *longer* — demos ride along) and state the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md)'s per-resolution arithmetic: is the accuracy delta worth the token delta at your volume?

## Self-assessment

You are done when you can show, from artifacts: the split discipline (test set untouched until Step 6), the baseline-vs-optimized comparison with val *and* test numbers, the confusion matrix and its reading, the token/latency cost of the gain, and one sentence on which optimizer you would graduate to next and when (per the guide's choosing-by-situation table).

## Going further

Re-compile with `MIPROv2(metric=..., auto="light")` and compare against the bootstrap result on the same splits (budget: `auto` presets set trial counts — you pass `auto` *or* the manual knobs, not both; `num_trials` is a compile-time parameter). Then the acid test of reproducibility: re-run the entire pipeline from a fresh venv and confirm you get the same numbers — an experiment you cannot re-run is a rumor.
