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
