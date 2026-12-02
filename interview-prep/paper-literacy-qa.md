# Interview Q&A — Research Paper Literacy

Interviewers at research-flavored teams ask: "What did the chain-of-thought paper actually show?", "Which paper established self-consistency?" You do not need to have read every paper cover to cover — you need one-sentence ownership of what each *established*, enough to use it correctly in design conversation.

Every paper below is cited from [references](../references/references.md), with its arXiv link. The "established" line is the interview-ready claim; the "strong follow-up" is what gets asked next.

## How to read this file

- Learn one sentence per paper, not abstracts. The interview question is "what did it contribute?", not "recite it."
- Papers here are the load-bearing set: reasoning, tool use, position effects, injection, hallucination, surveys. If asked about a paper you do not know, say so and connect it to the nearest one you do — bluffing a paper's findings is an integrity signal, and it is negative.

## Part 1 — The reasoning lineage

### Wei et al. (2022), *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*

**Established:** That providing intermediate reasoning steps as few-shot examples ("chain-of-thought") improves performance on multi-step tasks — arithmetic, commonsense, symbolic reasoning — and that the effect appears in large models.

**Interview use:** The citation behind "CoT prompting works" — and the correct scope: the original result is few-shot CoT on tasks where reasoning changes the outcome. [arXiv:2201.11903](https://arxiv.org/abs/2201.11903)

**Strong follow-up:** "Why large models only?" — the original paper found the effect scaled with model size; small models produced fluent-but-wrong chains. Connect to the honest limit: reasoning steps can *look* right and be wrong (confabulated rationale), which is why CoT outputs get verified, not trusted.

### Kojima et al. (2022), *Large Language Models are Zero-Shot Reasoners*

**Established:** That appending "Let's think step by step" — with no worked examples — unlocks a measurable zero-shot reasoning improvement: the zero-shot CoT result.

**Interview use:** The distinction between few-shot CoT (Wei) and zero-shot CoT (Kojima) is a two-sentence answer interviewers use to check precision. [arXiv:2205.11916](https://arxiv.org/abs/2205.11916)

**Strong follow-up:** "Is the magic phrase still the right move?" — the durable lesson is not the phrase but the principle: instructing the model to reason before answering. Modern instruction-tuned models often reason on request without the incantation; the paper's mechanism, not its literal string, is what transfers.

### Wang et al. (2022), *Self-Consistency Improves Chain of Thought Reasoning in Language Models*

**Established:** That sampling multiple reasoning paths and majority-voting the final answer improves CoT reliability on tasks with verifiable answers.

**Interview use:** The paper behind the self-consistency technique — and the cost qualifier: k sampled paths means k× generation cost, worth it for high-stakes single answers. [arXiv:2203.11171](https://arxiv.org/abs/2203.11171)

**Strong follow-up:** "What does majority mean for free-text?" — self-consistency needs clusterable or exact-match answers; on open-ended generation it has no majority to take (a limit interviewers probe).
