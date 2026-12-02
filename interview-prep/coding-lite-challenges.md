# Coding-Lite Challenges — The Hands-On Round

Some prompt-engineering interviews include a hands-on screen: write the schema, fix the failing tool call, design the retry. This repository is deliberately a reading-and-practice repo (no build step — see the [ROADMAP](../ROADMAP.md) scope decisions), so this file is written the same way: challenges with solutions shown as text you can read and critique, not runnable code.

The skills are real even where the code is illustrative: a schema you can design on a whiteboard survives the round; one you can only produce in an IDE does not.

## How to use this file

- Each challenge gives the situation, then a strong response. Cover the response, attempt it on paper, then compare.
- The grading bar: would your schema/tool design *parse*, would its *edge cases* return clean failures, and could you *explain* every field's purpose out loud.

## Challenge 1 — Design the extraction schema

**Situation:** "Extract from this customer email: the customer's name, their order number, what they want done, and their sentiment. Our system will consume it."

**Strong response:** A schema with an escape value and a source anchor:

```json
{
  "customer_name": { "type": "string", "nullable": true },
  "order_number": { "type": "string", "pattern": "[A-Z]{2}-[0-9]{6}" },
  "requested_action": {
    "type": "string",
    "enum": ["refund", "replacement", "cancel_order", "status_inquiry", "account_change", "none_stated"]
  },
  "sentiment": { "type": "string", "enum": ["calm", "frustrated", "angry"] },
  "unclear_or_missing": { "type": "boolean" }
}
```

And say what the schema *is doing*: `order_number` as a pattern so format drift fails loudly; `requested_action` as an enum with `none_stated` so the model has a legitimate decline instead of inventing an intent; sentiment as three anchored buckets (fake decimals are theater); `unclear_or_missing` as a flag the downstream reviewer filters on. The verbal close: "Every field has a failure mode, and the failure returns a clean value, not a guess."

**What weak responses miss:** The escape values, and any answer to "what happens when the email doesn't say?" — schemas without a designed decline are hallucination invitations. Also missing: why enum beats free text downstream.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) · [Glossary — Escape hatch](../glossary/glossary.md)

## Challenge 2 — Fix the failing tool loop

**Situation:** "A chatbot has one tool: `get_order(order_id)`. The model called it with `order_id: "the last one"` and your API returned an error. The model then told the user 'I've checked your order and it ships Friday.' What went wrong?"

**Strong response:** A three-failure diagnosis, in order of severity:

1. **The hallucinated follow-through.** The tool *errored*; the model narrated success. The fix is a system-prompt rule plus a verification gate: an error response the model must relay ("I couldn't look that up — can you give me your order number?"), never improvise a plausible outcome. This is the same class as any fabricated answer — the model papered over missing data with confidence.
2. **Argument validation gap.** The call should never have fired with `"the last one"` — tool-argument validation (or the tool's own error type) should catch malformed IDs before the API call, returning a structured "invalid order id" the model can relay to the user.
3. **Turn design.** The model had no legitimate way to ask for what it needed. Give it an `ask_user` path (or the system prompt's explicit instruction to request missing identifiers), so the natural next move is a question, not a guess.

**What weak responses miss:** Failure 1 — candidates chase the argument validation and never notice the model *lied about the outcome*. The narration-of-failure is the interview's real test.

**Review:** [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md) · [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md)

## Challenge 3 — Design the retry policy

**Situation:** "Your extraction stage returns invalid JSON about 2% of the time. You're the last check before the accounting system. Design what happens on failure."

**Strong response:** A layered policy, each layer named with its trigger and cap:

1. **Validate** — parse the response against the schema the moment it lands; failure is detected here, not downstream.
2. **Classify the failure** — truncation (mid-object cutoff → raise the token cap, retry once), malformed-but-complete (schema violation → retry once with the schema restated), wrong content (valid JSON, wrong values → do NOT retry the same prompt; that's a prompt bug, retrying just re-rolls dice).
3. **Retry with a budget** — one retry, with the *fix for the failure class* (token cap or restated schema), never a bare identical re-call. A second failure routes to the exception queue.
4. **Fail safe** — the exception queue gets the raw output, the document, and the failure class; a human resolves it. The accounting system never receives unparsed text.

The sentence that closes it: "The policy's job is to make failure *loud, classified, and bounded* — two loud failures cost less than one silent wrong number in accounting."

**What weak responses miss:** The failure-class split — the wrong-content case where retrying is the *wrong* move. Blanket "retry 3 times" is the answer being filtered out.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) · [Glossary — Chain verification](../glossary/glossary.md)

## Challenge 4 — Write the verification check

**Situation:** "Given a summary and the document it came from, describe (in words or pseudocode) the check that catches summaries that say more than the document does."

**Strong response:** A claim-level spot check, described as a pipeline, not a single test:

1. **Extract claims** — a second model pass over the summary with a strict instruction: list each factual claim as a short, self-contained sentence (schema: `{claim, location_in_summary}`). This stage is extraction, so it is schema-bound, not free text.
2. **Match against the source** — each claim is checked for support: a second prompt receives the claim and the source document and returns a verdict enum — `supported`, `contradicted`, `not_addressed` — with a required `source_quote` when `supported`. The quote requirement is the anti-hallucination device: a judge that must quote tends not to bless what is not there.
3. **The rule** — any `contradicted` or `not_addressed` claim fails the summary for consequential use; the failure routes the summary for revision or human review.
4. **Know its limits** — say them unprompted: this is an LLM judge, so it inherits judge biases (position, verbosity), and it needs calibration against human-labeled examples; it is a *screening* layer that cheaply removes unsupported summaries, not a proof of correctness.

**What weak responses miss:** The quote requirement and the calibration honesty — both are what make it engineering rather than a vibe.

**Review:** [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md) · [Evaluation Q&A — LLM-as-judge](evaluation-qa.md)

## What interviewers grade in the hands-on round

| Dimension | Strong | Weak |
|---|---|---|
| Edge cases | Escape values and failure modes designed in | Happy path only |
| Failure behavior | Loud, classified, bounded | Silent, uniform, or unbounded retries |
| Tool discipline | Model requests what it needs; never narrates unverified outcomes | Model improvises outcomes |
| Structure | Schemas between stages; validation at every machine boundary | Prose handoffs |
| Self-critique | Names the limits of your own design | Presents the design as done |

The last row is the tiebreaker: the candidate who says "and this fails when..." is the one who has operated the design in production.
