# Cumulative Mastery Assessment — Scored out of 100

A cumulative, closed-book self-assessment instrument covering the whole curriculum: foundations, patterns, security, evaluation, optimization, and production discipline. Take it after completing a pathway (see the [study plan](study-plan.md) for placement); score it honestly; use the diagnostic table to route your revision. It is also the interviewer's calibration tool — [interviewer-kit.md](interviewer-kit.md) tells you how to run selections of it live.

## How to take it

- **Closed book**, except: one page of your own notes (the *making* of that page is revision); no guides, no search.
- Written answers for Part A, spoken-aloud answers for Part B (interviews are spoken; practice that way), and a small worked artifact for Part C.
- Score with the rubric points given per item; partial credit in half points; be a hard grader on yourself — the number is only useful if it is true.
- **Scale:** 85+ = interview-ready across the board; 70–84 = ready with targeted gaps; 50–69 = one more focused pass; below 50 = the fundamentals need re-consolidating before anything else.

## Part A — Foundations and patterns (30 points)

1. **(3)** Name the five components of a structured prompt and what each does. Then: which two are load-bearing for *output reliability*, and why?
2. **(3)** Explain, from first principles, why a model can produce a fluent, confident, fabricated citation. What does fluency measure, and what does it not measure?
3. **(3)** Your model's context window differs from your colleague's. What does that fact tell you about how to write prompt guidance, and what is the *right* repository policy for context-limit claims? (Rule: concept + verify-against-current-docs, never a number as fact.)
4. **(3)** Zero-shot vs. few-shot: give the two failure signatures that tell you a task needs examples (edge coverage) and one signature that tells you it does not (formatting already stable).
5. **(4)** For each task, name the reasoning pattern *and* its verification move: (a) "90 days after Dec 31?"; (b) "which contract has the strictest cap?"; (c) "seat 3 teams at 2 tables"; (d) "what does this regex match?"
6. **(4)** Self-consistency: what does the *margin* of the vote tell you that the majority answer does not? Name one class of error where consensus is actively misleading, and why.
7. **(4)** Define: instruction/data separation; abstention; blast radius. One sentence each, in your own words — a definition you cannot phrase is a term you have borrowed.
8. **(3)** State the difference between a *schema-valid* output and an *accurate* one, and give the two-line defense-in-depth that covers each separately.
9. **(3)** What is a position effect in long contexts, what did your [Lab 6](../labs/lab-06-long-context-position-effects.md) grid measure about it, and what is the redesign that follows from a "middle-at-long is worst" finding?

## Part B — Diagnosis and decisions, spoken aloud (30 points)

Answer as in an interview: diagnose, decide, justify with a metric or trade-off. Two minutes each.

10. **(5)** "A prompt improves validation accuracy but performs worse on held-out data." Diagnose the cause, name the discipline that was violated, and state what you do next — including what you *refuse* to do next.
11. **(5)** "The model returns schema-valid but factually incorrect results." Separate the two failure layers, and give one fix per layer — then say which one you buy first and why.
12. **(5)** "Retrieved content contains untrusted instructions." Walk the defense layers: where the threat enters, what the prompt layer can and cannot do, what belongs to architecture. State the boundary honestly — a prompt is not a security boundary.
13. **(5)** "An optimization improved accuracy but tripled inference cost." Do the arithmetic out loud (attempts × tokens × rate), name the middle options between ship and reject, and commit to a decision.
14. **(5)** "A prompt becomes unreliable after a model upgrade." Name the event, the trigger discipline, the artifact that records it, and the prevention.
15. **(5)** "Why not fine-tune instead of all this prompt work?" — the full ladder answer: diagnosis first, the axes (build cost, per-call cost, latency, maintainability, reversibility), the volume logic, and where fine-tuning genuinely wins.

## Part C — Production artifact (40 points)

Build a small, complete evidence package on paper (60–90 minutes, notes allowed — this part measures *method*, not recall):

16. **(10) — Dataset design.** A 12-item dataset for 2-class classification with: label spec + precedence rule, coverage grid, splits with the boundary-twins rule, the leakage-audit checklist applied, and the majority-class baseline computed from your own class balance. *(Graded: spec 2, grid 2, splits+twins 3, audit 2, baseline 1.)*
17. **(10) — Prompt spec.** The full [spec template](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) for one prompt of the system above: ID/version/owner, task, inputs, output contract, model config, evaluation dataset, acceptance criteria, known limitations, change history, rollback instructions. *(Graded: completeness 5, honesty of limitations and acceptance criteria 3, rollback actionable 2.)*
18. **(10) — Release decision.** The regression table (incumbent vs. candidate, ≥3 rows beyond accuracy, canary row included), the written release/hold/rollback decision with a *pre-declared* rollback condition, and the monitoring lines with thresholds. *(Graded: table 4, decision 3, monitoring 3.)*
19. **(10) — Report and limits.** A one-page report: what was built, the measured numbers and their dataset versions, what the optimizer (or manual A/B) changed and what held-out data said, the one honest "what this cannot do yet" paragraph, and the next review date. *(Graded: numbers-with-provenance 4, honest-limits paragraph 4, review date + framing 2.)*

## Diagnostic routing table

| If you lost points in… | Your revision is… |
|---|---|
| A1–A4, A8 | [Beginners guide](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) Stages 1–2 + [Structured Outputs](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) |
| A5–A6 | [Reasoning Patterns guide](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md) + [Lab 6](../labs/lab-06-long-context-position-effects.md) |
| B10, B11 | [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) + [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md) |
| B12 | [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) + [Lab 4](../labs/lab-04-injection-red-teaming.md) |
| B13, B15 | [Prompt Selection decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) |
| B14 | [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) + [Lab 11](../labs/lab-11-production-prompt-release.md) |
| C16 | [Lab 10](../labs/lab-10-evaluation-dataset-design.md) |
| C17–C19 | [Lab 11](../labs/lab-11-production-prompt-release.md) + [Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) |

## Scoring and retake discipline

Score once, in one sitting, with the rubric. Log the number and the date; retake after targeted revision (not next Tuesday — the spacing rule from the [study plan](study-plan.md) applies). The instrument is cumulative by design: a score achieved by memorizing this file's rubric is a score the next interview will expose. What the assessment certifies is not knowledge of the repository — it is the *working method*: diagnose before prescribing, measure before shipping, write the decision down.
