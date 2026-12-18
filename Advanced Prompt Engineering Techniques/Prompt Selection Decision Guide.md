# Prompt Selection Decision Guide

Every prompting problem has more than one candidate solution: a simpler prompt, more examples, better context, retrieval, automatic optimization, tool calling, or fine-tuning — and the wrong move is usually the most *impressive* one. This guide is the decision layer: a repeatable framework for choosing the intervention, with the quality, cost, latency, complexity, and maintainability trade-offs stated explicitly rather than discovered in production. Its sources are the adaptation-decision material in the AI-engineering tradition (Huyen, *AI Engineering*, Ch 5 — see the [reading guide](../references/books.md)) and this repository's own guides, which each own one row of the decision.

## Before You Start

**Learning objectives** — after this guide you can: classify a failing prompt by its *cause* before choosing a fix; walk the intervention ladder in order (simplest first); read and build the decision table; make the production trade-off arithmetic (tokens, latency, routing); and write the "we chose X over Y because" line a reviewer needs.

**Prerequisites** — Stage 3 through Tier D ([Evaluation](./Prompt%20Evaluation%20and%20Testing.md) above all — you cannot compare interventions without a metric and a test set); curriculum position: [§3.16](../CURRICULUM.md#tier-e--operate-and-maintain). The interventions themselves live in their own guides: examples ([Few-Shot](./Few-Shot%20Mastery%20and%20Example%20Selection.md)), context ([Long-Context](./Long-Context%20and%20Context%20Management.md)), retrieval ([RAG](./RAG%20Prompting.md)), tools ([Tool Use](./Tool%20Use%20and%20Function%20Calling.md)), optimization ([Automatic Prompt Optimization](./Automatic%20Prompt%20Optimization%20with%20DSPy.md)); fine-tuning is out of this repository's instruction-layer scope (companion [AI-Engineering repository](https://github.com/AdilShamim8/AI-Engineering)).

## Step 0 — Diagnose Before You Prescribe

The most common decision error is choosing an intervention for the *symptom* ("outputs are wrong") instead of the *cause*. Run the diagnosis first, then match:

| Symptom | Likely cause | First candidate | Wrong first move |
|---|---|---|---|
| Right format, wrong content | Missing knowledge in context | Retrieval / better context | More examples (redundant) |
| Right approach, inconsistent details | No output contract | [Structured outputs](./Structured%20Outputs%20and%20Schema%20Prompting.md) | Fine-tuning (expensive way to fix formatting) |
| Correct on common inputs, wrong on edge cases | Coverage gap | Targeted examples ([Few-Shot guide](./Few-Shot%20Mastery%20and%20Example%20Selection.md)) | Longer instructions (bloats every call) |
| Fluent, confident, fabricated | Unverifiable generation | [Grounding + citation](./Hallucination%20Reduction%20and%20Source%20Verification.md) | "Be honest" instruction (not a real constraint) |
| Fails multi-step tasks as a whole | Task too big for one call | [Chaining](./Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) | Bigger single prompt (budget + position problems) |
| Right answer, wrong shape for downstream code | Serialization gap | Schema + validation gate | Model change (an API problem, not a model problem) |
| Works for you, varies across runs | Sampling variance | Lower temperature / self-consistency ([Reasoning guide](./Reasoning%20Patterns%20and%20Verification.md)) | Instruction edits (will not fix variance) |
| Prompt was fine; now it is not | Model or drift regression | Re-evaluate, diff behavior ([Versioning guide](./Prompt%20Versioning%20and%20Maintenance.md)) | Silent prompt tweak (hides the regression event) |

The discipline: **one cause, one candidate, one measured comparison** — not a grab bag.

## The Intervention Ladder

Try in order; measure at each rung; stop as soon as the metric clears the acceptance bar. Each rung costs more than the one below it in some currency.

1. **Fix the prompt's specification.** Missing output contract, ambiguous instruction, no missing-information policy — the [Beginners guide](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) fundamentals. Cheap, instant, no new machinery. This rung fixes a remarkable share of "we need RAG" problems that were actually "the prompt never said what good looks like."
2. **Fix the context.** Right material, right amount, right position ([Long-Context guide](./Long-Context%20and%20Context%20Management.md) — including its placement findings). Still no new machinery.
3. **Add examples.** Edge-case coverage by demonstration ([Few-Shot guide](./Few-Shot%20Mastery%20and%20Example%20Selection.md)). First rung with a training-set smell: examples must be representative and maintained.
4. **Decompose.** Chain the task into stages with verification gates ([Chaining guide](./Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)). More calls, more latency, real engineering — and a far more debuggable system.
5. **Retrieval (RAG).** When required knowledge does not fit in the prompt and changes over time ([RAG guide](./RAG%20Prompting.md)). New infrastructure (index, retrieval quality, freshness); the prompt layer still matters (grounding instructions, citation rules).
6. **Tools.** Deterministic operations the model must not do in its head: arithmetic, lookups, side effects under validation ([Tool Use guide](./Tool%20Use%20and%20Function%20Calling.md)). Strongest correctness guarantee per rung — the interpreter is a verifier.
7. **Automatic optimization.** When you have labeled data, a metric, and a stable program worth tuning ([Automatic Prompt Optimization guide](./Automatic%20Prompt%20Optimization%20with%20DSPy.md)). Search cost, and the result is fitted to a specific model family.
8. **Fine-tuning.** Out of scope here — the companion [AI-Engineering repository](https://github.com/AdilShamim8/AI-Engineering) owns it. The decision boundary: fine-tuning pays when you need style/behavior shaping at scale, a domain lexicon, or latency/ token shrinkage beyond what prompting buys — and it inherits the same evaluation discipline.

**The universal rule:** the cheapest intervention that meets the acceptance criteria wins — not the most sophisticated. Rung 3 meeting the bar beats rung 7 meeting the bar by more than the accuracy column suggests.

## The Decision Table

The comparison the mission asks for, in one view (typical relative scale: $ low → $$$ high):

| Intervention | Quality ceiling | Cost to build | Cost per call | Latency | Complexity added | Maintainability |
|---|---|---|---|---|---|---|
| Simpler/better prompt | Baseline | $ | $ | baseline | none | highest — text anyone can read |
| More examples | + | $ | $$ (tokens) | + tokens | example set to maintain | high; examples rot with the task |
| Better context / placement | + | $ | $$ (tokens) | + tokens | none (same call) | high |
| Chaining | ++ (verifiable stages) | $$ | $$ × stages | × stages | pipeline code, gates | medium; stages debuggable |
| RAG | ++ (grounded) | $$$ | $$$ (retrieval + gen) | ++ | index + retrieval infra | medium-low; freshness pipeline |
| Tool calling | ++ (deterministic ops) | $$ | $$ | + | tool defs + validation | medium; tools are testable code |
| Auto optimization | ++ (searched) | $$$ (search budget) | $$ (often longer prompts) | + | optimizer + dataset + pinned version | medium; fitted to model family |
| Fine-tuning | +++ (style/latency) | $$$$ | $ (small model) | − (faster small model) | training pipeline + MLOps | lowest; retrain cycle |

Read the table with two cautions. First, these are *typical shapes, not universal facts* — your task, model, and volumes move every cell (verify with your own numbers; see Practice). Second, the columns interact: a fine-tuned small model's per-call savings can repay its training cost only at volume; optimization's quality gain can be eaten by its longer prompts' token bill. The arithmetic below is how you make those interactions explicit.

## Production Trade-Off Arithmetic

Three calculations settle most intervention decisions:

**1. Cost per resolution.** What a *successful* interaction costs, not what a call costs:

```text
cost per resolution = (calls per attempt × attempts per resolution × tokens × rate)
                     + infrastructure amortized per resolution
```

A prompt that resolves in 1.2 attempts at 800 tokens beats a cheaper 400-token prompt needing 3 attempts — the resolution denominator is where cheap interventions hide their retry loops. RAG adds per-resolution retrieval cost; a fine-tuned small model cuts per-call cost but adds amortized training; optimization often *raises* tokens-per-call (longer, demo-laden prompts) while cutting attempts — this is exactly the number that tells you whether that trade was worth it.

**2. Latency budget.** Chain-of-thought and self-consistency multiply latency by their step/sample counts; chains multiply by stages; RAG adds retrieval hops. The question is not "is it slower" but "does p95 stay inside the product's budget" — and self-consistency's k× is often the first casualty of a latency cap.

**3. Context efficiency.** Tokens of *relevant* material per total tokens sent: a measure of what you are paying for. The [Long-Context guide](./Long-Context%20and%20Context%20Management.md) covers what to include; the decision here is whether step 2 (prune) or step 5 (retrieve) owns the fix — a prompt that is 90% boilerplate filler and 10% signal is a routing decision, not a formatting one.

**Model routing concepts.** When task mix varies, routing — simple/fast model for easy traffic, capable/expensive model for the rest, decided by a cheap classifier or rules — changes the table: interventions apply *per route*, and the acceptance bar differs per route. Routing is an architecture decision (companion [System-Design-For-AI repository](https://github.com/AdilShamim8/System-Design-For-AI)); what stays here is the prompt-layer rule: each route needs its own baseline, test set, and regression check.

**Missing-context handling** rides along with any intervention that fetches context (RAG, tools): define the policy for empty/failed retrieval *before* shipping — abstain, fall back to a conservative answer, or ask the user — and make it a tested path, not an implicit behavior ([Structured Outputs guide](./Structured%20Outputs%20and%20Schema%20Prompting.md)'s missing-information contract). An intervention whose failure mode is "answer confidently from nothing" has a silent security hole as a feature.

**Regression after model changes.** Any prompt-level intervention survives a model swap only by accident; the discipline is to re-run the evaluation suite on the new model *before* switching traffic, expecting to re-climb the ladder one or two rungs (the [Versioning guide](./Prompt%20Versioning%20and%20Maintenance.md)'s model-change trigger, and the [optimization guide](./Automatic%20Prompt%20Optimization%20with%20DSPy.md)'s re-optimization note). Budget for this at intervention time: the more rungs you climbed, the more there is to re-verify.

## Writing the Decision Down

Every intervention decision is a two-sentence record (in the PR, the prompt spec, or the run notes): *"Symptom → diagnosed cause. We chose [intervention] over [next rung] because [metric delta at what cost], on [test set, date]."* The sentence forces the diagnosis and the measurement to exist, and it is what a reviewer — or you, six months later after a model swap — actually needs. [Lab 11](../labs/lab-11-production-prompt-release.md) drills the full version of this record; the [trade-offs QA](../interview-prep/trade-offs-qa.md) rehearses saying it out loud.

## Common Mistakes

1. **Prescribing before diagnosing** — the table above run right-to-left: "we have RAG, where can we use it?"
2. **Skipping rungs.** Optimization (rung 7) on a prompt that never had an output contract (rung 1) buys search over an unspecified target.
3. **Comparing interventions without a metric.** Every "it feels better" comparison between rungs is an anecdote; the [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md) is the prerequisite for *this* guide, not just for prompts.
4. **Ignoring the per-call/per-resolution difference** — the retry-loop blindness above.
5. **Choosing for the demo, not the decade.** An intervention nobody on the team can maintain is a future outage; the maintainability column is a real column.

## Practice

**Exercise 1 (paper).** For each case, name the diagnosed cause and the rung, in one line each: (a) a summarizer that invents a figure not in the source; (b) a classifier at 96% that misses a rare-but-critical class; (c) an invoice parser that returns valid JSON with the total sometimes as a string; (d) a research assistant whose answers are right but cite nothing. Check against the Step 0 table — did the diagnoses precede the prescriptions?

**Exercise 2 (arithmetic).** Prompt A: 400 tokens, 3.0 attempts per resolution. Prompt B: 800 tokens, 1.2 attempts. At a flat per-token rate, which is cheaper per *resolution*, and by what factor? (Compute it — the answer is not 2×; the resolution denominator bends it.)

**Exercise 3 (any model).** Take one real task and take it up one rung *with a measurement*: baseline prompt, then one intervention from the ladder, evaluated on 20 inputs with a rubric. Write the two-sentence decision record. If the intervention lost, keep the record anyway — a measured negative is a deliverable.

## Further Reading

- Huyen, *AI Engineering* (O'Reilly, 2025), Ch 5 — the adaptation-levers comparison this guide compresses; see the [reading guide](../references/books.md)
- The intervention guides themselves — each row of the ladder is one guide, each with its own honest-limits section
- [interview-prep/trade-offs-qa.md](../interview-prep/trade-offs-qa.md) — the same decisions rehearsed aloud, with scoring rubrics
