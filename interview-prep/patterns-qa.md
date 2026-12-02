# Interview Q&A — Patterns and Techniques

Pattern questions are the middle round of a prompt-engineering interview: "When would you use chain-of-thought?", "How do you pick few-shot examples?", "What reasoning strategy fits this problem?" The interviewer is testing selection, not recall — whether you can choose a technique because it fits a job, and drop it when it does not.

The format matches [definitions Q&A](definitions-qa.md) and [fundamentals Q&A](fundamentals-qa.md): strong answer, what weak answers miss, where to review.

## How to read this file

- Every "when would you use X" question has a hidden second half: "and when would you not?" Strong answers always volunteer the limit.
- The technique set here mirrors the [advanced guides](../Advanced%20Prompt%20Engineering%20Techniques/) and the Beginners guide's technique sections — if a pattern is unfamiliar, the linked guide is the fix.

## Part 1 — Example-based patterns

### Q1. How do you choose which few-shot examples to include?

**Strong answer:** From the task's difficulty map, not a random sample: (1) one canonical common case, (2) at least one edge case (missing field, boundary value), (3) an example of the desired decline/refusal behavior if the task allows it. Each example must match the requested output format *exactly* — format disagreements between instruction and example get resolved in the example's favor. Diversity beats count: five similar examples teach the common case; three different ones teach the space.

**What weak answers miss:** The edge-case inclusion and the instruction-example conflict rule — both are where production few-shot fails.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q2. When do few-shot examples hurt rather than help?

**Strong answer:** When the task is already well-known (examples spend context teaching what the model knows — zero-shot baseline first), when the examples are homogeneous (overfitting the common case), when the examples' format drifts from the real inputs (the model imitates the drift), and in reasoning-heavy tasks where examples can anchor the model to surface patterns instead of the actual problem. Measure: run zero-shot vs. few-shot on the same test set; examples earn their context.

**What weak answers miss:** Any case where examples lose. "More examples is better" is the answer being filtered out.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q3. One-shot vs. few-shot — is there a real difference?

**Strong answer:** Yes, in economics and in teaching. One-shot is a middle ground: enough to fix the format when the task is known but the output shape is novel, at a third of the context cost. Few-shot pays off when edge-case behavior matters — a single example cannot show variety by definition. The decision is: does this task need the format demonstrated once, or the *range* of behavior demonstrated?

**What weak answers miss:** Framing one-shot as "few-shot with one example" and stopping — the question is probing when variety itself is the lesson.

**Review:** [Glossary — One-shot prompting](../glossary/glossary.md) · [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q4. How do you format examples so the model actually imitates them?

**Strong answer:** Consistent structure and separation: labeled input and output per example, delimited from instructions (a clear "examples" block), identical field structure across examples, and the same formatting you actually want back — whitespace, casing, punctuation. Present the examples in the exact shape of the incoming real input, because the model maps the pattern; a training input that never appears at runtime teaches nothing about runtime.

**What weak answers miss:** The "examples shaped like real inputs" point — examples formatted differently from production input are the classic silent failure.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q5. What is an "example of declining," and why would you spend one of your few shots on it?

**Strong answer:** An example where the correct output is a refusal or "insufficient information" instead of an answer. You spend the shot when the failure mode of your system is forced answers — extraction from documents that may not contain the field, classification where "none of the above" is valid. Without the decline example, the few-shot set teaches the model that *every* input gets an answer, which is exactly the hallucination shape you are trying to prevent.

**What weak answers miss:** The connection to hallucination prevention — this is where example selection meets safety.

**Review:** [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md) · [Glossary — Escape hatch](../glossary/glossary.md)

### Q6. Zero-shot is your baseline. What do you add to a zero-shot prompt before reaching for examples?

**Strong answer:** Structure first: a precise task statement, a format spec, constraints, and an escape hatch. Those cost a few tokens each and fix the majority of zero-shot failures (wrong shape, wrong scope, forced answers). Examples come when the *behavior* still varies run to run — examples are the tool for teaching judgment, structure is the tool for directing it. Adding examples to an unstructured prompt buries the problem it still has.

**What weak answers miss:** The order — most candidates jump to examples because they are the famous technique.

**Review:** [Beginners guide §4](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Universal templates](../templates/universal-prompt-templates.md)

## Part 2 — Reasoning strategies

### Q7. What is chain-of-thought prompting, and what did the research establish?

**Strong answer:** Instructing the model to produce intermediate reasoning steps before the final answer. Wei et al. (2022) established that few-shot CoT improves multi-step performance in large models; Kojima et al. (2022) established the zero-shot variant ("let's think step by step"). The interview-grade caveat: CoT helps on tasks where intermediate steps actually change the outcome — multi-step math, logic, planning — and can add confabulated rationale on tasks that do not need reasoning.

**What weak answers miss:** Not knowing the difference between the two papers' contributions, or treating "think step by step" as a magic phrase rather than a pattern with a scope.

**Review:** [Glossary — Chain-of-thought prompting](../glossary/glossary.md) · [references — research](../references/references.md)

### Q8. What is self-consistency, and when is it worth the cost?

**Strong answer:** Sampling multiple reasoning paths and taking the majority answer (Wang et al., 2022). It is worth the cost when answers are verifiable or clusterable (math, extraction, classification with a fixed label set) and the failure mode is one bad path dominating. It is wasted on open-ended generation, where there is no majority to take, and it multiplies cost by the number of samples — so it is a targeted tool for high-stakes single-answer tasks, not a default.

**What weak answers miss:** The cost side, or what "majority" means when outputs are free text.

**Review:** [Glossary — Self-consistency](../glossary/glossary.md)

### Q9. What is least-to-most prompting?

**Strong answer:** Decomposing a problem into ordered subproblems, solving the easiest first, and feeding each answer into the next (Zhou et al., 2022). Suited to tasks with a natural escalation of difficulty — the later subproblems are trivial once the earlier ones are answered. Compared to plain CoT: least-to-most structures the decomposition explicitly rather than trusting the model to find it mid-generation, which helps on long solution chains.

**What weak answers miss:** Not knowing it exists, or confusing it with generic "break it into steps" advice without the ordered-dependency core.

**Review:** [Glossary — Least-to-most prompting](../glossary/glossary.md)

### Q10. What is Tree-of-Thoughts, and when would you reach for it over CoT?

**Strong answer:** Exploring multiple candidate branches with evaluation and backtracking, generalizing CoT's single path (Yao et al., 2023). Reach for it when the task is a search — puzzles, planning with constraints, any problem where a promising-looking first step leads to a dead end. Over plain CoT: when committing early to one reasoning path is the observed failure mode. Cost warning: it multiplies generations per answer — it is a strategy for hard, verifiable problems, not a default.

**What weak answers miss:** The word "backtracking" — the entire difference from CoT is that failed branches get abandoned.

**Review:** [Glossary — Tree-of-Thoughts](../glossary/glossary.md) · [references — research](../references/references.md)

### Q11. What is ReAct?

**Strong answer:** Interleaving reasoning traces with tool actions — think, act, observe, repeat (Yao et al., 2022). It is the pattern behind agents that use tools deliberately: the reasoning trace plans the next action and the observation updates the plan. Compared to acting without traces, the reasoning step is what makes tool use coherent across a loop rather than a sequence of reflexes.

**What weak answers miss:** The loop structure — "reason and act" without "observe and repeat" misses that it is an iterative pattern, not a prompt prefix.

**Review:** [Glossary — Reasoning strategy](../glossary/glossary.md) · [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md)

### Q12. When does asking for reasoning make output WORSE?

**Strong answer:** Three cases: (1) simple tasks — the rationale is pure cost, and can add confabulated justification for an answer the model already had; (2) tasks where the answer is retrieval — the "reasoning" invents a path to the answer and can talk itself out of the right one; (3) latency- and cost-sensitive calls, where the tokens are the budget. The interviewer's follow-up is usually "so why do people default to CoT everywhere?" — because it is famous, which is not a reason.

**What weak answers miss:** Any case where reasoning hurts — CoT maximalism is the filtered answer.

**Review:** [Glossary — Chain-of-thought prompting](../glossary/glossary.md) · [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q13. A task needs both precision and explanation. How do you structure the output?

**Strong answer:** Separate the two artifacts in the output format: the structured answer first (schema-constrained, parseable), then the explanation section — not reasoning *before* the answer, which risks the answer rationalizing the reasoning. If the explanation is for debugging rather than the consumer, move it out of the default output entirely and request it conditionally. The design principle: structure is for machines, prose is for humans, and mixing them in one undifferentiated output serves neither.

**What weak answers miss:** The structure-first order and its rationale.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q14. How do you pick between a reasoning strategy, more examples, and a chain?

**Strong answer:** By the failure mode you observed: unreliability *within* one step → reasoning strategy (CoT, self-consistency); the model not knowing the *shape* of the answer → examples; the task being genuinely multiple jobs → a chain. If nothing observed — measure first. These are answers to different problems, and candidates who apply them interchangeably have not debugged a real prompt.

**What weak answers miss:** The diagnosis-first framing — this question is really about troubleshooting instincts.

**Review:** [CURRICULUM Stage 3](../CURRICULUM.md#stage-3--core-production-techniques) · [Beginners guide §6.3](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)
