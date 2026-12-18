# Automatic Prompt Optimization with DSPy

Manual prompting tops out. You write a prompt, eyeball a few outputs, tweak wording, and repeat — and each iteration costs attention while proving nothing. This guide teaches the programmatic alternative: describe the task as a typed specification, then let an optimizer search for prompts that maximize a metric you chose, on a dataset you split honestly. The framework used is [DSPy](https://dspy.ai/) (verified against DSPy 3.5.0, 2026-12-18), and the discipline is the one the [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md) already established: nothing is adopted without a measured result on held-out data.

This is the deepest single addition of the book-integration upgrade; its companion labs ([Lab 9](../labs/lab-09-dspy-optimization.md), [Lab 10](../labs/lab-10-evaluation-dataset-design.md), [Lab 12](../labs/lab-12-coding-agent-instruction-optimization.md)) make you run the loop yourself.

## Before You Start

**Learning objectives** — after this guide you can: state what manual prompting costs and when it stops scaling; write a DSPy signature and program; split a dataset so optimization cannot peek at the test set; choose among the bootstrap-family, MIPROv2, and GEPA optimizers by data budget and risk; run an optimize-validate-test cycle and read its results honestly; and extend the same loop to coding-agent instructions.

**Prerequisites** — [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md) (metrics, splits, regression discipline — this guide assumes them); Python fluency (you will read and write short programs); curriculum position: [§3.14](../CURRICULUM.md#tier-e--operate-and-maintain). The manual techniques being replaced, not obsoleted, are in the [Meta-Prompting guide](./Meta-Prompting%20and%20Prompt%20Optimization.md); the production wrapper is the [Versioning guide](./Prompt%20Versioning%20and%20Maintenance.md).

## Why Manual Prompting Stops Scaling

Four costs grow faster than your ability to pay them:

1. **The search space is combinatorial.** Instructions, example choice, example order, output format, temperature — a prompt is a point in a high-dimensional space, and you are exploring it one dimension at a time by hand.
2. **You cannot see what you cannot measure.** A wording tweak that helps ten inputs hurts four others; without a fixed test set you never notice the losses, you only remember the wins.
3. **Every model change resets the search.** The prompt tuned on last year's model is this year's baseline; hand-optimization does not survive provider updates, while a program plus a dataset can be re-optimized in minutes.
4. **Hand-written prompts encode luck, not process.** The knowledge of *why* this instruction beat that one lives nowhere — an optimized program carries its provenance (which demos, which metric, which split) with it.

The response is not "prompt harder" but "make the prompt the output of a measured process": declare the task, collect examples, pick a metric, let a search algorithm propose prompts, and keep only what survives validation. DSPy's name for that stance is *programming, not prompting*.

## DSPy Fundamentals

DSPy (MIT-licensed, from Stanford NLP) separates *what your program does* from *how the model is prompted to do it*. The pieces, in the order you meet them:

**Signature — the typed task declaration.** A signature names inputs and outputs and, in its class form, carries the instruction in the docstring:

```python
import dspy

class TicketClassify(dspy.Signature):
    """Classify a customer support ticket into exactly one category."""
    ticket: str = dspy.InputField(desc="The raw ticket text")
    category: str = dspy.OutputField(desc="One of: billing, outage, hardware, howto")
```

The equivalent inline form is the string `"ticket -> category"`, but the class form's docstring and field descriptions are what the optimizer tunes and what your team reads. A signature is deliberately smaller than a prompt: no role, no examples, no formatting rules. Those are generated — and *tuned* — later.

**Module — the behavioral unit.** Modules wrap a signature with a strategy:

```python
classifier = dspy.Predict(TicketClassify)          # plain ask
classifier = dspy.ChainOfThought(TicketClassify)   # asks for reasoning first
```

Other built-ins include `dspy.ReAct` (tool loops), `dspy.Refine` and `dspy.BestOfN` (attempt-and-correct strategies; the older `Assert`/`Suggest` control flow was replaced by these). A module's job is to render a prompt *around* the signature at call time — which is exactly the surface an optimizer rewrites.

**LM configuration.** One global line, any provider or local backend:

```python
lm = dspy.LM("openai/gpt-5-nano")        # or "ollama_chat/llama3.2:1b" for local
dspy.configure(lm=lm)
```

Local endpoints work through the OpenAI-compatible pattern (`api_base="http://localhost:..."`), and `dspy.utils.DummyLM` exists for offline unit tests — the no-paid-API path this repository's labs use.

**Dataset and metric.** Optimization needs fuel and a ruler: a split of labeled examples (`dspy.Example(...).with_inputs("ticket")`) and a function scoring `(example, prediction) -> bool or float` (0/1 exact-match for classification; a graded or LLM-judged score for open tasks). The [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md) covers metric design; the rule here: the metric is the optimizer's objective — a noisy or gameable metric will be exploited by the search.

**Optimizer (teleprompter) — the search algorithm.** It compiles a program against the trainset with the metric, producing a tuned program with prompts and demonstrations baked in:

```python
optimizer = dspy.BootstrapFewShot(metric=my_metric)
optimized = optimizer.compile(classifier, trainset=trainset, valset=valset)
optimized.save("ticket_classifier.json")   # the tuned prompt is now an artifact
```

**How the pieces fit** — the assembly line a program passes through:

```text
signature (what)  →  module (strategy)  →  optimizer (search)  →  compiled program (tuned prompts + demos)
        ↑                   ↑                    ↑                        │
   your design          your choice        trainset + metric          evaluated on valset,
                                                                     judged on test set
```

Everything upstream is your engineering judgment; everything downstream is measured search. The compiled program is the equivalent of a hand-tuned prompt — except you know which data produced it, and can regenerate it when the model changes.

## An Original Optimization Experiment

The full experiment — dataset, baseline, metric, optimizer runs, and honest results — is [Lab 9](../labs/lab-09-dspy-optimization.md); this section walks the design so the lab is a run, not a surprise. The task: **support-ticket triage**, classifying synthetic tickets into four categories.

**1. Task definition.** Input: free-text support ticket. Output: one of `billing | outage | hardware | howto`. Business value: routing accuracy, because a misrouted ticket costs a human re-assignment.

**2. Labeled dataset (synthetic, original).** 120 tickets written for this repository — three per (category × surface form): short/angry, verbose/polite, and ambiguous-boundary cases (a "refunded but still charged" ticket straddling billing and outage). Ambiguity is deliberate: class-boundary failures are the instructive ones, which is why [Lab 8](../labs/lab-08-classification-reliability.md) probes them by hand.

**3. Splits.** 60 train / 20 validation / 40 test, stratified by category, **split once before any optimization** and the test set sealed. This is the discipline the [dataset-design lab](../labs/lab-10-evaluation-dataset-design.md) teaches in full; the one-sentence version is *the test set is a lockbox you open exactly once, at the end*.

**4. Baseline — the manual prompt.** A deliberately honest baseline, the kind a competent engineer would write by hand:

```text
You are a support agent router. Classify the ticket into exactly one category:
billing, outage, hardware, howto.
Rules: prefer billing for anything about charges, refunds, or subscriptions;
prefer outage for reports that something is down or slow for many users;
prefer hardware for physical-device issues; otherwise howto.
Reply with the category word only.
```

**5. Metric.** Deterministic exact-match on category (a program-checkable output contract, per the [Structured Outputs guide](./Structured%20Outputs%20and%20Schema%20Prompting.md) — the metric can be strict because the output is constrained).

**6–8. Optimize, validate, test.** Bootstrap few-shot on the trainset, select on the validation set, then the single sealed-test run — with the **honesty rule stated up front**: if the optimizer's gain does not survive the test set, the experiment reports that. The lab's fixture mode uses `DummyLM`-style canned outputs so every step is runnable offline with deterministic scoring; the live-API mode records model, version, date, and settings per the [CONTRIBUTING](../CONTRIBUTING.md) testing rules.

**9. Error analysis.** The confusion matrix over the test set, read category by category: which boundary pairs get swapped and why — the same taxonomy discipline as [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md).

**10. Reproducibility.** Fixed splits (seeded), fixed DSPy version pin, the compiled program saved as an artifact, metric code in the repo. A reader with the repo can re-run the loop; a reader without API access can still run the fixture mode end to end.

## The Optimizer Landscape

Verified present in DSPy 3.5.0. Order is roughly ascending cost and ambition:

| Optimizer | Core idea | Data needed | Search strategy | Computational cost |
|---|---|---|---|---|
| `LabeledFewShot(k)` | Attach k labeled examples as demos — no LM calls in the search | A handful of labeled examples | None (deterministic pick) | Trivial |
| `BootstrapFewShot` | Run your program on the trainset; keep the traces that pass the metric as demos | Small trainset (tens) + metric + a working program | One bootstrapping pass (few LM calls) | Low |
| `BootstrapFewShotWithRandomSearch` (alias `BootstrapRS`) | Repeat bootstrap with shuffled seeds; pick the best program on the valset | Trainset + valset | Random restarts over demos | Moderate (candidates × bootstrap cost) |
| `MIPROv2` | Joint instruction + demo search (Bayesian-guided proposal, scored on valset) | Trainset + valset; budget knobs (`auto="light"/"medium"/"heavy"`) | Instruction proposals × demo subsets × valset scoring | High (dozens–hundreds of candidate evals) |
| `GEPA` | Evolutionary: keep a population of prompts, reflect on metric feedback, mutate survivors | Trainset + valset + a *reflection* LM | Reflective evolution over prompt candidates | High; reads metric feedback, not just scores |

**Choosing by situation, not ambition:**

- **First try / small data:** `BootstrapFewShot`. Cheap, hard to misuse, and its result is interpretable (which demos helped).
- **Unstable program (variance across runs):** `BootstrapFewShotWithRandomSearch` — the restarts directly address demo-order luck.
- **Instruction is the bottleneck** (your demos are fine but the framing is weak): `MIPROv2`, budgeted with `auto="light"` first. Note the API shape: `num_trials` is a **compile-time** parameter of MIPROv2, and the `auto` presets set it for you (you pass either `auto` or the manual knobs, not both).
- **You have a metric that returns feedback text, and budget for reflection:** `GEPA` — it is the one optimizer that reads *why* a candidate failed, which pays off when plain scores plateau.

**Shared failure mode — overfitting to the valset.** Every optimizer above selects on validation data; a small valset plus a big search equals a prompt that learned the valset's quirks. The defenses are structural: split discipline (the test set never touches selection), watching the train→val gap, and preferring the cheapest optimizer that beats baseline — the same "simplest tool that wins" rule the [Few-Shot guide](./Few-Shot%20Mastery%20and%20Example%20Selection.md) applies to examples. When **not** to use any of them: no labeled data yet (fix the dataset first — optimizing against noise), or the program's failure is architectural (wrong model, wrong task decomposition — no prompt search fixes that; see the [decision guide](./Prompt%20Selection%20Decision%20Guide.md)).

**The alternatives this sits among** — manual prompting (cheap, unmeasured), model-assisted refinement (the [Meta-Prompting guide](./Meta-Prompting%20and%20Prompt%20Optimization.md) — measured by you, executed by a model one variation at a time), example-only optimization (Bootstrap-family: fixes demos, leaves instruction fixed), instruction optimization (MIPROv2/GEPA: rewrites the instruction text), and fine-tuning (changes *weights*, not prompts — stronger, costlier, and out of this repository's instruction-layer scope). These are **different tools with different cost profiles, not a progression** — a repo of one-shot scripts may never need anything past manual; a nightly-evaluated product may start at Bootstrap and graduate to MIPROv2 the day regression data accumulates.

## The Evaluation-Driven Optimization Loop

The workflow that wraps everything above — the same discipline as the [regression pipeline](./Prompt%20Evaluation%20and%20Testing.md) in the Evaluation guide, now with a search step:

```text
Baseline → Evaluate → Diagnose → Optimize → Validate → Test → Release
   │           │           │           │           │         │        │
 your best   on valset  error      search on    valset    sealed    version +
 manual      metric     taxonomy   trainset     gain?     test set  record
```

The two gates that make the loop honest:

1. **Validate before you believe.** The optimizer's reported gain is a training-time claim. The valset check confirms it transferred off the search data.
2. **Test once, at the end.** The sealed test set is the release decision. Re-optimizing because the test number disappointed means the test set just became a second validation set — data leakage through the back door. If the test result is bad, the honest response is to change the program design and collect *new* held-out data, not to re-run the search aimed at the leak.

**Data leakage** beyond the obvious: duplicate tickets across splits (a ticket in both train and test inflates every score — dedupe before splitting), leakage through features (if your metric or demos encode test-set answers, the search will find it), and temporal leakage (production tickets drift; a random split hides that — see [Lab 10](../labs/lab-10-evaluation-dataset-design.md) for split *design*).

**Metric selection** is the highest-leverage decision: exact match rewards correctness, graded rubrics reward direction, LLM-judged scores reward whatever the judge prefers (calibrate judges per the [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md) before trusting one as an optimizer's objective). An optimizer handed a gameable metric will find the game.

**Repeated trials:** one optimization run is one sample from a noisy process. Where it matters (comparing optimizers, reporting a release number), run the compile multiple times with different seeds and report the spread — the same anti-anecdote rule as [Lab 6](../labs/lab-06-long-context-position-effects.md)'s three-runs-per-cell.

**Optimization budgets** are part of the design, not an afterthought: candidate-evaluation calls cost money and time before the program ships. Set the budget (number of candidates × valset size × calls per candidate) before starting, the same way you set a test-set size — and record it in the run's notes.

**Model-specific differences:** an optimized prompt is fitted to one model family. Changing the LM is a regression event — re-run the loop and re-evaluate (the [Versioning guide](./Prompt%20Versioning%20and%20Maintenance.md) treats this as the model-change trigger).

**Cost and latency reporting:** an optimizer that buys 4 accuracy points by tripling average prompt length (more demos, longer instructions) may be a net loss at scale. The release report for an optimized program always includes tokens-per-call and latency, next to accuracy — the [decision guide](./Prompt%20Selection%20Decision%20Guide.md)'s production section defines the arithmetic.

## Optimizing Coding-Agent Instructions

The same loop applies to the instructions a coding agent runs under — the AGENTS.md-style files and task prompts that steer repository automation. The method (developed in [Lab 12](../labs/lab-12-coding-agent-instruction-optimization.md), which runs it against a locally controlled example project):

1. **Fix the task set first.** A fixed set of small coding tasks with deterministic acceptance checks (tests that pass or fail — objective and free). Frozen tasks are the test set; changing them mid-optimization invalidates everything.
2. **Write the baseline instruction file** the way you would today: role, scope, constraints, definition of done. Diff discipline from the [Meta-Prompting guide](./Meta-Prompting%20and%20Prompt%20Optimization.md) applies — you want measurable deltas, not rewrites.
3. **Define the metric:** fraction of tasks whose acceptance checks pass on the first agent run. (First-run matters: an instruction that merely needs five retries is bad in a way the metric should feel — score retries, or cap them.)
4. **Categorize failures** — wrong file touched, test ignored, scope creep, hallucinated API — and aim optimization at the top category, not at everything.
5. **Optimize the instruction as the prompt:** search over instruction variants (by hand with A/B discipline, or programmatically — the same Bootstrap/MIPRO logic applies, with demos becoming worked task examples in the instruction file).
6. **Compare against the baseline on the frozen task set**, report the delta and its cost, and version the winning instruction file like any other prompt asset.

The harness that *runs* the agent — tool plumbing, sandboxing, orchestration — belongs to the companion [Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering); this repository owns the instruction layer: what the file says, how it is evaluated, and when its changes ship.

## Honest Limits

- **Optimization amplifies your metric, your data, or your confusion — pick one.** A wrong metric produces confidently wrong prompts; a biased dataset produces prompts that excel at your bias.
- **Small-data ceilings are real.** Bootstrap-family needs tens of examples; MIPROv2 and GEPA want more, and if you do not have it, the honest label is "not enough data to optimize — collect first."
- **The compiled program is a black box to stakeholders until you explain it.** Optimizers pick demos and instructions that score well, not ones that read well; the release report must state what the program now does differently from the baseline.
- **A framework does not remove the need for judgment.** Signature design, metric choice, and split discipline remain human decisions — the optimizer only executes the search within them.

## Practice

**Exercise 1 (paper only).** Take the ticket-triage task above and design the *splits* on paper: given the 120-ticket dataset with the three surface forms, how do you stratify? Which tickets are your canaries for overfitting? Write down your answer before opening [Lab 10](../labs/lab-10-evaluation-dataset-design.md) and compare.

**Exercise 2 (no code).** For each scenario, name the optimizer you would reach for and one reason it might be the wrong call: (a) 30 labeled examples, first optimization ever; (b) 500 examples, demos stable but instruction weak; (c) a metric that returns qualitative feedback, budget approved. Then check the table above — did the data sizes match your instincts?

**Exercise 3 (runs in Lab 9).** The full experiment: build the program, run the baseline, optimize, and report the valset and sealed-test results honestly — including "the gain did not survive" if that is what the numbers say.

## Further Reading

- [DSPy documentation](https://dspy.ai/) — signatures, modules, optimizers, and the `trainset/valset/test` workflow (verified against DSPy 3.5.0, 2026-12-18)
- [DSPy source repository](https://github.com/stanfordnlp/dspy) — Stanford NLP, MIT license
- Berryman & Ziegler, *Prompt Engineering for LLMs* (O'Reilly, 2024) — Part II Ch 7 for the taming-unreliability background this optimization replaces/augments
- Taylor, *Context Engineering with DSPy* (O'Reilly, 2026) — Ch 2–3 for the programmatic view, Ch 6 for optimizer depth; see the [reading guide](../references/books.md)
- Huyen, *AI Engineering* (O'Reilly, 2025) — Ch 5's evaluation-driven adaptation discipline; see the [reading guide](../references/books.md)
