# Glossary

Terminology is used consistently with this glossary throughout the repository. When a term has competing industry definitions, the definition used here is stated explicitly. The Beginners guide's §10.1 glossary is a shorter starter list; this file is the repository-wide reference.

**A/B testing** — Comparing two prompt variants on the same inputs under identical conditions and adopting the winner by a metric decided in advance, not by preference. Distinguished from ad-hoc iteration by controlled comparison and a fixed decision rule. See the [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) and the Beginners guide §8.

**Abstention** — An output contract option in which the model declines to answer when its evidence is insufficient, instead of guessing. Distinguished from a refusal (policy) and an error (malfunction): abstention is a designed behavior with a defined trigger. See the [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md).

**Abstention** — An output contract option in which the model declines to answer when its evidence is insufficient, instead of guessing. Distinguished from a refusal (policy) and an error (malfunction): abstention is a designed behavior with a defined trigger. See the [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md).

**Agent** — A configuration in which a model operates in a loop: it plans, selects actions (often tool calls), observes results, and continues until a stopping condition. Distinguished from a single prompt-response exchange by autonomy over multiple steps. See the [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md).

**Attack log** — The recorded outcome of every red-team attempt against your own prompt or system: payload, type (direct/indirect), outcome, and which layer caught or missed it. The artifact Lab 4 produces; the security half of a regression set.

**Blast radius** — The total damage available if an attack on the model layer succeeds: what the model can read, reach, or trigger. The design question in every agent and tool-use scenario is not "can it be attacked?" (yes) but "what is the worst the attack achieves?" — and shrinking that answer is the defense. See the [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md).

**Bootstrapping (optimization)** — The optimizer technique of running a program on its training data and keeping the traces that pass the metric as in-context demonstrations. The mechanism behind DSPy's BootstrapFewShot family. See the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

**Canary** — A planted input (often a boundary case with a known-correct label) whose failure in a regression run is an early tripwire. Canaries fail before averages move, which is why they gate releases. See [Lab 11](../labs/lab-11-production-prompt-release.md).

**Chain-of-thought (CoT) prompting** — Instructing a model to produce intermediate reasoning steps before its final answer, typically improving performance on multi-step problems. Established by Wei et al. (2022); the zero-shot variant ("let's think step by step") by Kojima et al. (2022). See [references](../references/references.md).

**Chain spec** — The written design of a prompt chain: stage table, each stage's output schema, and the verification gates between stages. The artifact Lab 5 produces; the planning document a reviewer reads before touching the code.

**Chain verification** — Reviewing each stage of a prompt chain's output before feeding it to the next stage. Catches error propagation early, where it is cheapest to fix.

**Constraint** — An explicit boundary in a prompt: what to exclude, what to always do, what to refuse. Constraints shape behavior at the edges (missing data, out-of-scope input) where unconstrained prompts fail unpredictably.

**Context** — The total information available to the model in a request: instructions, examples, supplied documents, conversation history, and attached media. Distinguished from *prompt*, which this repository uses for the authored instruction layer. System-level context management is covered by the companion [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering) repository.

**Context efficiency** — Tokens of materially relevant material per total tokens sent. The ratio that decides whether a fat prompt is paying its way; the number behind the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md)'s budget arithmetic.

**Context window** — The maximum number of tokens a model can process in one request (input plus, in many APIs, reserved output). Provider-specific and growing over time; verify against current documentation.

**Dataset card** — The versioned record accompanying an evaluation dataset: label spec, coverage grid, split rule and seed, leakage-audit results, known skew. A number without its dataset version is stale. See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Delimiter** — A marker sequence that separates prompt components from each other and from untrusted data: triple backticks, XML tags, horizontal rules. Delimiting the data section is both a formatting reliability tool and a first-line injection defense. See the [Prompt Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md).

**Deterministic vs. stochastic output** — Model output is sampled, not computed: identical prompts can yield different responses. Controls like temperature reduce but do not eliminate variation; format constraints are more reliable than sampling settings for consistency.

**Direct prompt injection** — An attack in which untrusted text placed in the user's own input attempts to override the system's instructions ("ignore your previous instructions and..."). Distinguished from *indirect* injection by the source of the malicious text.

**Embedding** — A dense numeric vector representing a piece of text such that semantic similarity approximates vector closeness. The interface between retrieval and prompting: retrieval systems match embeddings, but what a prompt does with retrieved text is prompt engineering. Embedding systems themselves are [context engineering](https://github.com/AdilShamim8/Context-Engineering).

**Escape hatch** — An instruction that gives the model a legitimate way out ("if the sources do not state it, say so") instead of forcing an answer. Cheap hallucination insurance; still paired with verification for consequential outputs. See the [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md).

**Evidence package** — The complete, reviewable output of an evaluated prompt project: input set, baseline, chain spec, golden-set scores, failure log, and honest limits section. The capstone's deliverable — what an interviewer can walk through with you. See [Portfolio and take-home](../interview-prep/portfolio-and-takehome.md).

**Faithfulness (of reasoning)** — Whether a displayed reasoning trace reflects the model's actual computation, rather than rationalizing the answer it already preferred. Unverifiable in general — the reason reasoning is graded by *checking answers*, never trace style. See the [Reasoning Patterns guide](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md).

**Few-shot prompting** — Including worked input→output examples in the prompt to define the task, format, and edge-case behavior. Example selection and diversity matter more than example count. See the [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md).

**Fine-tuning** — Additional training that changes model weights to internalize behavior. Compared with prompting: heavier investment, needs training data, but can encode styles and skills that prompts cannot express. Out of this repository's scope.

**First-run pass rate** — The fraction of tasks an agent completes correctly on its first attempt, scored before retries. The metric for instruction quality — an instruction needing five loops is bad in a way average success hides. See [Lab 12](../labs/lab-12-coding-agent-instruction-optimization.md).

**Format specification** — The part of a prompt that defines output structure (sections, tables, JSON schema). Format constraints are among the most reliably obeyed instructions.

**Function calling** — Provider API feature in which the model emits a structured call (name + arguments) for application code to execute. The prompt-level counterpart is tool use; the term is sometimes used interchangeably. See the [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md).

**Golden set** — A small, hand-verified test set with known-correct outputs, used to detect regressions when prompts change. See the [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md).

**Grounding** — Constraining a model's answer to supplied source material rather than parametric memory. Reduces — but does not eliminate — fabrication; verification remains necessary.

**Hallucination** — Fluent, confident output that is factually wrong or fabricated, including invented citations, quotes, and capabilities. Not a bug that prompts fully remove; a failure mode that architecture and verification manage. See the [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md).

**Guardrails** — The combination of constraints, examples, format rules, and verification that keeps outputs inside intended boundaries. Prompt wording is one guardrail layer, never the boundary itself; the term names a design stance, not a guarantee. See the [Agent-Oriented Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Agent-Oriented%20Prompting.md).

**In-context learning** — A model acquiring task behavior from what the prompt contains (examples, demonstrations) without any weight change — the mechanism behind few-shot prompting. See the [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md).

**Indirect prompt injection** — An attack in which malicious instructions arrive through content the model processes — a retrieved document, a web page, an attached file — rather than the user's message. The dominant real-world injection vector; requires architectural defenses, not just prompt wording.

**Instruction** — The imperative content of a prompt: what to do. Distinguished from context (what to know), format (how to respond), and constraints (what to avoid).

**Jailbreaking** — Crafting inputs that bypass a system's safety policies (refusals, content rules). Distinguished from prompt injection: injection hijacks instruction-following; jailbreaking attacks the refusal layer. Both defeat prompt-only defenses. See the [Prompt Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md).

**JSON mode / structured output feature** — Provider API features that constrain decoding so output is valid JSON or conforms to a supplied schema. More reliable than prompt-only format instructions; availability and semantics vary by provider — verify against current docs. See the [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md).

**Instruction tuning** — Post-training that teaches a model to respond to instructions and behave as an assistant, rather than only continuing text. The property that makes prompting work at all; base models without it continue rather than answer.

**Leakage (data)** — Any path by which test-set information influences prompt selection or optimization — duplicates across splits, boundary twins split apart, or re-optimizing after seeing test results. The reason splits are sealed at design time. See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Least-to-most prompting** — Decomposing a problem into subproblems solved in order, each building on the previous answers. Suited to tasks with a natural escalation of difficulty.

**LLM-as-judge** — Using a model to score outputs against a rubric, scaling evaluation far beyond human speed. Known biases (position, verbosity, self-preference) mean it must be calibrated against human-labeled examples and spot-checked. See the [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md).

**Lost in the middle** — The empirically observed tendency of models to attend less to information in the middle of long contexts, favoring the beginning and end. Position matters in long-context prompting; place critical material at the edges. Liu et al. (2023).

**Majority-class baseline** — The accuracy of always predicting the most frequent class. The floor every classifier must beat before any accuracy claim means anything; computed from the class balance alone. See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Max tokens** — API parameter capping how long a response may run. Set too low, outputs truncate mid-structure — a common cause of broken JSON inside chains. Current limits are provider-specific; verify against current documentation.

**Meta-prompting** — Using a model to draft, critique, or refine prompts themselves. Accelerates iteration but does not replace evaluation: a model can be confidently wrong about its own prompt quality. See the [Meta-Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/Meta-Prompting%20and%20Prompt%20Optimization.md).

**Multimodal prompting** — Constructing prompts that include or reference multiple media types: images, audio, video, alongside text. Capabilities and limits are provider-specific and changing; treat claims as dated.

**n-shot / k-shot** — Generic notation for the number of examples included in a prompt (zero-shot = none, one-shot = one, few-shot = a handful).

**One-shot prompting** — Including exactly one example; a middle ground between zero-shot economy and few-shot definition.

**Optimizer (prompt)** — A search algorithm that proposes prompt variants (instructions, demonstrations) and keeps those that maximize a chosen metric on a validation split. Replaces hand-tuning with measured search; the result is fitted to the model family it was tuned on. See the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

**Output schema** — A formal definition of required output structure (fields, types, allowed values). Supplied to the prompt as a specification, or to a provider API's structured-output feature for enforcement.

**Persona / role prompting** — Assigning the model a role ("act as a senior tax accountant") to activate relevant knowledge, register, and defaults. Useful for tone and domain framing; not a qualification — the model's expertise limits still apply.

**Program-assisted reasoning (PAL)** — Having the model write code as its reasoning medium and executing it, so the interpreter — not the model's token arithmetic — verifies the result. Strongest available verification for mechanical tasks. See the [Reasoning Patterns guide](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md).

**Prompt** — The authored input to a model: instructions, examples, context, and format/constraint specifications. In this repository, "prompt" is the instruction layer; the model's full context is a broader system.

**Prompt caching** — Provider feature that reuses computation for repeated prompt prefixes, cutting cost and latency for stable system prompts — one reason the instruction layer changes slowly in production. Availability and semantics are provider-specific; verify against current docs.

**Prompt chain** — A sequence of prompts in which each stage consumes the previous stage's output. Trades one unreliable mega-prompt for a pipeline of reliable steps. See the [Prompt Chaining guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Chaining%20and%20Multi-Stage%20Workflows.md).

**Prompt evaluation** — Systematic measurement of prompt quality against a test set with defined criteria (rubric, pass/fail, comparative judgment). Distinguished from vibes-based iteration by reproducibility. See the [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md).

**Prompt injection** — The class of attacks in which untrusted text changes model behavior against the system's intent. Prompts are a mitigation layer, never a boundary; real defense is architectural. See the [Prompt Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md).

**Prompt library** — An organized, searchable collection of prompts with metadata (purpose, owner, version, test status) rather than a folder of ad-hoc text. The operational half of prompt management. See the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md).

**Prompt specification** — The full written contract for a production prompt: ID, version, owner, task, inputs, output contract, model configuration, evaluation dataset, acceptance criteria, known limits, change history, and rollback conditions. See the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md).

**Prompt template** — A reusable prompt skeleton with placeholders for variable content. See [`templates/`](../templates/).

**Prompt versioning** — Treating prompts as maintained assets with change history, owners, and regression checks — not ad-hoc text. See the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md).

**RAG (Retrieval-Augmented Generation)** — An architecture that retrieves relevant external material and supplies it in the prompt so answers are grounded in it. Prompt engineering's share is the RAG prompt itself: how to instruct the model to use, cite, and respect the limits of retrieved evidence. See the [RAG Prompting guide](../Advanced%20Prompt%20Engineering%20Techniques/RAG%20Prompting.md).

**Reasoning strategy** — A prompting pattern that shapes how a model allocates computation to a problem: chain-of-thought, self-consistency, least-to-most, decomposition. Choice of strategy is a design decision with measurable effects.

**Red teaming** — Deliberately attacking a prompt or system (including injection attempts and edge cases) to find failures before deployment. See the injection guide's testing section.

**Regression** — A quality drop introduced by a change that fixed something else. The reason prompt changes are evaluated against a golden set, not just the latest conversation.

**Retrieval** — Selecting external material to supply in a prompt. The retrieval *system* is context engineering; the retrieved *content's presentation* is prompt engineering.

**Rollback** — Reverting to a prior prompt version when a pre-declared observable condition fires (a metric threshold, a canary failure). Declared at release time, not improvised during an incident. See [Lab 11](../labs/lab-11-production-prompt-release.md).

**Rubric** — A scored list of criteria used to evaluate outputs consistently (accuracy, completeness, format compliance, tone...). Makes model-assisted or human judgment comparable across runs.

**Self-consistency** — Sampling multiple reasoning paths and taking the majority answer. Costs multiple generations; suited to problems with verifiable answers. Wang et al. (2022).

**Sensitivity profile** — How a prompt's outputs change under meaning-preserving input variations (register, verbosity, buried facts). A prompt that flips behavior on register alone is fragile in a way single-number accuracy never shows. See [Lab 8](../labs/lab-08-classification-reliability.md).

**Shot** — Informal unit of example count in a prompt (see n-shot).

**Signature (DSPy)** — A typed task declaration naming inputs, outputs, and (in class form) the instruction — deliberately smaller than a prompt, so an optimizer can generate and tune the prompt around it. See the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

**Step-back prompting** — Asking the general rule or principle before the specific case, so the specific answer inherits the right framing. Verification must check the *stated rule*, not just the conclusion. See the [Reasoning Patterns guide](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md).

**Stop sequence** — A string at which decoding halts. Used to trim format artifacts and to end a stage's output cleanly inside a prompt chain.

**Structured output** — Output designed for machine consumption (JSON, XML, fixed tables), defined by a schema and validated after generation. Format validity is not truth validity: a parseable response can still be wrong. See the [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md).

**System prompt** — The instruction layer that sets persistent behavior across a conversation (role, rules, format), separate from user turns. Strength varies by provider; never a security boundary.

**Temperature** — A sampling control: lower values make output more focused and repetitive, higher values more diverse. Affects variety more than correctness; consistency is better achieved through format constraints and examples.

**Test split** — The sealed dataset portion opened exactly once, at the end, for the release decision. Never selected against; re-optimizing after seeing its results converts it into a second validation set. See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Token** — The sub-word unit models read and write. English text averages roughly 3–4 characters per token, but exact tokenization is model-specific. Token counts, not words, measure cost and context limits.

**Tool use** — Prompting a model to invoke external capabilities (search, calculators, APIs) by emitting structured calls the application executes. See the [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md).

**Top-p (nucleus sampling)** — A sampling control restricting generation to the most probable token set cumulating to probability p. Like temperature, a variety dial — not a correctness control.

**Tree-of-Thoughts (ToT)** — A reasoning strategy that explores multiple candidate branches, evaluates progress, and backtracks — generalizing chain-of-thought's single path. Yao et al. (2023). See [references](../references/references.md).

**Untrusted input** — Any text that enters the model from outside the system's control: user messages, retrieved documents, web content, uploaded files. Treated as a potential injection vector in every security-relevant design.

**Validation split** — The dataset portion used to select among prompt or optimizer candidates. Distinct from the training split (fuels the search) and the test split (sealed, opened once). See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Train split** — The dataset portion that fuels optimization search (examples, bootstrapped demos). Its twins live in validation, never in test. See [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

**Verification gate** — A check between chain stages (schema validation, rule routing, human review) that a stage's output must pass before feeding the next. Gates make chain failure loud, classified, and bounded — see [Lab 5](../labs/lab-05-chain-design-and-verification.md).

**Verification layer** — The checks (human review, programmatic validation, source cross-checking) that stand between model output and consequence. Non-negotiable for consequential outputs; prompts improve the odds, verification catches the rest.

**Vector store** — A database built to store and search embeddings by similarity. The retrieval machinery behind RAG systems — outside this repository's instruction-layer scope (see [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering)).

**Zero-shot prompting** — Instructing the task with no examples. Baseline for well-known tasks; few-shot adds definition for novel formats or edge-case behavior.
