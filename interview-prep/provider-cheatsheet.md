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

## Concept 3 — System prompts and role separation

**What is the same everywhere:** a separate instruction layer that persists across turns (role, rules, format), distinct from user messages. The *concept* of the system prompt is universal.

**What differs by provider:** how strongly the layer is weighted against conflicting user turns, whether multi-turn conversations re-send the system prompt, how the provider recommends structuring long instructions (some communities favor explicit XML-style tags; providers document their own guidance), and what the layer is *called*.

**Interview answer shape:** "All major providers have a persistent instruction layer; the differences that matter are weighting and re-send semantics — and none of them make it a security boundary. I'd verify the current recommendation for structuring instructions from each provider's prompting guide." *(reviewed 2026-12-02)*

**Review:** [Glossary — System prompt](../glossary/glossary.md) · [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)

## Concept 4 — Sampling parameters

**What is the same everywhere:** temperature (and often top-p) as variety controls; the *semantics* of "low = focused, high = diverse" hold across providers.

**What differs by provider:** defaults (a temperature that means "creative" on one provider may be the default on another), ranges, whether both knobs are exposed, and — the one that bites in production — whether temperature zero is a true deterministic mode or just very low sampling. None of them make temperature a correctness control.

**Interview answer shape:** "Same dials, different defaults — so a config tuned on one provider does not transfer as-is. And temperature zero is not a determinism guarantee on every stack; if outputs must be identical, that's a design problem (caching, post-processing), not a knob." *(reviewed 2026-12-02)*

**Review:** [Glossary — Temperature, Top-p](../glossary/glossary.md)

## Concept 5 — Context windows and caching

**What is the same everywhere:** a token limit on what the model can see per request, input-plus-output accounting, and per-token pricing. Bigger is not free: cost, latency, and (per the research) position effects grow with it.

**What differs by provider:** window sizes (a moving target — always current-docs), how output tokens are reserved against the window, and prompt-caching availability, pricing, and minimum prefix sizes. Caching interacts with prompt design: stable prefix, variable suffix.

**Interview answer shape:** "Windows are provider-specific and growing; I'd never quote a number from memory in a design — I'd say 'verify current limits' and design to the constraint, not the brochure." *(reviewed 2026-12-02)*

**Review:** [Glossary — Context window, Prompt caching](../glossary/glossary.md) · [Long-Context guide](../Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md)

## The verification habit (the real interview answer)

Every concept above ends with "verify against current documentation" — and that *is* the answer interviewers want when they ask provider questions. The strong closing move: "The durable knowledge is the pattern (what the API enforces vs. what the prompt requests); the volatile knowledge is the parameter table — and I treat the volatile part as a lookup, not a memorization." That sentence has no expiration date. The provider documentation table in [references](../references/references.md) tracks the canonical sources with review dates.
