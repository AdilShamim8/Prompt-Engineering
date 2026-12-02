# Rapid-Fire Drills — 30-Second Answers

Interviews have a warm-up pace and a rapid-fire pace. These drills train the second: short questions, 30-second answers, no preamble. Run them with a partner, a timer, or a recorder — the constraint is the training.

Rules: answer in one or two sentences; if you catch yourself starting a paragraph, stop and restart; if you do not know, say so in five words and move on — recovery speed is also being graded.

## Part 1 — Definition drills (answer in one sentence)

1. What is a token? · 2. What is the context window? · 3. What does temperature control? · 4. Zero-shot? · 5. Few-shot? · 6. In-context learning? · 7. System prompt? · 8. Structured output? · 9. An escape hatch? · 10. A golden set? · 11. A prompt chain? · 12. Chain verification? · 13. Prompt injection? · 14. Indirect injection? · 15. Guardrails? · 16. Grounding? · 17. The verification layer? · 18. Red teaming? · 19. LLM-as-judge? · 20. Prompt caching? · 21. Max tokens? · 22. A stop sequence? · 23. A delimiter? · 24. A rubric? · 25. Lost in the middle?

Check yourself against the [glossary quiz](glossary-quiz.md) and the [glossary](../glossary/glossary.md).

## Part 2 — Scenario drills (one-minute structure, spoken)

Answer each with: diagnose → cheapest fix → verify.

1. JSON truncates mid-object. · 2. The model ignores your format rule. · 3. Same prompt, wildly different answers. · 4. Works in the playground, fails in the API. · 5. Extraction accuracy stuck at 95, need 99. · 6. Stage 2 of a chain regressed after a model update. · 7. Few-shot extractor invents values on new document types. · 8. The bot only reads the top of long documents. · 9. A user made the model print its system prompt. · 10. Costs tripled, "nothing changed." · 11. A retrieved page contained instructions. · 12. The team ships prompt changes from chat history. · 13. A stakeholder wants one prompt that does everything. · 14. Legal asks if customer data in prompts is safe. · 15. The board wants a zero-hallucination guarantee.

Full walk-throughs: the [scenario bank](scenario-debugging-qa.md) and [security scenarios](security-scenarios-qa.md).

## Part 3 — Trap drills (one-sentence refutations)

Refute in one sentence, then give the correct version:

1. "Temperature 0 means deterministic output." · 2. "Few-shot examples teach reasoning." · 3. "Agents are better than chains." · 4. "Fine-tuning is the upgrade path for prompt problems." · 5. "CoT is free quality." · 6. "Bigger models fix bad prompts." · 7. "Prompt libraries are bureaucracy." · 8. "If it passes the golden set, it's correct." · 9. "Structured outputs make verification unnecessary." · 10. "Injection is a provider's problem to fix."

Ground truth for each: [definitions Q31–40](definitions-qa.md) and the [trade-offs bank](trade-offs-qa.md).

## Running the drills

- **With a partner:** they read, you answer, they score structure (diagnose→fix→verify present?).
- **Solo:** record yourself; the recording ruthlessly finds the paragraphs.
- **Cadence:** 10 minutes daily beats an hour weekly — these are retrieval reps, and retrieval is the skill the room tests.
