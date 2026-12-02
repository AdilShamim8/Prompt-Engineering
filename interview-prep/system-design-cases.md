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
