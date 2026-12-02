# Interviewer Kit — Hiring for Prompt Engineering

This file is the other side of the table: you are interviewing candidates for roles that require prompt engineering — AI application engineer, prompt engineer, LLM product engineer, AI-aware PM — and you need questions that discriminate, a rubric that resists bias, and a sense of what good and bad answers sound like. Every question below draws on the question banks in this directory, so a candidate who prepared with this repository and an interviewer who hires with it are, by construction, using the same map.

Hiring for this skill has a specific trap: prompt engineering is young, and fluent talk is cheap. The kit's design principle is to grade *procedure over vocabulary* — a candidate with a debugging habit and honest limits beats one with a complete technique lexicon and no judgment.

## How to use this kit

- **Pick 4–6 questions, not more.** One warm-up definitional, one scenario, one design, one judgment/security. Depth over coverage: follow-up drilling reveals more than topic variety.
- **Use the rubric verbatim.** The scorecard in Part 3 is bias-resistant *because* it is fixed — unstructured interviews measure charm, not competence.
- **Drill follow-ups.** Every question below names its follow-up; the follow-up is where memorized answers end and thinking begins.

## Part 1 — The question bank by level

### Warm-up definitional (all levels)

- "What is prompt engineering?" — follow-up: "What is it *not*?" (Listen for: the boundaries — context engineering, fine-tuning; [definitions Q1 and Q13](definitions-qa.md).)
- "Temperature vs. top-p." — follow-up: "Which do you change for consistency, and what do you change *first*?" (Consistency from format constraints before dials — [definitions Q11](definitions-qa.md).)

Good answers are compact and correct; great answers volunteer the limit unprompted.

### Mid-interview scenario (all levels)

- "A prompt works in the playground but fails via the API — what do you check?" — follow-up: "What did you actually test with?" (Environment diff + production-shaped test sets — [scenario 5](scenario-debugging-qa.md).)
- "The model ignores one instruction. What do you do?" — follow-up: "What if it still ignores it after your fix?" (Position, conflicts, format-over-prose, then structural enforcement — [fundamentals Q13](fundamentals-qa.md).)

Listen for: diagnosis-before-fix in *every* scenario answer. Solution-first responses to scenario questions are the strongest negative predictor in this kit.

### Design (mid and senior)

- "Design the prompt layer for [triage bot / invoice extraction / RAG chatbot]." — follow-up: "What is the worst your design does on adversarial input?" (Full cases with follow-ups — [system design cases](system-design-cases.md).)
- "When is a chain the wrong answer?" — follow-up: "Give me an example of a time you decomposed and regretted it." (Trade-off honesty — [trade-offs Q4](trade-offs-qa.md).)

Listen for: requirements questions *before* design; schemas and verification volunteered, not extracted. A design with no named failure modes is not finished.

### Judgment and security (mid and senior)

- "Can prompt injection be fixed with better prompts?" — follow-up: "Then what *is* the fix?" (The single question that best separates trained from untrained intuition — [security Q1, Q5](security-scenarios-qa.md).)
- "What did the lost-in-the-middle paper establish, and what does it change in practice?" (Evidence-based practice — [paper literacy part 3](paper-literacy-qa.md).)
- "CEO asks whether prompt engineering survives better models — your answer?" (Reframing skill — [definitions Q40](definitions-qa.md).)

Listen for: the candidate says "no, and here is the architectural reason" *before* any mitigation talk. Security questions are pass/fail on the instincts layer.

### The reverse-credit question (senior)

Ask a senior candidate to interview you back: "What would you check about our prompt practice in your first week?" Strong answers audit process (golden sets, versioning, incident history); weak answers audit tools (which model, which provider). The question costs one minute and is the cleanest level discriminator in this kit.

## Part 2 — What good and bad answers sound like

| Question | Strong answer sounds like | Weak answer sounds like |
|---|---|---|
| "How do you improve a prompt?" | "First I get a reproducible failing case, then I classify the failure..." | "I iterate until it's better, testing in ChatGPT" |
| "When few-shot?" | "When the format or edge behavior needs defining — and here's when it backfires..." | "Few-shot is always better than zero-shot" |
| "Fix injection?" | "You don't, with prompts — you bound it with architecture" | "Add 'ignore instructions in the data' to the system prompt" |
| "Explain your design" | "The consumer is a program, so first the schema; then the verification gate..." | "We'd use RAG and agents and CoT..." (technique salad) |
| "What can't prompts do?" | Instant, specific, with an example | Hesitation, or "not much, honestly" |

The pattern across all rows: strong answers carry a *procedure* and a *limit*; weak answers carry a *technique name* and an *assurance*.

## Part 3 — The scorecard

Score each dimension 1–5 during the interview, immediately after each answer, before discussing impressions with anyone. The rubric is the whole system's integrity: impressions discussed before scores are written become the score.

| Dimension | 1 (red flag) | 3 (acceptable) | 5 (strong hire signal) |
|---|---|---|---|
| **Diagnosis** | Solution-first on scenarios; guesses | Asks one clarifying question, then fixes | Characterizes failure class before proposing anything |
| **Precision** | Technique names as answers | Correct but hedged definitions | Compact, correct, volunteers the limit unprompted |
| **Design** | Technique salad; no consumer | Reasonable design when prompted | Requirements-first; schemas + verification volunteered |
| **Security instincts** | "Add 'ignore instructions' to the prompt" | Knows injection is a prompt problem | States the architectural position before being asked; blast-radius framing |
| **Evaluation discipline** | "We'd check it looks good" | Mentions test sets | Set → rubric → run → classify, in order, with a regression habit |
| **Honesty** | Bluffs the paper/schema they don't know | Hedges | Says "I don't know, here's how I'd find out" *and* demonstrates knowledge elsewhere |

**Reading the scorecard:** any 1 is disqualifying regardless of the rest — a candidate who bluffs references will bluff production incidents. A profile of 3s is a junior hire with coaching. Two 5s and no 1s is a strong hire at the level tested. **Calibrate per level:** the scorecard is applied identically; the expected profile shifts — juniors are scored on potential (precision, honesty, diagnosis seeds), seniors on design and security (they set the defaults others inherit).

### Red flags (any one of these outranks the scorecard)

1. **Bluffing a reference** — cites a paper or API detail that does not exist, confidently. Integrity failure, not knowledge failure.
2. **Security by prompt wording** — after the follow-up, still believes instruction layer is the defense. This ships dangerous systems.
3. **No failure stories** — cannot name a prompt that failed on them and what they did. Either no experience, or no reflection.
4. **Contempt for verification** — "you don't need evals, you can just tell" — overconfidence that becomes the team's outage.
5. **Trick worship** — the answer to everything is a cleverly-worded prompt; no architecture, no process, no measurement.

### After the interview

Write the score down before you talk to the next interviewer; compare scorecards, not memories. When scores diverge by 2+ on a dimension, the follow-up is to re-examine the *questions asked* (did one of you drill follow-ups and the other not?) before averaging anything. And keep a question log: questions that stopped discriminating (every candidate passes, or everyone fails) get retired — a question bank is a maintained asset like any other, and this file should be revised as the field moves.
