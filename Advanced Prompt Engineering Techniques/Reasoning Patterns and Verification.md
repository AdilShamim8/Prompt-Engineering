# Reasoning Patterns and Verification

When a task needs actual inference — multi-step arithmetic, constraint satisfaction, planning, comparing alternatives — the *shape* of your prompt decides whether the model reasons at all, reasons correctly, or reasons convincingly-but-wrong. This guide collects the reasoning patterns that research has validated (each is already cited in [references.md](../references/references.md)), teaches when each applies, and above all teaches the verification habits that separate reasoning from theater.

The central caution comes first: **displayed reasoning is not the same as faithful reasoning.** A chain-of-thought can be fluent, plausible, and wrong; the model generates steps that *look* like the reasoning a careful human would write, but that text is not a window into the model's internal computation. The research literature calls this the faithfulness question, and the practical consequence is simple: you evaluate the *answer* (checkable: arithmetic, units, constraints, evidence), never the style of the reasoning trace. Every pattern below is paired with the verification move that earns trust in it.

## Before You Start

**Learning objectives** — after this guide you can: choose among chain-of-thought, step-back, least-to-most, self-consistency, and program-assisted patterns by task shape; know when plain zero-shot beats all of them (answer-first beats explain-first when you only need the answer); run each pattern's verification move; and spot the failure mode where reasoning text rationalizes a wrong answer.

**Prerequisites** — [Beginners guide](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) §3 (CoT basics); curriculum position: [§3.15](../CURRICULUM.md#tier-e--operate-and-maintain). The structured-output machinery these patterns produce answers with is the [Structured Outputs guide](./Structured%20Outputs%20and%20Schema%20Prompting.md); evaluation discipline is the [Evaluation guide](./Prompt%20Evaluation%20and%20Testing.md).

## Pattern 1 — Chain-of-Thought, With a Ceiling

The base pattern (Wei et al. 2022; zero-shot variant, Kojima et al. 2022): ask for intermediate steps before the answer. The ceiling: it helps multi-step tasks and *hurts* simple ones (the extra tokens are pure overhead and a new place to go wrong — see "When not to use" below), and its trace is unverified by construction.

**Worked example** — the verify-then-answer shape:

```text
Q: Our team of 7 books flights. 3 already have seats. The airline charges
$310 per seat plus a $40 one-time booking fee per transaction. If we book
all remaining seats in one transaction, what is the total cost?

Reason step by step, then answer with just the number on the final line.
```

Expected trace: remaining = 7 − 3 = 4 seats → 4 × $310 = $1,240 → + $40 fee → **$1,280**. The verification move: the arithmetic is checkable by hand or code; if you have a schema, require `{"reasoning": "...", "answer": <number>}` so the answer field is machine-checkable (the trace stays prose). A run that returns $1,280 with a wrong trace, or a right trace with $1,240, tells you which half failed — separating the two is why the schema has two fields.

## Pattern 2 — Step-Back Prompting

Ask a general principle *before* the specific case (Zheng et al. 2023): the abstraction primes retrieval of the right concepts, and the specific answer inherits them.

```text
First, state the general rule for when a JavaScript `finally` block runs
relative to `return` statements inside `try`. Then use that rule to answer:
what does this function log, in order?

function f() { try { return "a"; } finally { console.log("b"); } }
```

**When to use:** questions that look like facts but are actually rule applications (API semantics, legal/policy thresholds, physics relations). **When not:** pure fact lookups (a step-back question about a fact is a detour) and tasks with no rule underneath (the "general principle" is then invented — a hallucination surface). **Verification:** the stated rule must itself be checkable (docs, spec, citation) — an invented rule poisons everything downstream of it, so check the premise, not just the conclusion.

## Pattern 3 — Least-to-Most Decomposition

Explicitly solve ordered subproblems, each building on the previous (Zhou et al. 2022) — the prompt-side sibling of the [chaining guide](./Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)'s pipeline approach.

```text
I need to seat 3 teams (A: 2, B: 3, C: 1 people) at 2 tables of 3, with
no team split across tables. Solve in order:
(1) How many seats are needed in total? Does capacity suffice?
(2) Given that, which teams must share a table?
(3) Given that, write one valid seating arrangement.
```

The design choice that makes it work: **you** write the decomposition ladder (or a first prompt generates it and you review it before stage 2 runs) — the sequencing is the part models get wrong under length pressure. **When to use:** problems whose sub-results feed later steps (capacity → sharing → arrangement). **When not:** when subproblems are independent (parallel calls are cheaper than a fake ladder) or when the task is one step wearing a costume. **Verification:** each rung's output is independently checkable (arithmetic, constraint) — a wrong rung fails loudly *before* the answer, which is the whole point: errors surface early, at their source.

## Pattern 4 — Self-Consistency

Sample the reasoning N times, take the majority answer (Wang et al. 2022): majority voting over sampled paths. It buys variance reduction — the model's stochastic sampling is turned from a liability into an instrument.

```text
[Same problem statement as Pattern 1.]
```

Run k = 5 samples (temperature > 0), extract each answer, take the mode. What to report: the **answer distribution** — 4 votes $1,280, 1 vote $1,240 — not just the winner. The margin *is* the confidence signal the model cannot otherwise give you (the closest thing to a calibration readout a black-box API offers). **When not:** when answers are free-text (majority needs a canonical form first — cluster or grade them), or when every sample agrees on something checkably wrong (consensus ≠ correctness — a shared systematic error votes unanimously). Cost: k× inference. **Verification:** still verify the *winning* answer externally; consensus is a filter, not a proof.

## Pattern 5 — Program-Assisted Reasoning (PAL/PoT)

Let the model write *code* as its reasoning medium (Gao et al. 2023; PAL paper) — Python is the reasoning trace, and the interpreter is the verifier. Where CoT does arithmetic in prose (a place tokens drift), PAL does it in a runtime (exact).

```text
Write Python that computes this and prints only the final number; do not
execute anything else:

seats_needed = 7 - 3
price = 310 * seats_needed + 40
print(price)
```

**When to use:** anything with arithmetic, dates, string logic, or combinatorics — the class of tasks where the model's symbolic drift is the dominant error source. **When not:** tasks with no mechanical core (judgment calls do not benefit), or when you cannot execute code (an un-executed PAL trace is just CoT with worse formatting). **Verification is built in:** the interpreter checks it — the strongest verification of the five patterns, because it is *external* and *deterministic*. (Framework note: DSPy's old `ProgramOfThought` module for this was removed in 3.5 — `dspy.ReAct` with a code tool or a plain generate-then-execute chain does the same job; see the [optimization guide](./Automatic%20Prompt%20Optimization%20with%20DSPy.md).)

## Pattern 6 — Candidate Generation and Selection

Generate several candidates deliberately different, then score them against explicit criteria in a second call — two roles, two prompts (criterion judge + generator), the [chaining guide](./Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)'s stage separation applied to reasoning.

```text
[Stage 1] Propose 3 seating arrangements, each violating a *different*
           soft preference (we would rather not split teams across rooms).
[Stage 2] Score each against: hard constraints met? soft-preference cost?
           Explainability to stakeholders? Output a 1–line verdict each.
```

**When to use:** planning and design spaces where one-shot answers hide the space (trade-off problems, scheduling, architecture sketches). **When not:** when criteria are subjective and unweighted (stage 2 becomes a vibes contest — write the weights first), or a single correct answer exists (do not elect one truth from candidates; verify it). **Verification:** the selection criteria are the machine-checkable part — state them as hard constraints, and stage 2's verdicts are auditable evidence.

## The Cross-Pattern Comparison

| Pattern | What it buys | Verification move | Dominant failure | Use when |
|---|---|---|---|---|
| Chain-of-thought | Stepwise quality on multi-step tasks | Check answer field; verify arithmetic separately | Rationalized wrong answers (plausible trace, wrong conclusion) | Default for multi-step tasks |
| Step-back | Correct rule application | Check the stated rule against a source | Invented general principles | Rule-application questions |
| Least-to-most | Ordered subproblem solving | Check each rung independently | Wrong decomposition ladder | Feeding dependencies between steps |
| Self-consistency | Variance reduction, confidence signal | Verify winner externally; report the margin | Consensus on a systematic error | Stochastic tasks, checkable answers |
| PAL | Exact symbolic execution | Interpreter (built-in, deterministic) | Un-executed code; wrong problem coded | Arithmetic, dates, string logic |
| Candidates + selection | Explicit design-space search | Hard-constraint criteria, auditable verdicts | Vibes-based selection | Trade-off and planning problems |

## Common Mistakes

1. **Reasoning-first when answer-first suffices.** If you only need the answer and it is checkable, a bare question plus a check beats a 300-token trace (cheaper, fewer drift surfaces). Explain-first is for multi-step tasks; it is a pattern, not a default.
2. **Treating trace quality as answer quality.** A clean trace is a *style* score; verified answers are the only *correctness* score. Never grade the trace instead of the answer (and never let an LLM judge do so either — trace-pretty outputs win beauty contests while being wrong).
3. **Irreproducible self-consistency.** Reporting a majority vote without k, temperature, and the distribution is an anecdote, not a result ([Lab 6](../labs/lab-06-long-context-position-effects.md)'s three-runs rule applies).
4. **Decomposing everything.** Ladders and chains add calls, latency, and new failure points; a task that is genuinely one step should get one call.
5. **Verifying the conclusion, not the premise.** Step-back rules and lisp-style subproblem answers are *inputs* to later steps — check them where they are produced, or the error compounds silently.

## Practice

**Exercise 1 (any model).** Take the flight-cost problem and run it three ways: bare question, CoT (schema with separate reasoning/answer fields), and self-consistency k=5 with the distribution reported. For each: final answer, your external check, cost in tokens. Write the one-sentence verdict of which shape earned its cost.

**Exercise 2 (paper).** For each task, name the pattern and its verification move before checking the table: (a) "Is this date 90 days after Dec 31?" (b) "Which of these five vendor contracts has the strictest liability cap?" (c) "Design a meeting schedule for 4 teams across 2 rooms." (d) "What does this regex match?" — then note which two tasks have a shared property that changes the answer (mechanical core: (a) and (d) want PAL; (b) and (c) want rule/candidate patterns).

**Exercise 3 (hard mode).** Write a task where self-consistency's majority is confidently wrong — any task with a systematic error works (a units trap, an off-by-one, a famous-but-wrong "fact"). Run k=5, watch the unanimous wrong answer, and write down what this teaches: consensus measures *agreement*, never *correctness* — and only external verification closes the gap.

## Further Reading

- Wei et al. (2022), [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903); Kojima et al. (2022), [Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916) — the CoT base results
- Wang et al. (2022), [Self-Consistency](https://arxiv.org/abs/2203.11171); Zhou et al. (2022), [Least-to-Most](https://arxiv.org/abs/2205.10625); Gao et al. (2023), [PAL: Program-Aided Language Models](https://arxiv.org/abs/2211.10435) — the pattern papers
- Zheng et al. (2023), [Step-Back Prompting](https://arxiv.org/abs/2310.06117) — the abstraction pattern
- On faithfulness: Chen et al. (2023), [Do Models Explain Themselves?](https://arxiv.org/abs/2306.04905) — why traces can rationalize rather than reflect computation; the reason this guide's verification column exists
- See [references.md](../references/references.md) for the full dated list
