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

## Part 3 — Role, audience, and framing patterns

### Q15. Does role prompting ("act as a senior X") actually work?

**Strong answer:** Yes, within its scope: it activates register, framing, and defaults — the model answers more like someone with that role would, which matters for tone, terminology, and perspective. It does not add expertise the model lacks; the strong answer draws the line and gives the test: check whether the *substance* changes or only the style.

**What weak answers miss:** The line. "Role prompting improves quality" without the mechanism (activation, not competence) fails the follow-up.

**Review:** [Glossary — Persona/role prompting](../glossary/glossary.md)

### Q16. When is audience framing ("explain to a 10-year-old") more useful than a persona?

**Strong answer:** When the variable that matters is the *output's* reading level and vocabulary, not the model's perspective. Audience framing directly specifies the comprehension target — words per sentence, analogies, assumed background. A persona is indirect: it implies an audience through a character. Use the direct tool when the audience is the job; use the persona when the model needs a *stance* (skeptic, editor, devil's advocate) rather than a reading level.

**What weak answers miss:** The directness argument — or using both stacked ("act as a professor explaining to a child") without noticing the redundancy or the conflict.

**Review:** [Glossary — Persona/role prompting](../glossary/glossary.md) · [Beginners guide §4](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md)

### Q17. How do you control tone without "be friendly" hand-waving?

**Strong answer:** Specify tone by reference and example, not adjective: name the register (formal report vs. chat message), show one desired-length example of the voice, and constrain the extremes ("no exclamation marks", "no emoji", "under 120 words"). Adjectives like "professional" have many readings; an example sentence in the target voice has one. The general law: examples specify what adjectives cannot.

**What weak answers miss:** The example-based mechanism — tone is exactly the dimension where examples beat instructions.

**Review:** [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md) · [Marketing collection](../AI%20Prompts%20for%20Marketing%20%26%20Communications/)

### Q18. What is the "perspective rotation" pattern and when is it worth a call?

**Strong answer:** Asking the same question from multiple perspectives (optimist/pessimist/auditor; or three different stakeholder personas) and synthesizing — a self-consistency for judgment calls rather than single answers. Worth a call when the failure mode is blind spots in a single framing (strategy reviews, risk analysis, naming decisions); wasted when a right answer exists and the rotation just resamples the same fact.

**What weak answers miss:** Knowing when it is resampling noise rather than exploring a space.

**Review:** [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md) · [Glossary — Self-consistency](../glossary/glossary.md)

### Q19. What framing mistakes make outputs worse even when the prompt is technically complete?

**Strong answer:** (1) Leading framing — a question phrased so the desired answer is implied ("what makes our new pricing great?") biases outputs toward agreement. (2) Buried-the-lede task — the actual ask lost in background. (3) Double negatives and compound asks — the model answers half. (4) No-framing at all — the model imports the chat-UI assistant register into a document it is drafting. The fix in every case is making the deliverable and its audience explicit.

**What weak answers miss:** The leading-question bias — it is both the most common and the least noticed, and it converts a generation task into a confirmation task.

**Review:** [Beginners guide §6](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Glossary — Constraint](../glossary/glossary.md)

### Q20. When does a "critique your own answer" instruction help, and when is it theater?

**Strong answer:** It helps when the critique pass is given specific criteria (a rubric, a checklist) and the authority to change the answer — self-refinement with a target (Madaan et al., 2023, established the pattern with feedback). It is theater when the instruction is "double-check your work" with no criteria: the model, being optimized to be agreeable to its context, tends to re-justify its own prior output. Give the critic a rubric and you gave it teeth; give it nothing and it rubber-stamps.

**What weak answers miss:** The criteria condition — self-critique without a rubric is the exact "self-refine theater" trap interviewers are naming with this question.

**Review:** [Glossary — Meta-prompting](../glossary/glossary.md) · [references — Self-Refine](../references/references.md) · [Meta-Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Meta-Prompting%20and%20Prompt%20Optimization.md)

### Q21. What do you do when the model answers a *different, easier* question than the one you asked?

**Strong answer:** First diagnose why: usually the real question is ambiguous (two readings, the model took the easier one) or genuinely hard (the model substitutes the nearest familiar task). Fixes: tighten the task statement to one reading, add a constraint that rules out the easier reading, or make the difficulty explicit in the prompt. If the substitution persists, that is a capability limit — restructure (chain it, add tools) rather than rephrasing a fourth time.

**What weak answers miss:** Treating it as a wording problem after the second failed rephrase — the instinct to keep rephrasing instead of re-architecting is what's being filtered.

**Review:** [Beginners guide §6.3](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) · [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

## Part 4 — Decomposition and chaining patterns

### Q22. What signals tell you a task should be a chain instead of one prompt?

**Strong answer:** (1) Multiple distinct jobs — extract, then evaluate, then write — that each need their own instructions and verification. (2) A quality cliff — the one-prompt version is fine on simple inputs and collapses on complex ones, meaning the task outgrew a single instruction set. (3) Reuse — an intermediate output (the extraction) is valuable to another consumer. (4) Context economics — separate calls let each stage see exactly what it needs instead of sharing one bloated window.

**What weak answers miss:** Signals read from *observed failure* of the single prompt, rather than a preference for the architecture.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q23. What does chain design get wrong most often?

**Strong answer:** Stage boundaries that split a single judgment — the model extracts in stage 1 but needs information stage 2 will produce, so the interface is lossy. Design stages around *stable interfaces*: each stage's output schema fully specified, each stage able to succeed with exactly what the previous one provides. Second: no per-stage verification — one bad stage 1 poisons everything downstream, and chain verification exists to catch errors where they are cheapest to fix.

**What weak answers miss:** The interface/schema-first view of chains, or the error-propagation point.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) · [Glossary — Chain verification](../glossary/glossary.md)

### Q24. How do you size the stages of a chain?

**Strong answer:** One decision per stage, sized by what needs its own instructions and its own verification — not "one stage per sentence." Fewer, well-defined stages beat many granular ones (each interface is a failure surface and a cost center). A chain of 3–5 stages with clear jobs outperforms a 10-stage chain that fragments judgment across calls; if a stage's output is trivial, fold it into its neighbor.

**What weak answers miss:** The failure-surface argument — candidates who fragment enthusiastically have never debugged a 12-stage chain at 2 a.m.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q25. When is a chain the WRONG answer?

**Strong answer:** When a single prompt is already reliable — chains add latency, cost, and error-propagation surfaces for no gain; when the task is one judgment that cannot truly be split; and when latency matters more than marginal quality (a two-call chain doubles first-token latency). The discipline cuts both ways: the question is asked to find candidates who chain reflexively, not just candidates who never decompose.

**What weak answers miss:** Volunteering any downside of chains at all.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q26. What is chain verification, in practice?

**Strong answer:** Checking each stage's output before feeding the next: schema validation for structure, spot checks against the source for content, escape flags for "this stage cannot do its job" (missing input, below-threshold confidence). The design principle is catching error propagation at the earliest, cheapest point — a wrong extraction caught at stage 1 costs one re-run; caught at stage 4, it costs the whole chain and a debugging session.

**What weak answers miss:** The escape flag — verification without a designed failure path just moves the crash downstream.

**Review:** [Glossary — Chain verification](../glossary/glossary.md) · [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md)

### Q27. Map-and-reduce over documents — how do you design it as prompts?

**Strong answer:** The map stage gets one chunk plus a strict extraction schema, sized so each chunk fits comfortably in context with room for output; the reduce stage gets the *structured outputs* of the maps, never the raw prose, plus instructions on how to merge (sum vs. list-union vs. re-synthesis). Chunk boundaries fall on document structure, not token counts, when structure exists. Include per-chunk escape hatches so an empty chunk returns a clean "nothing here" rather than an invented summary.

**What weak answers miss:** Feeding raw text into the reduce stage, or chunking mid-logical-unit because the tokenizer said so.

**Review:** [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) · [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

### Q28. What is the relationship between chaining and agents?

**Strong answer:** A chain is a fixed pipeline — stages and order chosen at design time by you; an agent is a loop — the model plans, selects actions (usually tool calls), observes results, and decides the next step at run time. Chains: predictable, testable, right when the workflow is known. Agents: flexible, right when the path genuinely varies — but harder to test and easier to fail dangerously, so the design rule is "chain until you cannot, then agent," with tight guardrails and budgets when you do.

**What weak answers miss:** The control-flow ownership distinction — that is the entire answer to "what is an agent."

**Review:** [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md) · [Glossary — Agent](../glossary/glossary.md)

### Q29. You have a 3-stage chain and stage 2 regressed after a model update. Walk me through your response.

**Strong answer:** Stage isolation first — re-run the chain with stage 2's saved inputs against both models to confirm the regression is stage 2's, not upstream drift. Then examine the failure class (format? content? refusals?) on the golden set, because model updates often shift format behavior before content behavior. Fix in order of cost: stage prompt adjustment (constraint, example, delimiter), then schema tightening, then pinning the model version while the fix is validated. Re-run the full chain end-to-end before declaring victory — stage-local fixes can shift downstream inputs.

**What weak answers miss:** The end-to-end re-check, and version pinning as a legitimate production lever.

**Review:** [Prompt Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) · [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md)
