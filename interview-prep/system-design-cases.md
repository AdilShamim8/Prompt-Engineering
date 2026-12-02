# System Design Cases — Prompt Layer

The design round asks: "build the prompt layer for X." Interviewers hand you a product need and watch you move from requirements to a prompt architecture — chains, schemas, verification, failure modes. This is the senior round: there is no single right answer, but there are strong and weak *processes*, and the process is what is graded.

Each case below gives the prompt, a strong design response, and the follow-ups interviewers actually ask. Cases are cumulative — each uses techniques from the question banks and adds the design dimension.

## How to read this file

- Practice whiteboarding these: the strong responses are written to be drawable — stages as boxes, schemas as field lists, verification as gates.
- The universal structure is in Part 1; each case then demonstrates it under different constraints. Learn the structure once, apply it five ways.

## Part 1 — The universal structure of a strong design answer

Deliver these six moves in order, in the first five minutes, before any detail:

1. **Requirements and constraints.** Who consumes the output (human, program, or downstream model)? What accuracy, latency, and cost envelope? What is the failure cost? Two minutes here is what separates senior from junior — most weak answers design for the wrong consumer.
2. **Task decomposition.** One job per prompt. Which stages: classify, extract, generate, verify? Where does judgment live vs. where is formatting? The consumer of each stage's output is the next stage's schema.
3. **Schemas between stages.** Every interface specified — fields, types, allowed values, an escape value for "could not determine." Unspecified interfaces are where chains fail in production.
4. **Verification layers.** What is checked programmatically (schema, parse, range), what is checked against source (grounding, citations), what is escalated (human review). Consequential outputs get a verification layer — this is non-negotiable in a strong answer.
5. **Failure modes and mitigations.** Name what breaks: malformed inputs, adversarial inputs, truncation, upstream model drift. For each, one mitigation. A design with no named failure modes is a design not yet finished.
6. **Measurement.** A golden set, a rubric, a regression check on every prompt change, and the metric each stage is held to. If it is not measured, it is not a design; it is a wish.

Then the interviewer picks a dimension and drills. The follow-ups in each case below are the drill.

### The meta-advice interviewers volunteer afterwards

The single most common senior-round failure is designing the prompt before the requirement: choosing few-shot or chaining because they are familiar, not because the case needs them. The second is omitting the verification layer until prompted — strong candidates volunteer it before being asked, because the question is designed to find people who think of it unprompted.

## Part 2 — Case: support-ticket triage bot

**The prompt:** "Design the prompt layer for a support bot that reads incoming tickets and routes them: billing, technical, account, spam, or escalate-to-human — with a confidence value and a one-line reason."

**Strong design response:**

- **Decomposition:** One classifier prompt, structured output — a single decision is one stage; chaining classification would be over-engineering. Schema: `{category, confidence, reason, suggested_priority}` with `category` as an enum, `confidence` as low/medium/high (calibrated buckets, not a fake-decimal number), and a `not_enough_information` escape value.
- **Examples:** 5–10 few-shot examples spanning the categories, weighted toward confusable pairs (billing vs. account) and including at least one `not_enough_information` ticket. The example set is drawn from real tickets, not synthetic ones.
- **Escalation design:** escalate on low confidence, on the escape value, and on any ticket containing account actions (refunds, cancellations) — the *policy* lives in code, not in the prompt. The prompt reports; the code decides.
- **Failure modes:** ambiguous tickets (mitigation: escape value + human queue), category drift as products change (mitigation: golden set re-run on prompt change), and adversarial tickets trying to steer routing (mitigation: the classifier only emits a category — no tool access, so steering has a small blast radius).
- **Measurement:** golden set of ~200 labeled tickets, precision/recall per category, confusion matrix reviewed monthly. Accuracy target set by the cost of a wrong route (an angry customer vs. a delay).

**Follow-ups to expect:**
- *Why not let the model free-text the reason?* — the reason feeds a dashboard; a schema'd short reason aggregates, free text does not.
- *The product wants it to also draft a reply — change the design?* — now two jobs: classify (structured, code decides routing) then draft (generative, human-in-the-loop, separate prompt). The routing decision must never depend on the drafted reply.
- *Confidence numbers are fake decimals — what do you do?* — bucketed confidence plus an escape value, calibrated against the golden set; "0.83" from a language model is theater.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) · [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)
