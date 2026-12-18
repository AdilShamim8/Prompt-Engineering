# Curated Book Library and Reading Guides

Four professional books anchor this repository's upgrade: two on prompting itself, one on building applications around foundation models, and one on interviewing in the field. This page tells you what each book is, who it serves, which chapters matter most, and exactly where each book's ideas are practiced in this repository — a reading-to-practice map, not a summary of the books' content.

**How to use this page with the curriculum.** The books supply depth and perspective; the repository supplies structure and practice. A unit of study here is: read a book chapter, work the matching repository module, do its exercise, and run its evaluation task. The map at the bottom makes those pairings explicit.

**Access and licensing stance.** These books are commercially published. A subscription or purchase gives you *reading* access, not the right to redistribute: nothing in this repository reproduces book chapters, passages, exercises, question banks, or proprietary code. What we write is original — explanations in our own structure, our own worked examples, our own exercises — with the relevant book and chapter cited as further reading. This repository is a companion to the books, not a substitute for them.

**Verification note (2026-12-18).** Titles, authors, publishers, years, and chapter lists below were verified against the publishers' catalog pages and the authors' own public materials at audit time. Book 4 is a forthcoming title at this writing — see its entry for what is and is not verified.

## Book 1 — Prompt Engineering for LLMs

| | |
|---|---|
| Full title | *Prompt Engineering for LLMs: The Art and Science of Building Large Language Model-Based Applications* |
| Authors | John Berryman, Albert Ziegler |
| Publisher / year | O'Reilly Media, 2024 (first edition) |
| Official page | [oreilly.com/library/view/prompt-engineering-for/9781098156145](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) |
| Best for | The reader who has the basics of prompting and wants a rigorous mental model of how prompt text maps to model behavior |

**What it is.** A practitioner's treatment of prompt construction as an engineering discipline: how LLMs turn text into behavior, how to assemble the content of a prompt (context, instructions, examples), how to structure and constrain outputs, and how chat, workflows, and evaluation fit together. Its stance — that prompting is a craft with teachable principles rather than folklore — matches this repository's.

**Recommended chapters by learner goal:**

| If you want to… | Read | Then practice here |
|---|---|---|
| Understand what the model is actually doing with your text | Part I, Ch 2 | [Beginners guide §2](../AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md) — then [Lab 1](../labs/lab-01-prompt-anatomy-and-baselines.md) |
| Move from chat-style use to application-oriented prompting | Part I, Ch 3 | [Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) |
| Assemble prompts with intent (content, ordering, examples) | Part II, Ch 5–6 | [Lab 7 — Prompt Assembly](../labs/lab-07-prompt-assembly.md), [Few-Shot guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md) |
| Tame unreliable outputs | Part II, Ch 7 | [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md), [Lab 8 — Classification Reliability](../labs/lab-08-classification-reliability.md) |
| Evaluate what you build | Part III, Ch 10 | [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md), [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md) |

**Prerequisites:** comfort with the Beginners guide's Stage 1–2 material. **Related documentation:** [OpenAI prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering), [Anthropic prompt engineering docs](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview).

## Book 2 — Context Engineering with DSPy

| | |
|---|---|
| Full title | *Context Engineering with DSPy: Self-Optimizing Prompt Pipelines for Building Reliable AI Agents* |
| Author | Mike Taylor |
| Publisher / year | O'Reilly Media, 2026 |
| Official page | [oreilly.com/library/view/context-engineering-with/0642572261603](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/) |
| Best for | The engineer ready to replace hand-tuned prompting with measured, programmatic optimization |

**What it is.** The evaluation-driven approach to prompt pipelines: declare what your program takes and produces (signatures), assemble modules, then *let an optimizer tune the prompts against a labeled dataset with a metric you chose*. It is the book-length treatment of the shift this repository teaches in the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md): from prompts as hand-written artifacts to prompts as compiled output of a measured process.

**Recommended chapters by learner goal:**

| If you want to… | Read | Then practice here |
|---|---|---|
| See why manual prompting stops scaling | Ch 1, then Ch 3 | [Automatic Prompt Optimization guide §1–2](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) |
| Build your first optimizing program | Ch 2–3 | [Lab 9 — DSPy Optimization](../labs/lab-09-dspy-optimization.md) |
| Collect datasets that make optimization honest | Ch 4 | [Lab 10 — Evaluation Dataset Design](../labs/lab-10-evaluation-dataset-design.md) |
| Choose metrics that mean something | Ch 5 | [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) |
| Compare optimizers (bootstrap → MIPROv2 → GEPA) | Ch 6 | [Optimization guide §3](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) |
| Optimize coding-agent instructions | Ch 11 | [Lab 12 — Coding-Agent Instruction Optimization](../labs/lab-12-coding-agent-instruction-optimization.md) |

**Prerequisites:** Stage 3 of the curriculum (especially [Evaluation](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)); basic Python. **Related documentation:** [dspy.ai](https://dspy.ai/) (verified against DSPy 3.5.0), [github.com/stanfordnlp/dspy](https://github.com/stanfordnlp/dspy).

## Book 3 — AI Engineering

| | |
|---|---|
| Full title | *AI Engineering: Building Applications with Foundation Models* |
| Author | Chip Huyen |
| Publisher / year | O'Reilly Media, 2025 (first edition) |
| Official page | [oreilly.com/library/view/ai-engineering/9781098166298](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) |
| Best for | The engineer who owns the application around the model: evaluation methodology, adaptation choices, production discipline |

**What it is.** The systems view: how to evaluate AI applications (a discipline that dominates the book), and how to choose among adaptation levers — prompting, RAG, fine-tuning — with their quality, cost, latency, and maintainability trade-offs. Chapter 5's prompt-engineering treatment (zero-shot/few-shot, context efficiency, task decomposition, prompt versioning and registries) is the closest single chapter to this repository's Stage 3; Chapters 3–4's evaluation methodology is the backbone of our evaluation and dataset-design material.

**Recommended chapters by learner goal:**

| If you want to… | Read | Then practice here |
|---|---|---|
| Learn evaluation methodology properly | Ch 3–4 | [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md), [Lab 10](../labs/lab-10-evaluation-dataset-design.md) |
| Decide between prompting, RAG, and fine-tuning | Ch 5 (§ on adaptation) | [Prompt Selection decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) |
| Run prompts as production assets | Ch 5 (versioning/registries) + Ch 10 | [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md), [Lab 11 — Production Prompt Release](../labs/lab-11-production-prompt-release.md) |
| Reason about cost and latency | Ch 9 | [Prompt Selection guide's production section](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) |

**Prerequisites:** solid Stage 3 grounding; software engineering background helps for the production chapters. **Related documentation:** provider docs in [references.md](references.md).

## Book 4 — AI Engineering Interviews

| | |
|---|---|
| Full title | *AI Engineering Interviews: Over 350 AI Interview Questions and Answers* |
| Authors | Mina Ghashami, Ali Torkamani |
| Publisher / year | O'Reilly Media (listed publication 2027 — **forthcoming at this page's writing**) |
| Official page | [oreilly.com/library/view/ai-engineering-interviews/9798341623521](https://www.oreilly.com/library/view/ai-engineering-interviews/9798341623521/) |
| Best for | Interview candidates who want a structured question bank and model-answer discipline |

**What it is (from the public description).** An interview-preparation book covering questions from fundamentals through architecture, training, inference, and evaluation, with model answers and breakdowns.

**Verification status — read this before relying on it.** The book was verified to exist (publisher listing, authors' bios), but as of the 2026-12-18 audit no public chapter list exists and the publication date is in the future. We therefore use it here **only as a competency reference for interview coverage** — which topics an AI-engineering interview spans. Every question in this repository's [interview-prep annex](../interview-prep/README.md) is original: written for this curriculum, not taken from any book, and no question here is claimed to have been asked by a specific company. When the book publishes and you compare it to this annex, expect overlap in *topics* and zero overlap in *wording*.

**Practice pairing:** [interview-prep README](../interview-prep/README.md) for the full annex; [mastery assessment](../interview-prep/mastery-assessment.md) for the cumulative scored instrument; [trade-offs QA](../interview-prep/trade-offs-qa.md) for the adaptation-decision questions.

## Reading-to-practice map

The full curriculum pairing, usable as a study plan:

| Book topic | Repository lesson | Practical exercise | Evaluation task | Interview question |
|---|---|---|---|---|
| How LLMs process prompts (B1 Ch 2) | Beginners §2 | Lab 1 restructuring | Lab 1 baseline table | [fundamentals-qa](../interview-prep/fundamentals-qa.md) |
| Prompt content and assembly (B1 Ch 5–6) | Beginners §2.2, §4 | Lab 7 A/B placement | Lab 7 placement table | [patterns-qa](../interview-prep/patterns-qa.md) |
| Taming the model / output reliability (B1 Ch 7) | [Structured Outputs](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) | Lab 8 boundary testing | Lab 8 error taxonomy | [evaluation-qa](../interview-prep/evaluation-qa.md) |
| Reasoning techniques (B1, papers) | [Reasoning Patterns](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md) | Lab 1 CoT variants | self-consistency tally | [patterns-qa](../interview-prep/patterns-qa.md) |
| DSPy signatures and modules (B2 Ch 2–3) | [Automatic Prompt Optimization](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) | Lab 9 program build | Lab 9 held-out score | [optimization-qa](../interview-prep/optimization-qa.md) |
| Dataset collection and splits (B2 Ch 4) | Evaluation guide (datasets) | Lab 10 split design | Lab 10 leakage audit | [evaluation-qa](../interview-prep/evaluation-qa.md) |
| Optimizer choice (B2 Ch 6) | Optimization guide §3 | optimizer comparison table | Lab 9 before/after | [optimization-qa](../interview-prep/optimization-qa.md) |
| Coding-agent optimization (B2 Ch 11) | Optimization guide §5 | Lab 12 instruction pass | Lab 12 fail-rate delta | [optimization-qa](../interview-prep/optimization-qa.md) |
| Evaluation methodology (B3 Ch 3–4) | [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) | rubric construction | Lab 3 regression run | [evaluation-qa](../interview-prep/evaluation-qa.md) |
| Adaptation trade-offs (B3 Ch 5) | [Prompt Selection guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) | decision-table drill | capstone-03 routing decision | [trade-offs-qa](../interview-prep/trade-offs-qa.md) |
| Prompt lifecycle and registries (B3 Ch 5, 10) | [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) | spec template fill | Lab 11 release decision | [trade-offs-qa](../interview-prep/trade-offs-qa.md) |
| Production efficiency (B3 Ch 9) | Prompt Selection guide (production) | token-budget exercise | cost-per-resolution calc | [evaluation-qa](../interview-prep/evaluation-qa.md) |
| Security and misuse (OWASP, B3) | [Injection Defense](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) | Lab 4 red-team | attack log | [security-scenarios-qa](../interview-prep/security-scenarios-qa.md) |
| Interview competency span (B4) | whole curriculum | mock interviews | [mastery assessment /100](../interview-prep/mastery-assessment.md) | all banks |

## Companion repositories

Book-level and system-level topics beyond the instruction layer live in the sibling repositories of this learning ecosystem (all verified live, 2026-12-18):

| Repository | Owns |
|---|---|
| [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering) | Everything the model sees at inference time: retrieval, memory, state, security architecture |
| [AI-Engineering](https://github.com/AdilShamim8/AI-Engineering) | Building applications around foundation models: the systems view |
| [System-Design-For-AI](https://github.com/AdilShamim8/System-Design-For-AI) | System-design interviews and architecture cases for AI systems |
| [Harness-Engineering](https://github.com/AdilShamim8/Harness-Engineering) | Coding-agent harnesses and agentic infrastructure |
| This repository | The instruction layer: prompts, patterns, optimization, evaluation |
