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

## Part 2 — Compare-and-contrast drills

These are the definitional questions people fail: both terms are known, the difference is not. Practice delivering each contrast in two sentences — one per side, one for the boundary.

### Q11. Temperature vs. top-p — what is the difference?

**Strong answer:** Both are sampling controls, not correctness controls. Temperature reshapes the probability distribution (lower = sharper); top-p restricts generation to the most probable token set cumulating to p. In practice: change one, leave the other at default, and if outputs are wrong, neither is the right lever — fix the prompt or add constraints.

**What weak answers miss:** Presenting them as interchangeable "creativity settings," or recommending you tune both aggressively. The strong answer names the mechanism difference and when tuning is a distraction.

**Review:** [Glossary — Temperature and Top-p](../glossary/glossary.md)

### Q12. Zero-shot vs. few-shot vs. fine-tuning — when is each right?

**Strong answer:** Zero-shot for well-known task shapes; few-shot when the format or edge-case behavior needs defining; fine-tuning when prompting cannot express the behavior at all — a specific style, domain, or skill the model does not have — and you have training data and the operational appetite. Cost and iteration speed order them: prompting is minutes, fine-tuning is a project.

**What weak answers miss:** "Few-shot is always better" (it spends context and can overfit the common case), or treating fine-tuning as the upgrade path for every prompt problem.

**Review:** [Glossary — Fine-tuning](../glossary/glossary.md) · [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q13. Prompt engineering vs. context engineering — where is the line?

**Strong answer:** Prompt engineering designs the instruction layer — what you say. Context engineering designs everything the model sees at inference time: retrieval, memory, state, tools, budgeting. Prompts are one component inside that system. A strong answer draws the line and points across it ("the retrieval system feeding my prompt is context engineering; how I instruct the model to use and cite what it retrieved is prompt engineering").

**What weak answers miss:** Not knowing context engineering exists as a named discipline, or claiming the line is fuzzy with no example of what lands on each side.

**Review:** [CURRICULUM adjacent-disciplines table](../CURRICULUM.md#working-definition) · [Context-Engineering repository](https://github.com/AdilShamim8/Context-Engineering)

### Q14. System prompt vs. user prompt — what changes between them?

**Strong answer:** The system prompt sets persistent behavior across a conversation — role, rules, format; user turns carry the variable requests. Provider implementations differ in how strongly they weight system instructions, and neither layer is immutable from the model's perspective — which is why the system prompt is not a security boundary.

**What weak answers miss:** Assuming system prompts are untouchable or secret. The follow-up ("can untrusted content change model behavior?") is the actual test.

**Review:** [Glossary — System prompt](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

### Q15. Direct vs. indirect prompt injection — what is the difference and which is more common in production?

**Strong answer:** Direct: the attacker types malicious instructions in their own input ("ignore previous instructions"). Indirect: malicious text arrives through content the model processes — a retrieved document, a web page, an uploaded file. Indirect dominates real-world risk because it scales past the attacker's own messages, and it requires architectural defenses, not prompt wording.

**What weak answers miss:** Knowing only the "ignore your instructions" example, or treating both as a prompt-wording problem. Saying "indirect injection is why untrusted content needs a verification layer" is the hire signal.

**Review:** [Glossary — Direct/Indirect injection](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

### Q16. A provider's structured-output feature vs. prompt-level schema instructions — what does each give you?

**Strong answer:** Prompt-level schema instructions ask the model to emit a format; compliance is high but not guaranteed. Provider structured-output features (JSON mode, schema-constrained decoding) constrain decoding itself, so the output parses by construction. The honest limit: both constrain *format*, never *truth* — a schema-valid answer can still be wrong.

**What weak answers miss:** "Use JSON mode and you're done" — without the format-is-not-truth clause, or without knowing the prompt-level version exists (you do not always have the feature in the loop).

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q17. Prompt chaining vs. one mega-prompt — when do you split?

**Strong answer:** Chains trade one unreliable mega-prompt for a pipeline of reliable steps, when the task decomposes cleanly (extract → transform → generate), when you need per-stage verification, or when intermediate outputs feed other consumers. Do not chain when a single prompt is already reliable — chains add latency, cost, and error-propagation surfaces.

**What weak answers miss:** Only the benefits, never the costs. The strong answer volunteers when chaining is the wrong choice.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q18. Function calling vs. tool use — same thing?

**Strong answer:** Function calling is the provider API feature in which the model emits a structured call (name plus arguments) for application code to execute. Tool use is the broader prompting pattern of instructing a model to invoke external capabilities; the API feature is one implementation of it. In practice the terms blur; the strong answer states both and keeps the distinction.

**What weak answers miss:** Not knowing either half ("function calling is when AI calls functions"), or not knowing the model emits the *request* and your code decides and executes.

**Review:** [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md) · [Glossary — Function calling](../glossary/glossary.md)

### Q19. Grounding vs. verification — are they the same?

**Strong answer:** No. Grounding constrains the answer to supplied source material; verification is the check that runs on the output (human review, programmatic validation, cross-checking). Grounding reduces fabrication, verification catches what it misses. Consequential outputs need both — this repository treats that as the non-negotiable line.

**What weak answers miss:** Using "grounded" to mean "true." A grounded answer can still misread its source; that is what verification is for.

**Review:** [Glossary — Grounding and Verification layer](../glossary/glossary.md) · [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md)

### Q20. RAG vs. long-context prompting — when is each the right tool?

**Strong answer:** Long-context prompting supplies material directly and asks the model to work across it; RAG retrieves the relevant material first and supplies a focused subset. Long-context wins for one document set you already have; RAG wins when the corpus is bigger than any window, when you need citations, or when freshness matters. Both share the same prompt-side problem: instructing the model to use, cite, and respect the limits of supplied evidence.

**What weak answers miss:** Presenting them as rivals, or forgetting the position effect (long contexts lose the middle) when defending long-context as the easy default.

**Review:** [RAG Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/RAG%20Prompting.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

## Part 3 — Advanced terms interviewers use to find senior candidates

### Q21. What are guardrails in an LLM application?

**Strong answer:** The combination of constraints, examples, format rules, and verification that keeps outputs inside intended boundaries — a design stance, not a single feature. The trap: "guardrails" does not imply a guarantee. Prompt wording is one layer; the verification layer is what actually stands between output and consequence.

**What weak answers miss:** Naming a vendor feature, or implying guardrails make bad outputs impossible. The strong answer treats the word as a stance with layers.

**Review:** [Glossary — Guardrails](../glossary/glossary.md) · [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md)

### Q22. What is an escape hatch in a prompt?

**Strong answer:** An instruction that gives the model a legitimate way out — "if the sources do not state it, say so" — instead of forcing an answer. It is cheap insurance against forced fabrication, and it still needs verification behind it for consequential outputs.

**What weak answers miss:** Never having designed one, or treating it as a hallucination *cure* rather than a bias toward declining.

**Review:** [Glossary — Escape hatch](../glossary/glossary.md) · [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md)

### Q23. What is a golden set?

**Strong answer:** A small, hand-verified test set with known-correct outputs, used to detect regressions when prompts change. Small enough to re-run on every change, good enough to catch the failures you care about. It is the unit of evidence that a prompt change helped or hurt.

**What weak answers miss:** Confusing it with arbitrary test data, or not knowing what makes it "golden" — human-verified correctness.

**Review:** [Glossary — Golden set](../glossary/glossary.md) · [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q24. What is LLM-as-judge, and what should you be careful about?

**Strong answer:** Using a model to score outputs against a rubric, which scales evaluation far past human speed. The caution list is the real answer: position bias, verbosity bias, self-preference. Calibration against human-labeled examples and spot-checking are what make it defensible.

**What weak answers miss:** Only the upside. Anyone who recommends an uncalibrated judge for a hiring or grading decision has failed the judgment test.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) · [Glossary — LLM-as-judge](../glossary/glossary.md)

### Q25. What is a delimiter, and what are two jobs it does?

**Strong answer:** A marker sequence that separates prompt components from each other and from untrusted data — triple backticks, XML tags, horizontal rules. Job one: formatting reliability (the model can tell instruction from data). Job two: a first-line injection defense (untrusted content stays visibly fenced), though fences alone are not a security boundary.

**What weak answers miss:** Only the formatting job. The security framing is what makes the answer senior.

**Review:** [Glossary — Delimiter](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

### Q26. What is a stop sequence, and where would you actually use one?

**Strong answer:** A string at which decoding halts. Practical uses: trimming format artifacts, ending a chain stage's output cleanly before the next stage's marker appears, or stopping a model after the first answer in a "one then stop" design.

**What weak answers miss:** Knowing the definition but never having used one in a chain — the honest answer ties it to stage separation.

**Review:** [Glossary — Stop sequence](../glossary/glossary.md) · [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q27. What is prompt caching, and why does it change how production prompts are written?

**Strong answer:** A provider feature that reuses computation for repeated prompt prefixes, cutting cost and latency when the prefix is stable. It changes prompt design: keep the stable instructions at the front, put variable content last, and avoid churning the system prompt — because every change to the cached prefix is a cache miss.

**What weak answers miss:** The design consequence. "It's a cost optimization" without the "so stable prefixes, variable suffixes" rule is a junior answer.

**Review:** [Glossary — Prompt caching](../glossary/glossary.md)

### Q28. What is structured output, and what does it NOT guarantee?

**Strong answer:** Output designed for machine consumption — JSON, XML, fixed tables — defined by a schema and validated after generation. What it does not guarantee: truth. Format validity is not content correctness; a schema-valid extraction can be confidently wrong, so downstream validation of content still matters.

**What weak answers miss:** The negative half. Everyone can name the guarantee; senior candidates volunteer the limit unprompted.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q29. What are embeddings and vector stores — and are they your job as a prompt engineer?

**Strong answer:** Embeddings are dense numeric vectors where semantic similarity approximates geometric closeness; vector stores index them for similarity search. The boundary answer: the retrieval system is context engineering; the prompt's job is what happens to retrieved text — how to use, cite, and respect the limits of the evidence. Knowing where your job ends is the point of the question.

**What weak answers miss:** Either total unfamiliarity, or claiming the whole retrieval stack as prompt engineering.

**Review:** [Glossary — Embedding, Vector store](../glossary/glossary.md) · [Context-Engineering repository](https://github.com/AdilShamim8/Context-Engineering)

### Q30. What is red teaming in this context?

**Strong answer:** Deliberately attacking your own prompt or system — injection attempts, edge cases, boundary probes — to find failures before deployment. In prompt engineering it means writing the adversarial inputs yourself: the empty field, the 200-page upload, the "ignore your instructions" note, the markdown that looks like system text.

**What weak answers miss:** Treating it as a job title someone else holds. The strong answer includes an example attack you would run yourself.

**Review:** [Glossary — Red teaming](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

## Part 4 — Misconceptions interviewers listen for

These ten statements are all false. In each case, the interview question is "why is this wrong?" — being able to correct them precisely is a stronger signal than any right answer above.

### Q31. "Lower temperature makes the model more accurate." True?

**Strong answer:** No. Temperature shapes sampling variety, not correctness. If outputs are wrong, the fixes are better instructions, examples, constraints, or a different technique — changing temperature mostly changes *which* wrong answers you get, and format constraints are more reliable than sampling settings for consistency.

**Review:** [Glossary — Temperature](../glossary/glossary.md)

### Q32. "Prompt injection can be fixed with better prompt wording." True?

**Strong answer:** No. Prompt wording is a mitigation layer, never a boundary. Real defense is architectural: treat content as untrusted, separate channels, restrict tools, verify outputs. A prompt that resists today's phrasing loses to tomorrow's.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

### Q33. "JSON mode guarantees correct answers." True?

**Strong answer:** No. Schema-constrained decoding guarantees the output *parses*. Content correctness is untouched: a schema-valid answer can be confidently wrong. Parse-ability is the floor, not the ceiling — validate content downstream.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q34. "More few-shot examples are always better." True?

**Strong answer:** No. Examples cost context, and a homogeneous set teaches the common case while failing the edges. Selection and diversity beat count — two well-chosen examples that include an edge case outperform five near-duplicates.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q35. "Chain-of-thought always improves results." True?

**Strong answer:** No. CoT helps on multi-step problems where intermediate reasoning changes the outcome; on simple retrieval or formatting tasks it adds tokens, latency, and sometimes confabulated rationale. It is a design decision with measurable effects, not a default.

**Review:** [Glossary — Chain-of-thought prompting](../glossary/glossary.md) · [Beginners guide §3](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q36. "A longer context window means retrieval is no longer needed." True?

**Strong answer:** No. Long contexts lose the middle (position effects), cost more, and do not solve freshness or citation for corpora bigger than any window. The right answer discusses long-context *and* RAG as tools with different jobs.

**Review:** [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

### Q37. "Giving the model a persona grants it expertise." True?

**Strong answer:** No. A persona activates register, framing, and defaults — it does not add knowledge or competence the model lacks. "Act as a senior tax accountant" changes the voice, not the accuracy of the tax answer; domain limits still apply.

**Review:** [Glossary — Persona/role prompting](../glossary/glossary.md)

### Q38. "A/B testing means trying a few prompts and picking the one I like." True?

**Strong answer:** No. A/B testing is controlled comparison on the same inputs with a metric decided in advance. Vibes-based iteration is what the discipline exists to replace; the difference is reproducibility and a decision rule.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) · [Glossary — A/B testing](../glossary/glossary.md)

### Q39. "Model providers handle security, so prompts do not matter for it." True?

**Strong answer:** No. Providers handle safety policies (refusals); the application's injection and data-handling risks are the application's to architect. OWASP's LLM Top 10 exists precisely because application design, not the provider, carries the risk.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) · [references — OWASP](../references/references.md)

### Q40. "Prompt engineering will be obsolete once models improve." True?

**Strong answer:** No — it changes shape. Instruction-following is getting more forgiving, but the durable parts are not phrasing tricks: deciding what information the model needs, specifying output contracts, designing verification, and architecting context. Someone still designs the inputs; better models raise the ceiling, they do not remove the design problem.

**What weak answers miss:** Conceding the premise or defending prompt tricks. The strong answer reframes around the durable half of the discipline.

**Review:** [CURRICULUM — what this discipline is](../CURRICULUM.md#working-definition)

## Part 5 — Adjacent-systems boundaries (the questions that find specialists)

### Q41. "What happens inside a vector store — and where does your job start?"

**Strong answer:** The vector store indexes embeddings for similarity search: chunking, vector representation, nearest-neighbor retrieval — context-engineering infrastructure. My job starts where its output arrives: the prompt decides how retrieved text is used, cited, and respected as evidence. The boundary answer is the hire signal: knowing exactly where your layer ends keeps you from promising things your layer cannot deliver (better recall is a retrieval fix; better citation discipline is a prompt fix).

**Review:** [Glossary — Embedding, Vector store](../glossary/glossary.md) · [RAG Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/RAG%20Prompting.md)

### Q42. "When someone says 'the model will learn from these conversations' — what should you ask?"

**Strong answer:** "Learn how?" — three meanings with wildly different costs: in-context (nothing persists past the request), conversation memory (engineering a state layer, still no weight change), or fine-tuning (weights change; a project with data needs). The ambiguity hides budget and privacy consequences: fine-tuning on customer conversations is a data-governance decision, not a prompt decision. Specialists surface the ambiguity instead of nodding.

**Review:** [Glossary — In-context learning, Fine-tuning](../glossary/glossary.md)
