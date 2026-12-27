# Curriculum — Prompt Engineering

This document is the authoritative map of the learning curriculum. It defines what prompt engineering means in this repository, how the content is sequenced, what each stage teaches, and the criteria for moving on. The build status of every module is tracked in [`ROADMAP.md`](ROADMAP.md).

## How to read this document

- **Stages** are ordered by dependency. Each stage lists its modules with focus, prerequisites, and outcomes.
- **Two tracks through the same material**: the *foundations track* (Stages 1–2) is for everyone; the *practitioner track* (Stages 3–5) is for people building or seriously optimizing AI-assisted workflows. Domain collections (Stage 4) can be entered after Stage 1 in any order — they are parallel, not sequential.
- **Provider neutrality**: all modules teach techniques that work across major chat models (ChatGPT, Claude, Gemini, and others). Where behavior differs across providers, the guides say so and direct you to current official documentation. Nothing here depends on a specific tool staying still.
- **Numbering convention**: existing guide filenames are stable and unlinked from numbering (see [`ROADMAP.md`](ROADMAP.md) scope decisions). The numbers below define the recommended study order.
- **Stage 6 is an annex, not a stage**: [interview preparation](./interview-prep/) can be entered at any time after Stage 1 and does not gate or depend on the practitioner track.

## Working definition

**Prompt engineering** is the discipline of designing the inputs to a language model — instructions, examples, context, and output specifications — so that the model's outputs are reliably useful, correct, and safe for a given purpose.

It is distinct from — and complementary to — these adjacent disciplines:

| Discipline | Owns | Relationship to prompt engineering |
|---|---|---|
| Prompt engineering (this repo) | Instructions, examples, constraints, output expectations | The design of what you *say* to the model |
| [Context engineering](https://github.com/AdilShamim8/Context-Engineering) | Everything the model sees at inference time — retrieval, memory, state, tools | The umbrella system in which prompts are one component |
| Fine-tuning | Changing model weights through training | An alternative when prompting cannot express the behavior; far heavier investment |
| Model / product evaluation | Measuring system quality | The feedback loop that tells you whether a prompt change helped |
| AI application engineering | Orchestration, UIs, deployment | Consumes prompt designs as production assets |

## Stage 0 — Orientation

| Module | Focus | Prerequisites |
|---|---|---|
| [Repository README](README.md) | What is here, how it is organized, quick-start examples | None |
| This curriculum | Learning sequence, stage map, mastery criteria | None |

**Outcomes:** you know what the repository contains and can choose a path through it that matches your background and goal.

## Stage 1 — Foundations

All modules in this stage are sections of [Prompt Engineering for Beginners](./AI%20Prompt%20for%20Beginners/Prompt%20Engineering%20for%20Beginners.md).

| # | Module | Focus | Prerequisites |
|---|---|---|---|
| 1.1 | Introduction (§1) | What prompt engineering is and why it matters; how to use the guide | None |
| 1.2 | Core Concepts (§2) | Prompt anatomy, how LLMs process prompts, prompting types | §1 |
| 1.3 | Fundamental Techniques (§3) | Zero-shot, few-shot, chain-of-thought, role-based prompting | §2 |
| 1.4 | Advanced Instruction Techniques (§4) | Instruction engineering, context and constraints, output formatting, iteration | §3 |
| 1.5 | Worked Examples (§5) | End-to-end walkthroughs: content, data analysis, code, problem solving | §3 |
| 1.6 | Pitfalls and Best Practices (§6) | Common mistakes, effective habits, the debugging procedure | §3 |

**Outcomes:** you can write a structured prompt (role, context, task, format, constraints), explain what each component does, recognize why a weak prompt fails, and run the systematic debugging procedure on a prompt that underperforms.

**Mastery criteria:** the Stage 1 exercises in §9 feel straightforward; you can take a vague one-line request and restructure it into a five-component prompt without looking at the template.

## Stage 2 — Responsible and Effective Use

Continues in the Beginners guide; adds your first domain application.

| # | Module | Focus | Prerequisites |
|---|---|---|---|
| 2.1 | Ethical Considerations (§7) | Responsible use, bias mitigation, privacy and security | Stage 1 |
| 2.2 | Tools and Workflows (§8) | Prompt management, testing, A/B methodology | Stage 1 |
| 2.3 | Practice Exercises (§9) | Beginner through advanced exercises and projects | Stages 1–2.2 |
| 2.4 | Reference Materials (§10) | Glossary, [templates](./templates/), checklists, further reading | — (reference) |
| 2.5 | One domain collection | Apply the fundamentals in the collection matching your work (see Stage 4 table) | Stage 1 |

**Outcomes:** you use AI assistance with an accurate mental model of its failure modes, you keep prompts as reusable assets instead of one-off text, and you have applied the fundamentals inside at least one real domain workflow.

## Stage 3 — Core Production Techniques

All modules are guides in [Advanced Prompt Engineering Techniques](./Advanced%20Prompt%20Engineering%20Techniques/), studied in the order below. The tiers build: outputs you can consume → tasks bigger than one prompt → systems that act, not just answer.

### Tier A — Make outputs usable

| # | Guide | Focus | Prerequisites |
|---|---|---|---|
| 3.1 | [Structured Outputs and Schema Prompting](./Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) | Schema-constrained, machine-parseable responses | Stage 1 |
| 3.2 | [Few-Shot Mastery and Example Selection](./Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md) | Choosing, formatting, and stress-testing examples | Stage 1 |

### Tier B — Scale to complex tasks

| # | Guide | Focus | Prerequisites |
|---|---|---|---|
| 3.3 | [Prompt Chaining and Multi-Stage Workflows](./Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md) | Decomposing tasks into reliable pipelines | 3.1 |
| 3.4 | [Long-Context and Context Management](./Advanced%20Prompt%20Engineering%20Techniques/Long-Context%20and%20Context%20Management.md) | Large documents, position effects, what to include | Stage 1 |
| 3.5 | [RAG Prompting](./Advanced%20Prompt%20Engineering%20Techniques/RAG%20Prompting.md) | Grounding answers in retrieved source material | 3.3, 3.4 |

### Tier C — Extend beyond plain text in, text out

| # | Guide | Focus | Prerequisites |
|---|---|---|---|
| 3.6 | [Tool Use and Function Calling](./Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md) | Instructing models to call APIs and external tools | 3.1 |
| 3.7 | [Agent-Oriented Prompting](./Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md) | Autonomous loops, planning, multi-agent patterns | 3.3, 3.6 |
| 3.8 | [Multimodal Prompting](./Advanced%20Prompt%20Engineering%20Techniques/Multimodal%20Prompting.md) | Images, audio, and mixed inputs | Stage 1 |

### Tier D — Trust and reliability

| # | Guide | Focus | Prerequisites |
|---|---|---|---|
| 3.9 | [Hallucination Reduction and Source Verification](./Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md) | Techniques that measurably reduce fabrication | Stage 1 |
| 3.10 | [Prompt Evaluation and Testing](./Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) | Test sets, rubrics, regression discipline | 3.1 |
| 3.11 | [Prompt Injection Defense](./Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) | Threat model and layered mitigations | Stage 1 |

### Tier E — Operate and maintain

| # | Guide | Focus | Prerequisites |
|---|---|---|---|
| 3.12 | [Meta-Prompting and Prompt Optimization](./Advanced%20Prompt%20Engineering%20Techniques/Meta-Prompting%20and%20Prompt%20Optimization.md) | Using AI to design, critique, and improve prompts | Stage 2 |
| 3.13 | [Prompt Versioning and Maintenance](./Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) | Prompts as versioned production assets | 3.10 |
| 3.14 | [Automatic Prompt Optimization with DSPy](./Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md) | Measured, programmatic prompt optimization | 3.10, 3.12 |
| 3.15 | [Reasoning Patterns and Verification](./Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md) | Step-back, least-to-most, self-consistency, PAL — with verification | Stage 1, 3.2 |
| 3.16 | [Prompt Selection Decision Guide](./Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) | Choosing interventions: prompt → examples → RAG → tools → optimization → fine-tuning | 3.10, 3.14 |

**Outcomes:** you can select the right technique for a task (and articulate why), produce schema-valid outputs a program can consume, decompose a complex task into a chain, ground answers in supplied sources, and explain both the value and the limits of each technique — including which problems belong to architecture, not prompting.

**Mastery criteria:** given an unfamiliar task, you can classify it (extraction? generation? reasoning? multi-step?) and propose a technique combination with a fallback plan, before writing any prompt.

## Stage 4 — Domain Specialization

The audience collections apply the full technique set inside specific professional contexts. Enter after Stage 1 (fundamentals are assumed); each is self-contained.

| Collection | Best for | Companion advanced guides |
|---|---|---|
| [Business](./AI%20Prompt%20for%20Business/) | Strategy, operations, finance, leadership | Chaining (3.3), Evaluation (3.10) |
| [Data Science & ML](./AI%20Prompt%20for%20Data%20Scientists%20%26%20ML%20Engineers/) | Analysis, modeling, code quality | Structured Outputs (3.1), Evaluation (3.10) |
| [Researchers](./AI%20Prompts%20For%20Researchers/) | Literature review, methodology, academic writing | RAG (3.5), Hallucination Reduction (3.9) |
| [Students](./AI%20Prompts%20For%20Students/) | Study skills, writing, integrity | Long-Context (3.4) |
| [Teachers](./AI%20Prompts%20For%20Teachers/) | Instruction design, assessment, accessibility | Few-Shot (3.2) |
| [HR](./AI%20Prompts%20for%20Human%20Resources%20%28HR%29/) | Compliance-aware people processes | Injection Defense (3.11), Structured Outputs (3.1) |
| [Marketing & Communications](./AI%20Prompts%20for%20Marketing%20%26%20Communications/) | Campaigns, content, claims verification | Hallucination Reduction (3.9), Chaining (3.3) |

**Outcomes:** domain collections are reference material more than sequence — the outcome is fluency in the collection's workflows, with prompts adapted to its constraints (compliance in HR, citation integrity in research, claims verification in marketing).

## Stage 5 — Guided Practice (labs)

Hands-on labs in [`labs/`](labs/) turn the curriculum into demonstrated skill. Each lab states its curriculum prerequisites, works with any major chat model, and ends with self-assessment criteria.

| # | Lab | Practices | Prerequisites |
|---|---|---|---|
| 5.1 | [Prompt Anatomy and Baselines](./labs/lab-01-prompt-anatomy-and-baselines.md) | Structuring a vague request; measuring the improvement | Stage 1 |
| 5.2 | [Few-Shot and Structured Outputs](./labs/lab-02-few-shot-and-structured-outputs.md) | Example selection; schema-constrained extraction | 3.1, 3.2 |
| 5.3 | [Evaluation and Regression Testing](./labs/lab-03-evaluation-and-regression-testing.md) | Test sets, rubrics, iteration with measurement | 3.10 |
| 5.4 | [Injection Red-Teaming Your Own Prompts](./labs/lab-04-injection-red-teaming.md) | Attack taxonomy, prompt vs. architecture defenses, attack logs | 3.11 |
| 5.5 | [Chain Design and Verification](./labs/lab-05-chain-design-and-verification.md) | Stage schemas, verification gates, error propagation | 3.3, 5.2 |
| 5.6 | [Capstone: Domain Extraction Chain](./labs/capstone-01-domain-extraction-chain.md) | Two-to-three-week project combining Labs 1–5 | 5.1–5.5 |
| 5.7 | [Long-Context Position Effects](./labs/lab-06-long-context-position-effects.md) | Measuring lost-in-the-middle; placement redesign | 3.4, 5.3 |
| 5.8 | [Capstone: Brand-Voice Content Pipeline](./labs/capstone-02-brand-voice-content-pipeline.md) | Two-to-three-week creative-track project combining Labs 1–5 | 5.1–5.5 |
| 5.9 | [Prompt Assembly](./labs/lab-07-prompt-assembly.md) | Component placement A/B; context budgeting | 3.4, 5.7 |
| 5.10 | [Classification Reliability](./labs/lab-08-classification-reliability.md) | Class boundaries; sensitivity; abstention design | 3.1, 5.3 |
| 5.11 | [Evaluation Dataset Design](./labs/lab-10-evaluation-dataset-design.md) | Splits, leakage, drift, dataset cards | 3.10, 5.3 |
| 5.12 | [DSPy Optimization](./labs/lab-09-dspy-optimization.md) | Manual baseline vs. optimized program; sealed test | 3.14, 5.11 |
| 5.13 | [Production Prompt Release](./labs/lab-11-production-prompt-release.md) | Regression gates; rollback decisions; monitoring | 3.13, 5.11 |
| 5.14 | [Coding-Agent Instruction Optimization](./labs/lab-12-coding-agent-instruction-optimization.md) | Frozen task sets; first-run pass rates; instruction diffs | 3.14, 5.3 |
| 5.15 | [Capstone: Evaluation-Driven Support System](./labs/capstone-03-evaluation-driven-support-system.md) | Two-to-three-week production-track project: pipeline, safety suite, optimization, release | 5.3, 5.10–5.13 |
| 5.16 | [SDK Prompt Lifecycle](./labs/lab-13-sdk-prompt-lifecycle.md) | The full lifecycle executed with the SDK: register → evaluate → optimize → rollback (offline, deterministic) | 5.3, 5.13 |

**Outcomes:** you have artifacts (baseline comparisons, a working few-shot extractor, a scored test set, an attack log, a gated chain spec, and — via either capstone — a documented end-to-end project, extraction or creative track) that demonstrate the skills, not just familiarity with the reading.

## Stage 6 — Interview Preparation (annex)

An optional annex, not a sequential stage: it converts the rest of the curriculum into interview readiness, for both candidates and interviewers. Enter after Stage 1 (the definitional banks assume the fundamentals); the design cases and mock interviews assume Stage 3.

| File | Drills | Prerequisites |
|---|---|---|
| [Interview prep overview](./interview-prep/) | How the annex works; the question format | Stage 1 |
| [Definitions Q&A](./interview-prep/definitions-qa.md) | Core terms, compare-and-contrast, misconceptions | Stage 1 |
| [Fundamentals Q&A](./interview-prep/fundamentals-qa.md) | Anatomy, debugging procedure, mistakes, cost literacy | Stage 1 |
| [Patterns Q&A](./interview-prep/patterns-qa.md) | Example patterns, reasoning strategies, framing | Stage 3 |
| [Scenario Debugging Q&A](./interview-prep/scenario-debugging-qa.md) | Behavioral scenarios and production incidents | Stages 1–3 |
| [System Design Cases](./interview-prep/system-design-cases.md) | Five design cases with follow-ups and a rubric | Stage 3 |
| [Security Scenarios Q&A](./interview-prep/security-scenarios-qa.md) | Threat models, defense layers, incident response | 3.11 |
| [Evaluation Q&A](./interview-prep/evaluation-qa.md) | Golden sets, rubrics, metrics, judges, regressions | 3.10 |
| [Optimization Q&A](./interview-prep/optimization-qa.md) | DSPy optimizers, dataset splits, lifecycle, coding-agent instructions | 3.14, 3.13 |
| [Trade-offs Q&A](./interview-prep/trade-offs-qa.md) | Decision procedures for the classic trade-offs | Stage 3 |
| [Paper Literacy Q&A](./interview-prep/paper-literacy-qa.md) | What each foundational paper established | Stage 3 |
| [Provider Cheatsheet](./interview-prep/provider-cheatsheet.md) | Concept-level provider differences (dated) | Stage 3 |
| [Coding-Lite Challenges](./interview-prep/coding-lite-challenges.md) | Schemas, tool loops, retries, verification | 3.1, 3.6 |
| [Stakeholder Communication Q&A](./interview-prep/stakeholder-communication-qa.md) | Executive explanations, expectation setting | Stage 2 |
| [Mock Interview Scripts](./interview-prep/mock-interview-script.md) | Three timed, leveled mocks with scoring | The banks above |
| [Interviewer Kit](./interview-prep/interviewer-kit.md) | Hiring-side questions, rubric, scorecard | The banks above |
| [Quick Revision Cheatsheet](./interview-prep/quick-revision-cheatsheet.md) | The day-before compressed review | All of the above |
| [Study Plan](./interview-prep/study-plan.md) | Four-week and one-week preparation schedules with self-diagnosis | Annex |
| [Glossary Quiz](./interview-prep/glossary-quiz.md) | Self-test on the repository's ground-truth terminology | Annex |
| [Rapid-Fire Drills](./interview-prep/rapid-fire-drills.md) | 30-second answer drills: definitions, scenarios, traps | Annex |
| [Mastery Assessment](./interview-prep/mastery-assessment.md) | Cumulative scored instrument (/100) with diagnostic routing | The banks above |
| [Portfolio and Take-Home](./interview-prep/portfolio-and-takehome.md) | Take-home method, lab artifacts as portfolio | Stage 5 |

**Outcomes:** you can deliver the definitional answers in under 30 seconds each, work a scenario with diagnosis-first structure under time pressure, and — on the interviewer's side — run a bias-resistant selection process with a fixed rubric.

## Time expectations

Honest ranges for a working professional, reading actively and doing exercises:

| Stage | Reading | With exercises |
|---|---|---|
| 1–2 | 4–6 hours | 10–15 hours |
| 3 | 7–9 hours | 18–28 hours (three guides added by the book-integration pass) |
| 4 (one collection) | 2–4 hours | 5–8 hours |
| 5 (all 12 labs) | — | 16–24 hours (Labs 7–12 added by the book-integration pass) |
| 6 (annex, weeks out) | 6–8 hours | 15–20 hours incl. one mock per level |

## What this curriculum deliberately does not cover

- **System building**: retrieval pipelines, memory, agent infrastructure → the [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering) repository.
- **Model training and fine-tuning**: weight-level adaptation is out of scope; this repo covers the instruction layer.
- **Provider API specifics**: taught as concepts with verify-against-current-docs notes, because API details change faster than curriculum.
