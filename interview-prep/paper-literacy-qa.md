# Interview Q&A — Research Paper Literacy

Interviewers at research-flavored teams ask: "What did the chain-of-thought paper actually show?", "Which paper established self-consistency?" You do not need to have read every paper cover to cover — you need one-sentence ownership of what each *established*, enough to use it correctly in design conversation.

Every paper below is cited from [references](../references/references.md), with its arXiv link. The "established" line is the interview-ready claim; the "strong follow-up" is what gets asked next.

## How to read this file

- Learn one sentence per paper, not abstracts. The interview question is "what did it contribute?", not "recite it."
- Papers here are the load-bearing set: reasoning, tool use, position effects, injection, hallucination, surveys. If asked about a paper you do not know, say so and connect it to the nearest one you do — bluffing a paper's findings is an integrity signal, and it is negative.

## Part 1 — The reasoning lineage

### Wei et al. (2022), *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*

**Established:** That providing intermediate reasoning steps as few-shot examples ("chain-of-thought") improves performance on multi-step tasks — arithmetic, commonsense, symbolic reasoning — and that the effect appears in large models.

**Interview use:** The citation behind "CoT prompting works" — and the correct scope: the original result is few-shot CoT on tasks where reasoning changes the outcome. [arXiv:2201.11903](https://arxiv.org/abs/2201.11903)

**Strong follow-up:** "Why large models only?" — the original paper found the effect scaled with model size; small models produced fluent-but-wrong chains. Connect to the honest limit: reasoning steps can *look* right and be wrong (confabulated rationale), which is why CoT outputs get verified, not trusted.

### Kojima et al. (2022), *Large Language Models are Zero-Shot Reasoners*

**Established:** That appending "Let's think step by step" — with no worked examples — unlocks a measurable zero-shot reasoning improvement: the zero-shot CoT result.

**Interview use:** The distinction between few-shot CoT (Wei) and zero-shot CoT (Kojima) is a two-sentence answer interviewers use to check precision. [arXiv:2205.11916](https://arxiv.org/abs/2205.11916)

**Strong follow-up:** "Is the magic phrase still the right move?" — the durable lesson is not the phrase but the principle: instructing the model to reason before answering. Modern instruction-tuned models often reason on request without the incantation; the paper's mechanism, not its literal string, is what transfers.

### Wang et al. (2022), *Self-Consistency Improves Chain of Thought Reasoning in Language Models*

**Established:** That sampling multiple reasoning paths and majority-voting the final answer improves CoT reliability on tasks with verifiable answers.

**Interview use:** The paper behind the self-consistency technique — and the cost qualifier: k sampled paths means k× generation cost, worth it for high-stakes single answers. [arXiv:2203.11171](https://arxiv.org/abs/2203.11171)

**Strong follow-up:** "What does majority mean for free-text?" — self-consistency needs clusterable or exact-match answers; on open-ended generation it has no majority to take (a limit interviewers probe).

## Part 2 — Decomposition, tool use, and search

### Zhou et al. (2022), *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models*

**Established:** That decomposing a problem into ordered subproblems — easiest first, each answer feeding the next — lets models solve problems they fail monolithically.

**Interview use:** The paper behind least-to-most prompting; the structured-decomposition answer when CoT's free-form chains drift. Connect to chaining: least-to-most is the intra-prompt version of the chain-design instinct. [arXiv:2205.10625](https://arxiv.org/abs/2205.10625)

**Strong follow-up:** "How is this different from just asking for steps?" — the ordering and dependency: each subproblem is solved and *its answer used* by the next, rather than one undifferentiated stream of reasoning.

### Yao et al. (2022), *ReAct: Synergizing Reasoning and Acting in Language Models*

**Established:** That interleaving reasoning traces with tool actions (think → act → observe → repeat) outperforms reasoning-only or acting-only on knowledge and reasoning tasks — the pattern behind agents that use tools deliberately.

**Interview use:** The citation behind "ReAct agent"; also the correct spelling trivia (ReAct, not ReACT — reasoning + acting). [arXiv:2210.03629](https://arxiv.org/abs/2210.03629)

**Strong follow-up:** "Why does the reasoning trace matter if the tools answer the question?" — the trace plans which action to take next and integrates observations; acting without reasoning is a reflex loop that repeats or thrashes.

### Yao et al. (2023), *Tree of Thoughts: Deliberate Problem Solving with Large Language Models*

**Established:** That exploring multiple reasoning branches with per-branch evaluation and backtracking (a search over thought trees) improves planning-type tasks over single-path CoT.

**Interview use:** The ToT citation — and the strong scope statement: it is for search-shaped problems (puzzles, planning with constraints); it multiplies generations per answer, so it is a targeted tool, not a default. [arXiv:2305.10601](https://arxiv.org/abs/2305.10601)

**Strong follow-up:** "When does ToT lose to plain CoT?" — on tasks without meaningful intermediate evaluation signal, branch scoring is noise; the search costs k× more and converges no better.

### Madaan et al. (2023), *Self-Refine: Iterative Refinement with Self-Feedback*

**Established:** That generating, self-critiquing against a rubric, and regenerating improves outputs across tasks — the self-refinement pattern.

**Interview use:** The citation behind the "critique your answer" pattern — with the rubric qualifier: the paper's critique step is criteria-driven; "double-check your work" with no criteria is the theater version. [arXiv:2303.17651](https://arxiv.org/abs/2303.17651)

**Strong follow-up:** "When does self-refinement hurt?" — when the model cannot evaluate its own output (no signal), self-critique rationalizes rather than corrects; the fix is external criteria or an independent judge.
