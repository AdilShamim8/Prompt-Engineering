# Interview Q&A — Evaluation and Metrics

Evaluation questions separate people who *improve* prompts from people who *change* them. Every prompt-engineering interview reaches this round, because it is where taste becomes engineering: test sets, rubrics, metrics, judges, and the regression discipline that keeps quality from drifting.

The format matches the other banks. The graded skill: turning "it seems better" into a number you would act on — and knowing which number, for which failure.

## How to read this file

- Work [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md) before the interview: having actually built a scored test set changes how these answers sound, and interviewers can hear it.
- Metrics questions have math in them. Do the arithmetic out loud, slowly — a right method with a wrong number is a communication failure, and interviewers score both.

## Part 1 — Test sets and rubrics

### Q1. How do you evaluate a prompt? Give me the actual procedure.

**Strong answer:** (1) Build a test set before more iteration — 20–50 real inputs minimum, drawn from production-like samples, deliberately including edge cases and past failures. (2) Define the rubric before looking at outputs: what dimensions (accuracy, completeness, format compliance, tone), scored how (binary pass/fail, 1–5 scale, per-field match) — decided first so the outputs cannot bias the criteria. (3) Run the prompt against the set, score against the rubric, and categorize failures by class, not count. (4) Iterate against the *classes*, re-running the whole set each time. (5) Keep the winner with evidence, and freeze the set into the regression suite. The one-line version: set, rubric, run, classify, iterate — in that order.

**What weak answers miss:** The order — defining the rubric before seeing outputs, and building the set from real inputs rather than convenient examples.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) · [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md)

### Q2. What makes a test set "golden"?

**Strong answer:** Three properties: hand-verified (a human confirmed the correct output for each input — that is the "golden" part), small enough to re-run on every change (20–50 for most tasks; enough to catch the classes you know about), and adversarially composed (edge cases, past regressions, deliberately tricky inputs — not the easy middle of the distribution). It grows from incidents: every failure that ships becomes a test case, which is how the set stays ahead of your blind spots.

**What weak answers miss:** "Golden" meaning human-verified, and the growth mechanism — a static test set ages into testing yesterday's failures only.

**Review:** [Glossary — Golden set](../glossary/glossary.md)

### Q3. Binary pass/fail or a 1–5 rubric — how do you choose?

**Strong answer:** By whether quality is a judgment or a fact. Extraction, classification, format compliance: binary per-field pass/fail — an output either has the right value or does not, and binary scores aggregate cleanly into rates you can track. Open-ended generation (summaries, copy, advice): a rubric with 3–5 named dimensions (accuracy, completeness, tone, safety), each anchored with a description of what 1 and 5 mean — anchors are what make two reviewers score the same output the same way. The failure pattern to name: a 1–5 scale with no anchors is not a rubric, it is a mood.

**What weak answers miss:** The anchor point — and that mixing types (binary on judgment tasks, scales on extraction) is the common wrong answer.

**Review:** [Glossary — Rubric](../glossary/glossary.md)

### Q4. Your test set scores 100%. Is that good?

**Strong answer:** No — it means the set is too easy or too small, and it has stopped doing its job: a set that can never fail cannot detect a regression. Healthy sets miss at least occasionally on active development; if a month of prompt changes never moves the score, either the changes are cosmetic or the set cannot see what they affect. The maintenance move: keep a stretch section of deliberately hard cases, and re-audit the set against production drift — inputs change shape over time, and a stale set passes prompts that fail in the real mix.

**What weak answers miss:** "A set that never fails is useless" as a stated principle — celebrating the 100% is the trap this question is built around.

**Review:** [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md)

## Part 2 — Metrics, with arithmetic

### Q5. Extraction evaluation: 40 test cases, the model gets 34 right. Walk me through the number.

**Strong answer:** 34/40 = 0.85 = 85% — but say immediately that the aggregate hides the structure: are the 6 failures one field, one document type, one pattern? Six failures on the same field is a targeted fix; six scattered is diffuse. Also compute the confidence story: with 40 cases, each case is 2.5 points — so the honest claim is "85%, ±5-ish," and the difference between 85% and 88% on 40 cases is noise, not improvement. Small-set differences under ~5 points are not decisions.

**What weak answers miss:** The dispersion question and the sample-size honesty — treating 87.5% vs 85% as a result rather than a coin flip.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q6. When do precision and recall enter prompt evaluation?

**Strong answer:** Whenever the output is a *selection* — extraction (did it pull the right fields), classification (right labels), RAG retrieval (right chunks). Precision: of what the model produced, how much was correct (over-extraction, hallucinated fields hurt it). Recall: of what should have been produced, how much appeared (missed fields, skipped documents hurt it). The trade-off is a *design lever*: a stricter prompt raises precision and lowers recall — an escape hatch trades a little recall for a big precision gain. Name which failure the business feels more, and the metric to watch follows.

**What weak answers miss:** The lever framing — that prompt changes move precision and recall in opposite directions, and "improve both" is not a setting.

**Review:** [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md) · [Glossary — Escape hatch](../glossary/glossary.md)

### Q7. How do you evaluate something open-ended, like a summary?

**Strong answer:** Rubric with anchored dimensions (faithfulness to source, coverage of key points, concision, tone), scored by a human or a calibrated LLM judge — plus at least one objective check that is not a judgment: did every factual claim in the summary appear in the source? (citation/entailment spot-check), does it respect the length spec? The pattern: subjective dimensions on rubrics, objective dimensions in code, and a sampling plan for the human portion (you cannot hand-score every summary; you can score a random 5% plus every flagged one).

**What weak answers miss:** The objective/subjective split, and the sampling plan — "a human reviews them" without a *rate* is not an evaluation, it is a hope.

**Review:** [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)

### Q8. What do you do when two rubric reviewers disagree on the same output?

**Strong answer:** Disagreement is data about the rubric, not the reviewers: the dimension is under-specified (no anchors), or the scale is too fine for the judgment (distinguish 3 vs 4 is asking sub-perceptual resolution — collapse it). Fix: calibrate on a shared batch, write the anchor the disagreement revealed, and accept a tolerance (scores within 1 are agreement on a 5-scale). If disagreement persists on a dimension, replace the judgment with an objective check — the dimension was asking humans to do a machine's job.

**What weak answers miss:** Treating disagreement as reviewer error to average away, rather than a rubric defect to fix.

**Review:** [Glossary — Rubric](../glossary/glossary.md)
