# Interview Q&A — Trade-offs

Trade-off questions are how interviews find senior candidates: "Should we fine-tune or prompt?", "Chain or single prompt?", "Bigger model or better context?" There is no right answer — there is right *reasoning*: naming what each option costs, what the requirement actually is, and what evidence would settle it.

Each entry: the trade-off, the strong answer's decision procedure, and what weak answers miss (usually: picking a side without a decision rule).

## How to read this file

- Every answer here is a decision procedure, not a preference. Interviewers follow up with "why?" — and the answer must survive it.
- The recurring meta-answer: *it depends* is only acceptable when you say exactly what it depends *on*.

## Part 1 — Prompting vs. everything else

### Q1. Prompting vs. fine-tuning — give me the decision rule.

**Strong answer:** Prompt first, always — it is minutes to try, reversible, and no data pipeline. Escalate to fine-tuning when a *specific* prompt-limit is proven: the behavior cannot be expressed by instruction + examples (a house style the model will not adopt, a narrow domain task with thousands of consistent examples, or latency/cost at volume where moving the few-shot examples into weights is cheaper than paying their tokens every call). Fine-tuning is a project: training data, evaluation, deployment, drift management. The rule: prompting until a measured, named limit; fine-tune only that limit — not the whole task.

**What weak answers miss:** The "escalate on a named, measured limit" rule — weak answers pick a side (always prompt / we should fine-tune) with no procedure.

**Review:** [Glossary — Fine-tuning](../glossary/glossary.md) · [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Q2. Bigger model vs. better prompting — when do you upgrade?

**Strong answer:** Upgrade only after the prompt layer is done — structured, examples chosen, constraints in place — and the golden set shows the failures are capability-shaped (reasoning depth, instruction subtlety) rather than design-shaped (ambiguity, missing constraints, wrong technique). The diagnostic: a capability failure looks like "the model cannot do this even with a clear prompt and a worked example"; a design failure looks like "sometimes it nails it, sometimes not, and the pattern follows my prompt's ambiguities." Also: upgrade the *stage* that needs it — chains let you pay for intelligence only where it matters.

**What weak answers miss:** The diagnostic distinction — and heterogeneous per-stage models as the cost answer.

**Review:** [Fundamentals Q&A part 4](fundamentals-qa.md) · [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q3. When is adding a retrieval system the right call over stuffing the context?

**Strong answer:** When the material is larger than the window, changes faster than prompts can track (freshness), needs citations, or the position effects of a giant single context measurably hurt. When NOT: one small stable document set used repeatedly — direct supply plus good RAG-prompt discipline is simpler, cheaper, and easier to debug. Retrieval is infrastructure with failure modes of its own (recall misses, stale indexes); a strong answer names when the simplicity of "just include it" wins.

**What weak answers miss:** The "when not" — RAG maximalism (always retrieve) is as wrong as context maximalism (always stuff).

**Review:** [RAG Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/RAG%20Prompting.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

## Part 2 — Architecture trade-offs

### Q4. Single prompt vs. chain — the decision table.

**Strong answer:** Chain when: the task is genuinely multiple jobs; stages need different models, examples, or parameters; an intermediate output has other consumers; per-stage verification matters. Single prompt when: one judgment suffices; latency budget is tight (each stage is a network round trip); the task's quality does not decompose (splitting fragments the judgment). The tie-breaker question: *would you verify the stages separately?* If you would not, a chain adds failure surfaces without adding control.

**What weak answers miss:** The tie-breaker — a rule that settles the middle cases, not just the easy ones.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md)

### Q5. Agent loop vs. fixed chain — what does autonomy cost?

**Strong answer:** Autonomy buys adaptation to run-time variety (the path genuinely differs case to case); it costs testability (you cannot regression-test paths you did not write), predictability (latency and cost are unbounded without budgets), and safety (each tool in the loop is blast radius). Fixed chains are boring, debuggable, and fast. The rule: chain until the path variation is proven and frequent — then an agent, with step/time/tool budgets, least-privilege tools, and human gates on consequences. "Chain until you cannot, then agent" is the sentence.

**What weak answers miss:** The costs of autonomy, stated as costs — not just "agents are more powerful."

**Review:** [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md)

### Q6. Structured output everywhere vs. prose with post-processing?

**Strong answer:** Structured at every machine boundary — any output a program consumes (including your own chain's next stage) is a schema, because downstream parsing of free prose is where reliability dies. Prose for human-facing final output, where formatting is the product. The middle case — "the model writes prose, we extract the fields with another prompt" — is a hidden chain with a fragile stage; name it and replace it with a schema at the boundary. The principle: structure at interfaces, freedom at endpoints.

**What weak answers miss:** The boundary rule — structure-for-machines, prose-for-humans is one sentence and settles the whole question.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md)

## Part 3 — Quality, cost, and speed

### Q7. The latency budget is 2 seconds, your chain has 4 stages. What are your options?

**Strong answer:** In order of preference: (1) collapse stages — the chain is a design choice; two of the four stages may fold into one prompt with a schema; (2) parallelize — independent stages (three variants, three extractions) run concurrently; (3) shrink context — trim examples and documents per stage, because prompt processing time scales with input; (4) faster/cheaper models on the easy stages (formatting does not need frontier intelligence); (5) cache — stable prefixes and repeated calls with identical inputs. What you do NOT do: hope the model gets faster, or cut the verification stage to save time — you move verification to async.

**What weak answers miss:** Collapsing the chain as option one (the chain itself is negotiable), and moving verification async instead of cutting it.

**Review:** [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) · [Fundamentals Q&A part 4](fundamentals-qa.md)

### Q8. How do you set the temperature for a production system?

**Strong answer:** Start from the task: extraction/classification → low (near-deterministic; consistency from constraints, temperature only reduces surface variety); creative generation → higher, tuned on the golden set by rubric scores, not taste. Then stop fiddling: temperature is one of the least interesting knobs, and the strong answer says so — format consistency comes from constraints and examples; the dial is for variety, and most "quality problems" attributed to temperature are actually ambiguity in the prompt. Freeze the setting in config (it is part of the prompt's contract, so version it with the prompt).

**What weak answers miss:** "Freeze it in config and stop fiddling" — endless temperature tuning is the classic junior time sink.

**Review:** [Glossary — Temperature](../glossary/glossary.md) · [Fundamentals Q&A part 2](fundamentals-qa.md)

### Q9. Accuracy target vs. cost ceiling — how do you negotiate that trade-off with stakeholders?

**Strong answer:** Make the curve visible: accuracy per cost tier on the golden set (cheap model + strict schema, mid model, frontier model with verification), then let the business pick the point — with the failure costs attached ("this tier mislabels 3% of tickets; the 99% tier costs 4×"). The negotiation moves from adjectives to a menu when you bring: the accuracy-cost curve, what each accuracy point means in incident terms, and the human-review hybrid option (cheap model + review queue) that often dominates both extremes. Never bring a single number and defend it — bring the trade-off space.

**What weak answers miss:** The hybrid option, and the curve itself — without data, the negotiation is opinion vs. opinion.

**Review:** [Evaluation Q&A](evaluation-qa.md) · [Fundamentals Q&A part 4](fundamentals-qa.md)
