# Provider Differences — Concept-Level Cheat Sheet

This repository is provider-neutral by policy: techniques are taught as concepts, and provider-specific behavior is verified against current documentation, not quoted from memory. This file exists because interviews ask "how does this differ between providers?" — and the strong answer is the *shape* of the differences plus where to check, not stale specifics.

Every provider-specific claim below carries the reviewed date of this file. Per the [references policy](../references/references.md), re-verify anything older than six months before relying on it — provider APIs move faster than curricula.

## How to use this in an interview

- Lead with the concept, name the provider difference in one sentence, and offer the verification habit ("the current details are in each provider's structured-outputs docs"). That three-move answer is stronger than a recited API table, and it cannot be wrong next month.
- The three providers below are the ones this repository's references track; the same method applies to any provider: what is enforced by the API vs. requested by the prompt, and where the current semantics live.

## Concept 1 — Structured outputs (schema-enforced JSON)

**What is the same everywhere:** the concept — a mode or feature where the API constrains decoding so output conforms to a supplied schema (or at minimum parses as JSON), which is stronger than prompt-level format instructions.

**What differs by provider:** the enforcement guarantee (strict schema conformance vs. best-effort JSON validity), what schema dialect is accepted, whether tool-call arguments get the same guarantee, and the interaction with sampling settings. The [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) teaches the concepts; current specifics live in each provider's docs — see the provider table in [references](../references/references.md).

**Interview answer shape:** "Most major providers now enforce schema conformance at the API level rather than trusting the prompt to produce JSON — the differences are in strictness and schema dialect, and I'd check the current docs before designing around one behavior." *(reviewed 2026-12-02)*

## Concept 2 — Tool calling / function calling

**What is the same everywhere:** the model emits a structured call (name + arguments) for *your code* to execute; the model never executes anything itself. The prompt-level pattern (tool use) is provider-independent.

**What differs by provider:** the parameter shapes (how you describe a tool, how strictly arguments validate), whether multiple tools can be called per turn, parallel-call behavior, how the model is told about tool results (roles and message formats), and error-handling conventions for failed calls.

**Interview answer shape:** "The pattern is identical — the model emits a structured request, your code decides and executes. Providers differ in message formats and parallelism; I'd verify argument-validation behavior specifically, because that's what matters for injection surface." *(reviewed 2026-12-02)*

**Review:** [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md)
