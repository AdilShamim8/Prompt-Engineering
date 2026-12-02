# Portfolio and Take-Home Assignments

The last mile of interview selection: the take-home and the portfolio conversation. Many candidates with excellent live-interview skills lose the offer here, because the take-home rewards *process artifacts* — baselines, test sets, documented failure modes — that vibes-based preparation never produces.

This file has two halves: how to do a prompt-engineering take-home well, and how to turn the [labs](../labs/) into portfolio artifacts you can talk about in the room. Both rest on the same principle the whole curriculum teaches: evidence over assertion.

## How to use this file

- Interviewing now? Read Parts 1–2 (the take-home method and the portfolio).
- Building toward interviews over weeks? Do the labs, then Part 3 (turning them into talking points).
- The examples reference the three labs by the artifacts they produce — do not describe artifacts you have not built; interviewers ask follow-ups, and the difference is audible.

## Part 1 — The take-home method

A typical prompt-engineering take-home: "Here are N inputs (emails, tickets, documents, briefs). Produce the prompt(s) that do X, and explain your approach." The deliverable is rarely the prompt — it is the *reasoning trail*. The method that scores:

1. **Restate the requirement as a consumer question.** Who/what consumes the output, and what does "correct" mean to them? Write this down first; it anchors everything and it is the first thing reviewers look for.
2. **Establish a baseline before improving anything.** The simplest zero-shot prompt, run on a handful of inputs, with its failures noted. A take-home with no baseline has no evidence of improvement — only a final answer that could be luck.
3. **Build a small test set** (15–30 inputs if none was provided), deliberately including edge cases and at least one input the prompt should *decline*. Label the expected outputs. This is the artifact that separates engineering from prompt-tweaking.
4. **Iterate against the test set, one change at a time.** Keep a short log: change → why → measured effect. Two or three log entries are enough; they demonstrate the discipline, which is the point.
5. **Document the final design with its limits.** The prompt, the schema, the escape values, what the evaluation showed, known failure modes, and what you would do with more time. The "limits" section is what senior reviewers read first — it is the honesty test.
6. **Include the failures you found.** Inputs the final prompt still misses, and why you accepted (or would fix) each. A take-home with zero known failures reads as either a trivial task or an incomplete look at it.

**The anti-pattern reviewers name most often:** a take-home with only the final prompt and a paragraph of enthusiasm. No baseline, no test set, no failure analysis — nothing to evaluate but the prose.

## Part 2 — Common take-home shapes, solved

- **"Classify/extract these documents."** Schema with escape values; few-shot set including the hard cases; the arithmetic or rule checks that run *outside* the prompt; per-field error analysis rather than a single accuracy number.
- **"Build a RAG-style answerer over these docs."** The answer-only-from-sources instruction, the citation requirement, the decline example, position-aware layout, and — the scorer — a test question the docs *cannot* answer, answered correctly with "not stated."
- **"Draft/reply agent."** Blast-radius design: what the draft can and cannot do, the human gate, the injection considerations. Show the security thinking even if the assignment does not ask — that is the differentiator.
- **"Evaluate this prompt."** The meta-take-home: build the rubric and set *first*, produce scored results, and identify the failure classes the prompt cannot fix (the "this is an architecture problem" section).

## Part 3 — Turning the labs into portfolio artifacts

The three labs produce exactly the artifacts interviewers probe for:

- **[Lab 1](../labs/lab-01-prompt-anatomy-and-baselines.md) — the baseline table.** Vague prompt vs. structured prompt, side by side, with your measured improvement. *Talking point:* "here is how I know structure helped — I kept the baseline." Every "improvement" claim in your portfolio rests on this habit.
- **[Lab 2](../labs/lab-02-few-shot-and-structured-outputs.md) — the few-shot extractor.** A working extraction prompt with a schema and a *diverse* example set you can defend (why these examples, why the edge case, why the decline example). *Talking point:* example selection as a design decision, with the failure you prevented.
- **[Lab 3](../labs/lab-03-evaluation-and-regression-testing.md) — the scored test set.** A golden set with a rubric, run across two prompt versions, showing both a win and a caught regression. *Talking point:* "this is what I check before any prompt change ships." It is the strongest single artifact for mid-level+ roles — it is the process conversation, pre-built.

**How to present them:** one artifact per story, in STAR form, ending with the artifact's *limit* ("it passed the set, but the set is 25 inputs; production volume would need sampling"). A portfolio that presents only successes is a portfolio with no process in it.
