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

## Part 3 — Common mistakes (and how you avoid them)

This section reverses the format: each entry names a mistake candidates actually make in production, and the strong answer is how you avoid it. Interviewers ask these as "tell me about a prompt that failed" — having yours ready is the preparation.

### Q17. What are the most common mistakes you see in production prompts?

**Strong answer:** Five, in rough order of frequency: (1) vague task — the model cannot know what "good" means; (2) buried instructions — important rules lost mid-context; (3) missing constraints — undefined edge behavior; (4) prompt sprawl — one prompt doing five jobs, doing none reliably; (5) no escape hatch — the model forced to answer where it should decline. The fix pattern is the same: structure, constraints, and a debugging procedure, not more adjectives.

**What weak answers miss:** Specificity. This question is asking whether you have a personal taxonomy of failure, built from real debugging.

**Review:** [Beginners guide §6 — pitfalls](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q18. What is "prompt sprawl" and how do you fix it?

**Strong answer:** One prompt accumulating jobs — extract, summarize, classify, format, translate — until none is done reliably. Fix: decompose into a chain (or parallel calls) where each stage has one job and its own verification. The tell in an interview: you can name what you moved OUT of the prompt, not just what you added.

**What weak answers miss:** Recognizing sprawl as a decomposition problem, not a wording problem.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q19. A stakeholder asks for "one prompt that does everything." How do you respond?

**Strong answer:** Take the requirement seriously, then test it: prototype the mega-prompt against the use cases, measure, and show the failure pattern — usually good on the common case, unreliable at the edges. Then present the chain alternative with its cost trade-off. Data beats doctrine; but walk in knowing the likely outcome is decomposition.

**What weak answers miss:** Either fighting the stakeholder on principle or agreeing without measuring. The hire signal is turning a preference dispute into a data question.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) · [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q20. What is the mistake people make with examples in prompts?

**Strong answer:** Treating examples as decoration instead of specification: too few, too similar, or inconsistent with the stated instructions (the model follows the examples over the words). The rules: examples must match the requested format exactly; include an edge case; check the set's diversity — a homogeneous set teaches the model that only the common case exists.

**What weak answers miss:** The conflict case — when instruction and example disagree, the example usually wins. That is a debugging insight, not trivia.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q21. What mistake do people make with long inputs?

**Strong answer:** Assuming position does not matter — critical material goes in the middle of a long context, where attention is weakest (lost in the middle). Fix: place the decision-critical content at the beginning and end; consider retrieval over wholesale stuffing. Second mistake: no delimiting between instructions and the input data, which both confuses parsing and creates injection surface.

**What weak answers miss:** The position effect, or the delimiter/security point.

**Review:** [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

### Q22. What is the most common security mistake in prompt design?

**Strong answer:** Trusting the system prompt — putting secrets in it, or assuming it cannot be overridden. The system prompt is instruction, not enforcement; anything security-critical belongs behind a boundary the model cannot reach (permissions, allowlists, a human approval step). A close second: feeding untrusted content into a prompt without delimiters or a verification layer.

**What weak answers miss:** Any example of what "architectural defense" means concretely.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) · [Glossary — Untrusted input](../glossary/glossary.md)

### Q23. What is the most common evaluation mistake?

**Strong answer:** Judging on vibes from the last few interactions — the sample is tiny, cherry-picked, and uncomparable across prompt versions. The fix is a saved test set and a rubric decided before looking at outputs. The evaluation mistake behind most shipped regressions is skipping evaluation entirely on "small" changes.

**What weak answers miss:** That the mistake is methodological (no set, no rubric), not perceptual ("I should look more carefully").

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q24. How do you keep your own prompt work maintainable?

**Strong answer:** Treat prompts as versioned assets: a prompt library with purpose and owner metadata, changes reviewed against a golden set, and the current prompt in a file (not in someone's chat history). Version prompts alongside the code that consumes their output, because the output contract is an API whether or not it is labeled one.

**What weak answers miss:** Having done it. This question is usually asked of mid-level+ candidates, and the difference between talking about versioning and having felt a regression is audible.

**Review:** [Prompt Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) · [Glossary — Prompt library](../glossary/glossary.md)

## Part 4 — Token and cost literacy

### Q25. How do you reason about the cost of a prompt?

**Strong answer:** Three drivers: input tokens (your prompt and context — you pay for everything the model reads, including few-shot examples and pasted documents), output tokens (usually priced higher), and call count (a chain multiplies calls; self-consistency multiplies by sampled paths). Optimization order: cut irrelevant context first (biggest lever), then constrain output length with a format spec or max tokens, then question the architecture (is a chain doing work one call could do?).

**What weak answers miss:** The input-cost realization — candidates price the output and forget the pasted 50-page document in the input.

**Review:** [Glossary — Token](../glossary/glossary.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

### Q26. What is context budgeting?

**Strong answer:** Deciding how the context window gets spent: how much for instructions, examples, retrieved material, and how much to reserve for the output — before you build the prompt. It is a design constraint like a budget: without one, few-shot examples and pasted context silently crowd out either the instructions' clarity or the output's room.

**What weak answers miss:** The word "deciding" — treating the window as something that fills up rather than something you allocate.

**Review:** [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) · [Context-Engineering repository](https://github.com/AdilShamim8/Context-Engineering)

### Q27. Your JSON responses are getting cut off mid-object. What is happening and what are the fixes?

**Strong answer:** Most likely max tokens — the response length cap is truncating output before the object closes. Fixes, in order: reduce required output (trim fields, shorten the schema), raise max tokens if the budget allows, split the generation (chain it — extract in pages and merge), or drop examples that teach verbosity. A schema-valid format does not survive truncation; the fix is budget or design, not more insistent instructions.

**What weak answers miss:** Naming the cause at all, or "ask the model to be shorter" as the first move — format and budget controls beat politeness.

**Review:** [Glossary — Max tokens](../glossary/glossary.md) · [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q28. When is a more expensive, more capable model the right call?

**Strong answer:** After the prompt is already good — right structure, right examples, right constraints — and the failure is capability (reasoning quality, instruction subtlety), not design. The decision path: fix the prompt first, verify the gap persists, then upgrade the model for the stages that need it. In chains, use the capable model only for the hard stage and cheap models for extraction and formatting — heterogeneous models per stage is a standard cost lever.

**What weak answers miss:** Model routing per stage, or reaching for the upgrade before the prompt work is done.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q29. How does prompt caching change prompt design?

**Strong answer:** Stable prefixes get cached cheaply; churn in the prefix is a cache miss. So production design puts stable instructions (system prompt, tool definitions, long rubrics) at the front and variable content at the end, and avoids gratuitous edits to the system prompt — the cost of an "improvement" to a cached prefix includes re-warming the cache. Availability and pricing are provider-specific and worth verifying against current docs.

**What weak answers miss:** The layout consequence (stable-front, variable-back) — the actual design change caching imposes.

**Review:** [Glossary — Prompt caching](../glossary/glossary.md)

### Q30. How do you set expectations with stakeholders about what prompts cost?

**Strong answer:** Give a per-call and per-workflow number, not a vibe: tokens per typical call (input and output), calls per workflow, multiply by volume, and show the levers (context trimming, shorter outputs, cheaper models for easy stages). Also set the reliability expectation: prompt spend is recurring compute, and quality fixes (verification layers) can add calls — cost and reliability trade against each other and both should be on the page.

**What weak answers miss:** The workflow-level framing — per-call pricing without volume math answers the wrong question.

**Review:** [Glossary — Token](../glossary/glossary.md) · [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q31. What is the cheapest reliability improvement you know?

**Strong answer:** An escape hatch plus a format constraint — "if the source does not state it, return `not_stated`" — costs nothing but tokens and removes an entire class of forced-fabrication failures. Runners-up: a golden set of 20–50 examples to catch regressions, and delimiter discipline between instructions and data. The pattern behind all three: cheap structure beats expensive wording.

**What weak answers miss:** Anything cheap. Candidates reach for "use a better model" when the question asks for pennies.

**Review:** [Glossary — Escape hatch](../glossary/glossary.md) · [Beginners guide §6](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)
