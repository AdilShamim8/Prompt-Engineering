# Glossary Quiz — Test Yourself Before the Room

The [glossary](../glossary/glossary.md) is the repository's ground truth; this file tests whether you own it. Cover the right column, answer out loud, then check. The quiz format matches how the terms appear in interviews: definitions first, then the compare-and-contrast pairs, then the traps.

Score yourself honestly: anything you hesitated on is a miss for interview purposes — hesitation reads as uncertainty in the room.

## Part 1 — One-line definitions (cover the answer)

| Term | One-line answer |
|---|---|
| Few-shot prompting | Worked input→output examples in the prompt; selection and diversity matter more than count |
| System prompt | Persistent instruction layer across turns — never a security boundary |
| Context window | Max tokens per request (input plus, often, reserved output) — verify against current docs |
| Golden set | Small, hand-verified test set; runs on every prompt change to catch regressions |
| Escape hatch | An instruction letting the model decline instead of guessing |
| Guardrails | Constraints + examples + format rules + verification; a design stance, not a guarantee |
| LLM-as-judge | A model scoring outputs against a rubric; needs calibration and bias checks |
| Prompt chain | Pipeline of stages, each consuming the previous stage's output |
| Chain verification | Checking each stage's output before it feeds the next — catch errors where they're cheapest |
| Lost in the middle | Models attend least to the middle of long contexts; put critical material at the edges |
| Prompt injection | Untrusted text changing model behavior; prompt wording mitigates, architecture bounds |
| Indirect injection | Payload arrives via processed content (retrieved docs, pages, files), not the user's message |
| In-context learning | Task behavior acquired from prompt content, without weight changes |
| Grounding | Constraining answers to supplied sources — reduces, does not remove, fabrication |
| Verification layer | The checks between model output and consequence; non-negotiable for consequential outputs |

## Part 2 — Compare and contrast (two sentences each)

| Pair | The contrast that matters |
|---|---|
| Temperature vs. top-p | Both variety dials, not correctness controls; one reshapes the distribution, the other truncates it |
| Prompt vs. context | Authored instruction layer vs. everything the model sees |
| Zero-shot vs. few-shot vs. fine-tuning | Try in that order; escalate only on a measured, named limit |
| Direct vs. indirect injection | Whose message carries the payload; indirect dominates real risk |
| JSON mode vs. prompt-level schema | Decoding-enforced vs. politely requested; both constrain format, never truth |
| Chain vs. agent | Fixed pipeline you designed vs. a loop the model directs at run time |
| Grounding vs. verification | Constraining answers to sources vs. checking outputs before consequence |
| A/B testing vs. golden set | Production-time behavior on real users vs. development-time correctness on a fixed set |
| RAG vs. long-context | Retrieve the relevant subset vs. supply everything; different jobs, same prompt-side discipline |
| Persona vs. audience framing | A stance the model takes vs. a reader the output targets |
