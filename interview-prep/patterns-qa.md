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
