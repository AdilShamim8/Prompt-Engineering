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
