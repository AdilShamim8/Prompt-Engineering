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

## Part 2 — Decomposition, tool use, and search

### Zhou et al. (2022), *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models*

**Established:** That decomposing a problem into ordered subproblems — easiest first, each answer feeding the next — lets models solve problems they fail monolithically.

**Interview use:** The paper behind least-to-most prompting; the structured-decomposition answer when CoT's free-form chains drift. Connect to chaining: least-to-most is the intra-prompt version of the chain-design instinct. [arXiv:2205.10625](https://arxiv.org/abs/2205.10625)

**Strong follow-up:** "How is this different from just asking for steps?" — the ordering and dependency: each subproblem is solved and *its answer used* by the next, rather than one undifferentiated stream of reasoning.

### Yao et al. (2022), *ReAct: Synergizing Reasoning and Acting in Language Models*

**Established:** That interleaving reasoning traces with tool actions (think → act → observe → repeat) outperforms reasoning-only or acting-only on knowledge and reasoning tasks — the pattern behind agents that use tools deliberately.

**Interview use:** The citation behind "ReAct agent"; also the correct spelling trivia (ReAct, not ReACT — reasoning + acting). [arXiv:2210.03629](https://arxiv.org/abs/2210.03629)

**Strong follow-up:** "Why does the reasoning trace matter if the tools answer the question?" — the trace plans which action to take next and integrates observations; acting without reasoning is a reflex loop that repeats or thrashes.

### Yao et al. (2023), *Tree of Thoughts: Deliberate Problem Solving with Large Language Models*

**Established:** That exploring multiple reasoning branches with per-branch evaluation and backtracking (a search over thought trees) improves planning-type tasks over single-path CoT.

**Interview use:** The ToT citation — and the strong scope statement: it is for search-shaped problems (puzzles, planning with constraints); it multiplies generations per answer, so it is a targeted tool, not a default. [arXiv:2305.10601](https://arxiv.org/abs/2305.10601)

**Strong follow-up:** "When does ToT lose to plain CoT?" — on tasks without meaningful intermediate evaluation signal, branch scoring is noise; the search costs k× more and converges no better.

### Madaan et al. (2023), *Self-Refine: Iterative Refinement with Self-Feedback*

**Established:** That generating, self-critiquing against a rubric, and regenerating improves outputs across tasks — the self-refinement pattern.

**Interview use:** The citation behind the "critique your answer" pattern — with the rubric qualifier: the paper's critique step is criteria-driven; "double-check your work" with no criteria is the theater version. [arXiv:2303.17651](https://arxiv.org/abs/2303.17651)

**Strong follow-up:** "When does self-refinement hurt?" — when the model cannot evaluate its own output (no signal), self-critique rationalizes rather than corrects; the fix is external criteria or an independent judge.

## Part 3 — Reliability and context research

### Liu et al. (2023), *Lost in the Middle: How Language Models Use Long Contexts*

**Established:** That models attend less to information in the middle of long contexts — accuracy follows a U-shaped curve favoring the beginning and end, regardless of where the answer sits.

**Interview use:** The citation behind every "position matters" design claim: critical material at the edges, middle is where answers go to disappear. [arXiv:2307.03172](https://arxiv.org/abs/2307.03172)

**Strong follow-up:** "So should I put the question first or last?" — the durable practice: instructions and the question at the edges, retrieved material in the middle, and test on documents with answers at varied positions.

### Ji et al. (2022), *Survey of Hallucination in Natural Language Generation*

**Established:** A taxonomy and causal analysis of hallucination — why fluent systems generate fluent wrongness (source-data problems, training objectives rewarding plausibility over truth, decoding strategies preferring confidence).

**Interview use:** The citation behind "hallucination is a property, not a bug" — it grounds the repo's position that fabrication is managed by architecture (grounding + verification), not eliminated by wording. [arXiv:2202.03629](https://arxiv.org/abs/2202.03629)

**Strong follow-up:** "Can hallucination ever be zero?" — the engineering answer: reducible, not eliminable; the design question is the verification layer's coverage, not the fantasy of a hallucination-free prompt.

### Greshake et al. (2023), *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*

**Established:** The indirect-injection threat model — malicious instructions embedded in content the model *processes* (web pages, retrieved documents) can commandeer LLM-integrated applications, demonstrated against real system patterns.

**Interview use:** The citation behind "untrusted content is an attack surface" — and the reason prompt-only defenses are insufficient: the injection rides the same channel as the data. [arXiv:2302.12173](https://arxiv.org/abs/2302.12173)

**Strong follow-up:** "What is the actual defense?" — layered: least-privilege tools, human gates on consequences, monitoring — the paper is why "write stronger instructions" stopped being an acceptable security answer.

## Part 4 — The security and safety anchors

### OWASP Top 10 for LLM Applications

**What it is:** The industry-standard risk taxonomy for LLM applications — prompt injection, sensitive-information disclosure, supply-chain risks, over-agency, and others — maintained by the OWASP GenAI project.

**Interview use:** The reference that says "this is not a niche concern": injection ranks among the top LLM-application risks. Cite it when the interviewer asks "how seriously do people take this?" — [OWASP GenAI](https://genai.owasp.org/)

**Strong follow-up:** "Name three of the ten." — the ones a prompt engineer touches: LLM01 (prompt injection), sensitive-information disclosure, and excessive agency (tools with more capability than the task needs). You are not expected to recite the list; you are expected to know it exists and which parts your work touches.

### Simon Willison's prompt injection series

**What it is:** The clearest ongoing practitioner analysis of prompt injection since 2022 — why it is structural, why it is not a prompt problem, and what actually helps.

**Interview use:** The source behind the "please don't write 'ignore previous instructions' and call it security" stance. [simonwillison.net](https://simonwillison.net/tags/prompt-injection/)

**Strong follow-up:** "What is his core argument?" — that LLMs cannot reliably distinguish instructions from data, so the security boundary must live outside the model. Being able to attribute the argument is stronger than being able to paraphrase it vaguely.

## Part 5 — Surveys, patterns, and human factors

### Sahoo et al. (2024), *A Systematic Survey of Prompt Engineering in Large Language Models*

**Established:** The broadest recent systematic survey of the technique landscape — zero-shot, few-shot, CoT, chain designs, and the rest, organized with citations into the primary literature.

**Interview use:** The "start here" citation when someone asks where the field's techniques are catalogued — and the honest answer to "how big is this field?" (larger than a cheatsheet, smaller than a science). [arXiv:2402.07927](https://arxiv.org/abs/2402.07927)

### White et al. (2023), *A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT*

**Established:** A pattern-language treatment of prompting — reusable, named solutions to recurring problems (persona pattern, template patterns, output formats), borrowed from software design patterns.

**Interview use:** The citation behind the phrase "prompt patterns" — and behind this repository's own structure: techniques as named patterns with intent, not as vibes. [arXiv:2302.11382](https://arxiv.org/abs/2302.11382)

**Strong follow-up:** "Give an example pattern and when it fails." — e.g., the persona pattern: frames register and stance; fails the moment the task needs competence the model lacks.

### Zamfirescu-Pereira et al. (2023), *Why Johnny Can't Prompt*

**Established:** That non-experts naturally fail at prompting — they write under-specified, happy-path prompts — and that the failures are systematic, not random (a CHI 2023 study).

**Interview use:** The evidence-based answer to "why does prompt engineering exist as a discipline at all?" — because naive prompting fails in predictable ways, and the fixes are learnable. It is also the humble answer: everyone starts as Johnny. [arXiv:2307.06873](https://arxiv.org/abs/2307.06873)

### How to keep paper literacy honest in an interview

- One sentence per paper is enough; two is a lecture. Depth goes into the *application*, not the recitation.
- "I know the finding, not the title" is a fine answer — describe what was established and ask if they know the citation.
- Never cite a paper you cannot summarize: being caught bluffing one reference costs more credibility than admitting ten gaps. Interviewers trust "I don't know that one" from candidates who demonstrably know the others.
- Connect each paper to a design decision you have actually made: "the lost-in-the-middle result is why our RAG prompt puts excerpts last" is a stronger sentence than the citation itself.

**Review:** [references — all papers above with links](../references/references.md)
