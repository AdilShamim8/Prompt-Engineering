# Mock Interview Scripts — Prompt Engineering

Reading question banks is studying; running a mock is training. This file contains three complete, timed mock interview scripts — junior, mid-level, and senior — that you can run with a friend, a recorder, or yourself. Each script uses the question banks in this directory, so your preparation and your practice use the same material.

Timing and difficulty match real loops: warm-up definitions, mid-interview fundamentals and scenarios, late-interview design and judgment. Run the whole script without stopping — the endurance is part of what is being trained.

## How to run a mock

- **Time it strictly.** Each script states minutes per question. Going over is a failure mode, not thoroughness — real interviews cut you off.
- **Answer out loud.** Reading answers silently trains reading. Speaking trains retrieval — and exposes every "I knew that" that you did not.
- **Record and replay once.** Note every filler phrase, every answer over 90 seconds, and every question where you invented a fact. Inventing facts in practice is how people do it in the room.
- **Score with the interviewer kit's rubric.** The interviewer kit (added later in this directory) contains the scoring rubric used across all three scripts.

## Mock 1 — Junior (45 minutes)

Target: you have completed [fundamentals](fundamentals-qa.md) and the [Beginners guide](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md); you are interviewing for a first role touching AI features.

| # | Minutes | Question (source) | What the interviewer is checking |
|---|---|---|---|
| 1 | 3 | "What is prompt engineering?" ([definitions Q1](definitions-qa.md)) | Can you define the discipline without jargon |
| 2 | 3 | "Walk me through the parts of a good prompt." ([fundamentals Q1](fundamentals-qa.md)) | Structure vocabulary, not vibes |
| 3 | 4 | "What's few-shot? When would you use it?" ([definitions Q9](definitions-qa.md)) | Technique + selection condition |
| 4 | 3 | "What's the difference between temperature and top-p?" ([definitions Q11](definitions-qa.md)) | Precision on commonly confused knobs |
| 5 | 4 | "The model keeps ignoring your format instruction. What do you try?" ([fundamentals Q13](fundamentals-qa.md)) | Diagnosis before escalation |
| 6 | 4 | "Here's a vague prompt: 'write about our product.' Improve it." ([lab 1](../labs/lab-01-prompt-anatomy-and-baselines.md)) | Live rewriting, out loud |
| 7 | 4 | "What can go wrong when prompts hit production users?" ([fundamentals Q17](fundamentals-qa.md)) | Failure vocabulary: edges, sprawl, no escape hatch |
| 8 | 5 | "Explain prompt engineering to a non-technical colleague." ([stakeholder drill 1](stakeholder-communication-qa.md)) | Compression and honesty |
| 9 | 5 | Your question time: "What does the team's eval process look like?" | Whether you ask process questions at all |

**Pass bar:** every definitional answer lands in under 45 seconds; the live rewrite (Q6) produces a five-component prompt; Q7 names at least three distinct failure classes.

## Mock 2 — Mid-level (60 minutes)

Target: you have completed the [advanced guides](../Advanced%20Prompt%20Engineering%20Techniques/) and [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md); you are interviewing to own prompt features.

| # | Minutes | Question (source) | Checking |
|---|---|---|---|
| 1 | 4 | "Design the prompt layer for a support-ticket triage bot." ([design case 2](system-design-cases.md)) | Requirements-first design; schema thinking |
| 2 | 4 | "Now product wants it to draft replies too — change the design." (same case follow-up) | Decomposition under change |
| 3 | 5 | "Your extraction chain regressed after a provider update. Walk me through your response." ([scenario 3](scenario-debugging-qa.md)) | Regression discipline, not panic |
| 4 | 5 | "How do you evaluate a prompt? Procedure." ([evaluation Q1](evaluation-qa.md)) | Set, rubric, run, classify — in order |
| 5 | 5 | "LLM-as-judge: when is it legitimate?" ([evaluation Q9](evaluation-qa.md)) | Bias list + calibration condition |
| 6 | 4 | "Chain or single prompt for this workflow? Rule?" ([trade-offs Q4](trade-offs-qa.md)) | A decision procedure, not a preference |
| 7 | 5 | "A user got the model to reveal its system prompt. Incident response." ([scenario 10](scenario-debugging-qa.md)) | Blast radius before embarrassment |
| 8 | 5 | "What did the lost-in-the-middle paper establish?" ([paper literacy part 3](paper-literacy-qa.md)) | One-sentence ownership of a finding |
| 9 | 6 | "We need 99% extraction accuracy. Tell me honestly what you'll deliver." ([scenario 4](scenario-debugging-qa.md)) | Expectation setting under pressure |
| 10 | 4 | Your questions: "How do prompts move from idea to production here?" | Process curiosity, ownership signal |

**Pass bar:** Q1 opens with requirements questions (who consumes the output, what volume, what failure cost); Q4 names the rubric-before-outputs order; Q9 proposes verification-on-the-tail rather than "prompt harder."
