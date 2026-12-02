# Interview Q&A — Definitions

Definitional questions are the warm-up lap of a prompt-engineering interview: "What is few-shot prompting?", "What is the difference between a system prompt and a user prompt?" They look easy, which is exactly why they eliminate candidates — a fuzzy answer on a definition signals fuzzy understanding of everything built on it.

Each entry gives the strong answer, what weak answers miss, and where to review the source. Say the answer out loud before reading it: reading these is studying, producing them is practice.

## How to read this file

- The strong answers are deliberately compact — interview length, not essay length. If you can deliver each one in under 30 seconds, you are ready for this section.
- Where a term has competing industry definitions, the strong answer states the definition used in this repository (consistent with the [glossary](../glossary/glossary.md)). Saying "there are competing uses; here is the one I use" is itself a strong signal.
- Review links point to the guide that grounds the answer. If a review link surprises you, that guide is your next study session.

## Part 1 — Core concepts

### Q1. What is prompt engineering?

**Strong answer:** Designing the inputs to a language model — instructions, examples, context, and output specifications — so its outputs are reliably useful, correct, and safe for a given purpose. It is a design discipline, not a bag of tricks: the same as asking "what does this model need to see to do this job well."

**What weak answers miss:** Framing it as "writing clever questions" or "talking to ChatGPT well." Weak answers name techniques instead of the discipline and never mention reliability or safety.

**Review:** [CURRICULUM working definition](../CURRICULUM.md#working-definition) · [Beginners guide §1](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q2. What is the difference between a prompt and context?

**Strong answer:** In this repository's usage, the *prompt* is the authored instruction layer — what you write. *Context* is everything the model sees in a request: the prompt, plus supplied documents, conversation history, and attached media. Prompt engineering owns the authored layer; context engineering owns the whole payload.

**What weak answers miss:** Using the two interchangeably, and not knowing that the distinction implies different jobs (instruction design vs. information selection).

**Review:** [Glossary — Context](../glossary/glossary.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

### Q3. What is a system prompt?

**Strong answer:** The instruction layer that sets persistent behavior across a conversation — role, rules, output format — separate from user turns. It is the right place for standing constraints; its strength varies by provider, and it is never a security boundary.

**What weak answers miss:** The "never a security boundary" clause. Candidates who present the system prompt as a safe place to put secrets or assume it cannot be overridden fail the follow-up question every time.

**Review:** [Glossary — System prompt](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

### Q4. What is a token?

**Strong answer:** The sub-word unit models read and write — English averages roughly three to four characters per token. Token counts, not word counts, measure cost, context limits, and truncation risk.

**What weak answers miss:** Any number sense at all. "It's how models measure text" without the order of magnitude, or why it matters for cost and the context window, is a weak answer.

**Review:** [Glossary — Token](../glossary/glossary.md) · [Glossary — Max tokens](../glossary/glossary.md)

### Q5. What is the context window?

**Strong answer:** The maximum number of tokens a model can process in one request — input plus, in many APIs, reserved output. It is provider-specific, growing over time, and worth verifying against current documentation rather than quoting from memory.

**What weak answers miss:** Treating it as fixed trivia ("GPT-something has 8k") instead of a moving, provider-specific quantity you look up.

**Review:** [Glossary — Context window](../glossary/glossary.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

### Q6. What is temperature?

**Strong answer:** A sampling control: lower values make output more focused and repetitive, higher values more diverse. It affects variety far more than correctness — if outputs are wrong, lowering temperature is usually the wrong lever; format constraints and better instructions are the right ones.

**What weak answers miss:** Calling it a "creativity dial" and stopping there, or claiming it fixes accuracy. The temperature-is-not-a-correctness-control point is the interview trap.

**Review:** [Glossary — Temperature](../glossary/glossary.md) · [Beginners guide §6](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q7. What is top-p (nucleus sampling)?

**Strong answer:** A sampling control that restricts generation to the most probable set of tokens whose cumulative probability reaches p. Like temperature, it is a variety dial, not a correctness control — the two are often confused, and top-p is often left at default.

**What weak answers miss:** Not knowing it exists, or presenting it as "the other creativity knob" with no mechanism. Being able to contrast it with temperature in one sentence is the pass bar.

**Review:** [Glossary — Top-p](../glossary/glossary.md)

### Q8. What is zero-shot prompting?

**Strong answer:** Instructing the task with no examples. It is the baseline for well-known tasks — the model already knows the task shape — and the first thing you try before spending context on examples.

**What weak answers miss:** Not knowing when it fails: novel or unusual output formats, edge-case behavior you care about, or domain-specific conventions. "Zero-shot is weaker than few-shot" without the when is a weak answer.

**Review:** [Glossary — Zero-shot prompting](../glossary/glossary.md) · [Beginners guide §3](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q9. What is few-shot prompting?

**Strong answer:** Including worked input→output examples in the prompt to define the task, format, and edge-case behavior. The strong claim is that example *selection and diversity* matter more than example *count*.

**What weak answers miss:** "You show the model a few examples" with nothing about selection. Interviewers probe: how do you choose examples, and what happens with a homogeneous set? (It overfits the prompt to the common case and fails the edges.)

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q10. What is in-context learning?

**Strong answer:** A model acquiring task behavior from what is in the prompt — examples, demonstrations — without any weight change. It is the mechanism behind few-shot prompting, and the reason a prompt can "teach" a task at inference time that the model was never trained on.

**What weak answers miss:** Confusing it with fine-tuning (no weights change), or not being able to name it as the mechanism few-shot relies on.

**Review:** [Glossary — In-context learning](../glossary/glossary.md) · [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)
