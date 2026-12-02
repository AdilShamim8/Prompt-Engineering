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
