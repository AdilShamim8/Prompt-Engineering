# Quick Revision Cheatsheet — The Day Before

This is the last thing to read before the interview: the whole repository compressed to what you say out loud in the room. It is not a study guide — it assumes you have done the [question banks](definitions-qa.md), failed some answers honestly, and now need the compressed version. Read it the night before, again in the morning, and once more in the lobby.

Each item is phrased the way a strong answer *starts*, because in an interview, the first sentence is most of the answer.

## How to use this file

- Read the three parts in order: definitions (one-liners), the ten laws (the judgment core), and the numbers (token math you should do out loud).
- Do not learn anything new today. New material the night before costs fluency on material you already own. If something below feels unfamiliar, click through to the linked source and re-read only that.

## Part 1 — One-liners (say the first sentence, land the answer)

- **Prompt engineering:** designing the inputs — instructions, examples, context, output specs — so outputs are reliably useful, correct, and safe.
- **Prompt vs. context:** the prompt is what you author; context is everything the model sees. Instruction design vs. information payload.
- **System prompt:** persistent instructions, separate from user turns — and never a security boundary.
- **Temperature / top-p:** variety dials, not correctness controls. Consistency comes from constraints and examples.
- **Zero-shot → few-shot → fine-tune:** try in that order; escalate only on a named, measured limit.
- **Few-shot:** examples define the task's shape; selection and diversity beat count.
- **CoT:** reasoning before the answer, for tasks where steps change the outcome; confabulated rationale is its failure mode.
- **Self-consistency:** sample k paths, take the majority — for verifiable answers, at k× cost.
- **Structured output:** schema-bound, machine-parseable — format validity, never truth validity.
- **Chain:** one job per stage, schemas between stages, verification where errors are cheapest to catch.
- **Agent:** a loop — plan, act, observe, repeat. Autonomy is a budget; the architecture enforces it.
- **RAG (prompt side):** use, cite, and respect the limits of retrieved evidence; "the docs don't say" is a first-class answer.
- **Injection:** untrusted text changing behavior; prompt wording is a mitigation, architecture is the boundary.
- **Golden set:** small, hand-verified, adversarially composed, run on every change.
- **LLM-as-judge:** scalable only with a rubric, a different model family, and human calibration — else vibes at scale.
- **Prompt library / versioning:** prompts are production assets with owners, history, and regression checks.

## Part 2 — The ten laws (the judgment core)

1. **Diagnosis before treatment.** Reproduce, classify the failure, then fix — the cheapest lever that provably works.
2. **Structure beats adjectives.** Templates, schemas, and examples beat "strictly," "importantly," and "VERY."
3. **Format is not truth.** A schema-valid answer can be confidently wrong; verify content separately.
4. **The example wins the conflict.** When instruction and example disagree, the model imitates the example — keep them consistent.
5. **Position matters.** Edges get attention; the middle is where answers go to die.
6. **Escape hatches are cheap insurance.** "If the source doesn't state it, say so" removes the forced-fabrication class.
7. **Prompts are a mitigation layer, never a boundary.** Security, truth, and reliability live in architecture and verification.
8. **One change at a time, against a saved set.** Otherwise you are guessing with extra steps.
9. **Say the cost of your own fix.** Context, latency, complexity — naming the trade-off is the senior signal.
10. **Know what prompts cannot do.** Weight updates, guarantees, arithmetic at scale, secrets — and say so unprompted.

## Part 3 — The numbers (do this math out loud, slowly)

- **Tokens:** English runs ~3–4 characters per token. "A 2,000-word brief" ≈ 2,600–2,700 tokens. Say the estimate and the range.
- **Cost = (input + output) tokens × calls.** Few-shot examples and pasted documents are *input* you pay for on every call.
- **Self-consistency / ToT:** k× generation cost. Worth it for verifiable, high-stakes answers; not a default.
- **Chain cost:** stages × (latency + failure surface). Parallelize independent stages; collapse what has one job.
- **Sample-size honesty:** on 40 test cases, each case is 2.5 points; differences under ~5 points are noise, not decisions.
- **95% accuracy:** ~1 in 20 wrong. Whether that is fine or fatal depends on the failure cost — the question behind every accuracy number.

## The final read (lobby version)

Definitions are compact. Diagnosis before treatment. Structure beats adjectives. Prompts are a layer, not a boundary. Verification for what matters. Say the trade-off. Say "I don't know" like someone who knows the neighboring answer. That is the whole discipline, compressed to six sentences — the cheatsheet's cheatsheet.
