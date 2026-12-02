# Interview Q&A — Fundamentals

Fundamentals questions check whether you can *work* with prompts, not just define them: what a well-structured prompt contains, how you iterate on one that underperforms, which mistakes you habitually avoid, and how you reason about tokens and cost. These are the questions asked in the middle of the interview, after the warm-up definitional round.

The format matches [definitions Q&A](definitions-qa.md): strong answer, what weak answers miss, where to review. Say your answer out loud before reading the model one.

## How to read this file

- Answers reference the five-component prompt structure taught throughout this repository — role, context, task, format, constraints — and the debugging procedure from the Beginners guide. If those phrases are not automatic for you yet, start there.
- Interviewers often take one of these questions and push a follow-up ("you said add constraints — which constraint would you add *here*?"). The strong answers are written so their logic survives the follow-up.

## Part 1 — Prompt anatomy and components

### Q1. Walk me through the anatomy of a well-structured prompt.

**Strong answer:** Five components: **role** (who the model is acting as — sets register and framing), **context** (what it needs to know — background, audience, source material), **task** (the imperative — what to do), **format** (how the response is shaped — sections, tables, JSON schema), **constraints** (the boundaries — what to exclude, what to always do, what to refuse). All five are load-bearing; the failures interviewers probe are usually a missing constraint or a task buried in context.

**What weak answers miss:** Listing "be clear and specific" instead of components. Anatomy questions are checking for a vocabulary of structure.

**Review:** [Beginners guide §2](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Universal templates](../templates/universal-prompt-templates.md)

### Q2. Which prompt component is most often missing in weak prompts, and what failure does that cause?

**Strong answer:** Constraints. Without them, behavior at the edges (missing data, out-of-scope input, ambiguity) is left to the model's defaults — and unconstrained prompts fail unpredictably exactly where you did not specify. A strong answer gives an example: "no length cap" → runaway answers; "no escape hatch" → fabricated values for missing fields.

**What weak answers miss:** Naming a different component without connecting it to a concrete failure mode.

**Review:** [Glossary — Constraint](../glossary/glossary.md) · [Beginners guide §4](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q3. What does the format specification actually buy you, and what does it not?

**Strong answer:** Format constraints are among the most reliably obeyed instructions — they are the cheapest path to consistent, consumable output, and the foundation for machine-parseable responses. They do not buy truth or correctness: a perfectly formatted answer can be wrong. Format shapes structure, not substance.

**What weak answers miss:** Either dismissing formatting as cosmetic, or overselling it as a quality control.

**Review:** [Glossary — Format specification](../glossary/glossary.md) · [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q4. How do role and persona prompting actually work, and where do they stop working?

**Strong answer:** They activate relevant knowledge, register, and defaults — the model answers more like the persona would. They stop at expertise: a persona does not add competence the model lacks, and for tasks the model cannot do, a persona is costume. Best used for tone and domain framing, not as a qualification.

**What weak answers miss:** The stopping condition. "Act as a senior X" is where interviewers probe with "so the answer is senior-level accurate?"

**Review:** [Glossary — Persona/role prompting](../glossary/glossary.md)

### Q5. Where do instructions belong vs. context — and why does the distinction matter?

**Strong answer:** Instructions are imperative (what to do); context is informational (what to know). The distinction matters for editing and debugging — you change instructions to change behavior, you change context to change knowledge — and for security: untrusted material belongs in clearly delimited context sections, never in the instruction layer. Instructions buried in context are instructions the model half-follows.

**What weak answers miss:** The security consequence, or any reason the split matters at all.

**Review:** [Glossary — Instruction](../glossary/glossary.md) · [Glossary — Context](../glossary/glossary.md)

### Q6. What makes a task description "good enough" for a zero-shot prompt?

**Strong answer:** A good zero-shot task statement names the deliverable, the audience, the scope, and the definition of done — enough that a competent stranger could produce the answer without asking questions. The test: would a human contractor know when they had finished? If not, the model will not either.

**What weak answers miss:** The external test. "Be specific" is advice; "could a stranger finish from this?" is a method.

**Review:** [Beginners guide §4](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q7. A prompt works in the chat UI but fails via the API. What are the first three things you check?

**Strong answer:** (1) Model and parameter differences — chat UIs may use different defaults, system prompts, or sampling settings. (2) Context differences — the chat UI carries conversation history and possibly its own hidden framing; the API call sends exactly what you send. (3) Format handling — chat UIs may parse or render output (markdown, code blocks) in ways the raw API response does not, so what "worked" was partly the UI's presentation.

**What weak answers miss:** Assuming the model is the same everywhere, or blaming the model before checking what the UI added.

**Review:** [Beginners guide §8](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Glossary — Deterministic vs. stochastic output](../glossary/glossary.md)

### Q8. How do you decide between putting something in the system prompt vs. a user turn?

**Strong answer:** Standing behavior goes in the system prompt — role, rules, format expectations that persist across turns. Variable requests go in user turns. Two caveats: provider implementations weight system instructions differently, so behavior should be verified, not assumed; and anything security-relevant should not rely on the system prompt being untouchable, because it is not.

**What weak answers miss:** Treating the split as cosmetic, or assuming the system prompt is enforced.

**Review:** [Glossary — System prompt](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

## Part 2 — Iteration and debugging

### Q9. A prompt is underperforming. Walk me through your debugging procedure, step by step.

**Strong answer:** (1) Reproduce — get a stable failing example; you cannot debug what you cannot reproduce. (2) Read the failures — categorize *how* it fails (wrong content? wrong format? missing data? ignoring constraints?) before changing anything. (3) Change one thing at a time — instruction, examples, or format — and re-run against the same inputs, ideally a small saved set. (4) Compare against the baseline — keep the old prompt until the new one demonstrably beats it. (5) Record what changed and why — so the fix is a decision, not luck.

**What weak answers miss:** The discipline. "I'd try tweaking it until it works" is exactly what this question filters out.

**Review:** [Beginners guide §6.3 — debugging procedure](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Lab 1](../labs/lab-01-prompt-anatomy-and-baselines.md)

### Q10. Why "change one thing at a time" — isn't that slow?

**Strong answer:** Because with two simultaneous changes you cannot attribute the improvement — one change may have helped and the other hurt, netting positive by luck. Attribute-then-accumulate beats shotgun iteration. The speed answer: one-variable iteration on a small saved test set is faster than re-judging a whole prompt after each mega-edit.

**What weak answers miss:** The attribution argument, or a defense of uncontrolled iteration because "it's just prompts."

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q11. What is a baseline prompt and why do you keep one?

**Strong answer:** The simplest prompt that does the job at all — usually a clean zero-shot version. You keep it because "improvement" is a comparative claim: without a baseline, you cannot say the few-shot variant or the chain is better, only that it feels better. Baselines also detect regressions when models or prompts change.

**What weak answers miss:** Never having kept one. "The first prompt is the baseline" is also wrong if the first prompt was already complicated — the baseline is deliberately minimal.

**Review:** [Lab 1 — baselines](../labs/lab-01-prompt-anatomy-and-baselines.md)

### Q12. How do you tell a prompt problem from a model problem from a task problem?

**Strong answer:** Test the same prompt on a different model (works → model capability), test a trivial version of the same task (works → task is expressible, your prompt is the problem), and test a different task with the same prompt style (isolates whether your structure is the issue). If even a perfect prompt cannot make the model do the task, that is a capability limit — the fix is architecture (tools, retrieval, different model) or scope change, not more words.

**What weak answers miss:** The possibility that prompting is not the answer. Interviewers want to hear you stop writing and re-scope.

**Review:** [Beginners guide §6.3](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [CURRICULUM scope boundary](../CURRICULUM.md#what-this-curriculum-deliberately-does-not-cover)

### Q13. The model keeps ignoring one of your instructions. What do you do?

**Strong answer:** Re-order and separate — instructions buried mid-context get less weight; move the ignored instruction to its own line at the beginning or end (position matters). Make it structural — turn a prose instruction into a format template, checklist, or schema field, since format constraints are more reliably obeyed than prose wishes. Check for conflicts — two instructions may be fighting, and the model resolves them unpredictably. If it still ignores it, ask the model to restate the rules before the task — cheap compliance check.

**What weak answers miss:** The conflict check and the format-instead-of-prose move.

**Review:** [Long-Context guide — position effects](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) · [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q14. When you improve a prompt for one case and another case gets worse — what is happening and what do you do?

**Strong answer:** That is a regression — the change fixed one failure class and opened another. The response is a saved test set that includes the old case, re-run on every change, so regressions surface before shipping, not after. Prompt tuning without a regression check is not iteration; it is drift.

**What weak answers miss:** Naming the phenomenon at all, or having no mechanism beyond "try to remember the old behavior."

**Review:** [Glossary — Regression](../glossary/glossary.md) · [Lab 3 — regression testing](../labs/lab-03-evaluation-and-regression-testing.md)

### Q15. How many iterations does a good prompt take, and when do you stop?

**Strong answer:** Honest range: a workable prompt often takes 3–10 measured iterations; a production prompt with an eval set takes as long as the failure classes take to close. You stop when you are out of *observed* failure modes on your test set — not when it "feels done," and not at perfection, which is not achievable and not needed. Diminishing returns signal time to spend the effort on the verification layer instead.

**What weak answers miss:** Any stopping rule at all.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q16. What do you do when outputs are good but inconsistent run to run?

**Strong answer:** Distinguish sources of variation: sampling settings (lower temperature/top-p for stability — one of the few legitimate uses), format constraints (schema or strict template — more reliable than sampling tweaks), and prompt ambiguity (an under-specified task legitimately produces multiple readings; tighten the task). Also accept that some variation is irreducible without constraints; if consumers need identical output, that is a design problem, not a prompting one.

**What weak answers miss:** Jumping straight to temperature 0 as a completeness guarantee — it is not.

**Review:** [Glossary — Deterministic vs. stochastic output](../glossary/glossary.md) · [Glossary — Temperature](../glossary/glossary.md)
