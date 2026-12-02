# Study Plan — From Curriculum to Interview-Ready

A week-by-week plan that sequences the whole repository into interview preparation, for the most common timeline: four weeks out. If you have less time, Part 3 is the compressed one-week version. The plan assumes honest self-assessment — Part 4 is the diagnosis that tells you which weeks to repeat.

The plan's principle: banks before mocks, mocks before the room. Reading feels like progress; recall is the only kind that counts in an interview.

## How to use this file

- Each week has a focus, concrete sessions, and a pass/fail self-check. A week you cannot pass is a week to repeat — moving forward on a failed check compounds the gap.
- Sessions are 45–60 minutes. Two a day is plenty; recall work decays fast after that.

## Part 1 — Week 1: Foundations that everything rests on

Sessions (5–6): [Beginners guide](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) §1–4 (two sessions), §5–6 (one), [Lab 1](../labs/lab-01-prompt-anatomy-and-baselines.md) (one), [definitions Q&A](definitions-qa.md) parts 1–2 spoken aloud (two).

Pass check: you can answer definitions Q1–Q20 without reading the strong answer first, and your Lab 1 baseline table exists on paper.

## Part 2 — Weeks 2–3: Techniques, security, and evaluation

Week 2 sessions (6–7): [Lab 2](../labs/lab-02-few-shot-and-structured-outputs.md), [Few-Shot guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md) + [Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) (two), [fundamentals Q&A](fundamentals-qa.md) parts 1–2 then 3–4 (two), [patterns Q&A](patterns-qa.md) parts 1–2 (one), [trade-offs Q&A](trade-offs-qa.md) (one).

Week 3 sessions (6): [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) + [security scenarios](security-scenarios-qa.md) (two), [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) + [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md) (two), [evaluation Q&A](evaluation-qa.md) (one), [paper literacy](paper-literacy-qa.md) (one).

Pass check: you can work [scenario 1, 3, 5](scenario-debugging-qa.md) out loud in under two minutes each, and you can state the injection answer — prompt wording is a mitigation, never a boundary — unprompted.

## Part 3 — Week 4: Design, mocks, and compression

Sessions (5–6): [system design cases](system-design-cases.md) — one case per session, whiteboarded (three), [mock interview](mock-interview-script.md) at your level — recorded, scored against the [interviewer kit](interviewer-kit.md) scorecard (two), [cheatsheet](quick-revision-cheatsheet.md) final pass the day before (one, no new material).

Pass check: your mock scores 4+ on accuracy, structure, and compression. If it does not, repeat the mock after two days — the second run is usually dramatically better; that is the training effect, arriving on schedule.

### The one-week compressed version

Days 1–2: definitions + fundamentals banks, spoken. Day 3: patterns + evaluation banks. Day 4: security bank + two design cases. Day 5: scenario bank, out loud, timed. Day 6: one full mock. Day 7: cheatsheet only. Compressed works if — and only if — you already knew the material and are refreshing; it cannot create fluency from zero.

## Part 4 — Self-diagnosis: finding your weak bank

Score yourself 1–5 per bank, honestly:

| If you cannot… | Your weak bank is | Fix |
|---|---|---|
| Define terms in under 30 seconds | [Definitions](definitions-qa.md) | Re-read glossary entries for the terms you missed, next day retest |
| Work a scenario without jumping to a fix | [Scenarios](scenario-debugging-qa.md) | Lab 1 + Beginners §6.3, then re-run scenarios 1–5 |
| Name limits unprompted | All technique banks | For each technique you know, write one sentence on what it cannot do — from the guide's limits section |
| Finish a design answer in five minutes | [Design cases](system-design-cases.md) | Re-learn Part 1's six moves; practice the moves, not the case |
| Score 4+ on your mock | Mock + weakest bank | Repeat the mock after fixing the weakest bank; two mock runs minimum |

The diagnosis is a loop, not a form: fix the weakest bank, re-mock, re-diagnose. Two or three iterations is normal before interview-ready.
