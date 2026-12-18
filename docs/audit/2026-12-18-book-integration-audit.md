# Book-Integration Audit and Gap Analysis — 2026-12-18

A mission-grade audit performed before the book-integration upgrade: current checkout inspected end to end, public-facing counts verified against the tree, all four reference books and their primary sources verified externally, and every competency the mission lists mapped against existing files. This document records the baseline, the gap table, and the execution decisions; individual commits carry the implementation.

## Baseline

| Item | Value |
|---|---|
| Repository | https://github.com/AdilShamim8/Prompt-Engineering |
| Branch | `main` (the account's default; per the owner's standing instruction, commits land on main one at a time, each validated before push) |
| Baseline commit | `0a97312` (#400, 2026-12-02) |
| Validation at baseline | `python scripts/validate.py` — all five checks pass (LINKS, H1, INDEX, COVERAGE, ANCHORS) |
| Open PRs / issues | 0 / 0 (checked via GitHub API — no conflicting or duplicate work) |
| Working tree | clean; local == origin/main |

## Inventory verification (claims vs. checkout)

| Claimed | Verified in tree | Status |
|---|---|---|
| 13 advanced guides | 13 guides + README in `Advanced Prompt Engineering Techniques/` | Matches |
| 7 domain collections | 7 collections, 53 prompt files + 7 READMEs | Matches |
| Labs | 6 labs + 2 capstones (extraction, creative) | Matches |
| Interview annex | 20 files + README | Matches |
| Glossary | 68 terms | Matches (pattern count re-verified) |
| 100+ Markdown files | 116 `.md` files | Matches |
| CI | `.github/workflows/validate.yml`, green on every run since #384 | Matches |

## Gap analysis by competency

Classification key: **Covered** / **Improve** (covered but needs improvement) / **Missing** / **Inaccurate** / **Out of scope** / **Unverified**. Depth is judged against what a learner needs to *do* the competency, not merely read about it.

| Competency | Source | Existing file | Current depth | Gap class | Action | Priority | Validation evidence |
|---|---|---|---|---|---|---|---|
| LLM foundations (tokenization, autoregressive generation, sampling, context windows) | Book 1 Ch 2 | Beginners §2.3 | Present, with unsupported claims | Inaccurate (4 spots) | Correct §2.3; deepen with first-principles subsection | High | §2.3 lines: "Order Matters… stronger influence", "typically 4,000–128,000", "Coherence Checking" as a guaranteed pipeline step, "22%" accuracy statistic (§2.1) with no verifiable source |
| Instruction-tuned vs. base models; chat message roles | Book 1 Ch 3 | Beginners §2 | Roles not taught | Missing | Add subsection under Core Concepts | High | No section matches "message roles" (grep across guide) |
| Fluent ≠ correct; hallucination causes | Book 1 Ch 2 | Beginners §7, Hallucination guide | Good | Covered | Cross-link only | Low | Hallucination guide covers causes; Beginners links it |
| Prompt architecture (goal, context ordering, output contracts, missing-info behavior) | Book 1 Ch 5–6 | Beginners §2.2, §4 | Intermediate | Improve | Add the six-stage worked-example sequence (vague → baseline → structured → alternatives → criteria → diagnosis) | High | §5 has worked examples but not the predict/diagnose sequence; no "missing-information behavior" content |
| Context budgeting | Book 1 Ch 6 | Long-Context guide | Partial | Improve | Add budgeting table + placement guidance to Long-Context guide | Medium | Guide covers what to include; no explicit budget arithmetic |
| Output reliability (abstention, ambiguity, bounded retries, fallbacks) | Book 1 Ch 7 | Structured Outputs guide | Schema covered; abstention/retry/fallback thin | Improve | Extend guide + Beginners note | High | Guide's fallback section is one paragraph; no abstention policy content |
| Conversational workflows, task decomposition | Book 1 Ch 8–9 | Chaining, Agent guides | Good | Covered | None | Low | Both guides + Lab 5 |
| DSPy signatures, modules, programs | Book 2 Ch 2–3 | None | Absent | Missing | New advanced guide | High | grep "DSPy" → zero content hits |
| Optimizer landscape (LabeledFewShot → GEPA), when-to-use | Book 2 Ch 6 | Meta-Prompting guide | Manual/model-assisted only | Missing | Same new guide, optimizer section | High | Meta-Prompting guide's optimization is by prompting, not programmatic |
| Original optimization experiment (train/val/test, metric, error analysis) | Book 2 Ch 3–5 | None | Absent | Missing | New guide section + Lab (isolated, dependency-documented) | High | No labeled-dataset experiment exists anywhere |
| Evaluation datasets: splits, leakage, metric choice | Book 2 Ch 4, Book 3 Ch 3–4 | Evaluation guide, Lab 3 | Manual depth good; splits/leakage implicit | Improve | Extend evaluation guide; new dataset-design lab | High | Guide never names train/validation/test leakage explicitly |
| Judge calibration | Book 3 Ch 4 | Evaluation guide | Present | Covered | Minor extension | Low | "LLM-as-Judge: Use With Eyes Open" section |
| Prompt lifecycle (requirements → rollback) | Book 3 Ch 5 | Versioning guide | Versioning + regression present; requirements/monitoring/rollback thin | Improve | Extend versioning guide with full lifecycle + spec template | High | Guide covers versioning and change control; no spec document or rollback drill |
| Decision framework (prompt vs. examples vs. RAG vs. fine-tuning) | Book 3 Ch 5 | interview-prep/trade-offs-qa.md | Interview-only | Missing (as a guide) | New decision guide | High | The competency is tested but never taught |
| Production efficiency (token cost, latency, routing, regressions after model change) | Book 3 Ch 9 | Scattered mentions | Thin | Improve | New production section in decision guide | Medium | No file owns this competency |
| Defensive prompting (injection, least privilege, tool-input validation) | OWASP, Book 3 | Injection guide, Lab 4 | Good | Covered (extend) | Add security regression exercise | Medium | Guide + lab solid; no regression-test exercise for security |
| Reasoning patterns (step-back, least-to-most, self-consistency, PAL) | Papers in references.md | Beginners §3 (CoT only) | Papers cited, never taught | Missing | New reasoning-patterns guide | High | references.md lists Wang/Zhou et al.; no guide teaches them |
| Multimodal prompting | Book 1 | Multimodal guide | Good | Covered | None | Low | — |
| Lab: prompt assembly (placement A/B) | Mission | None | Absent | Missing | New lab | Medium | — |
| Lab: classification reliability (sensitivity, boundary failures) | Mission | None | Absent | Missing | New lab | Medium | — |
| Lab: DSPy optimization vs. manual baseline | Book 2 | None | Absent | Missing | New lab (isolated env) | High | — |
| Lab: evaluation dataset design | Book 2 Ch 4 | None | Absent | Missing | New lab | High | — |
| Lab: production prompt release (regression + rollback decision) | Book 3 | None | Absent | Missing | New lab | Medium | — |
| Lab: coding-agent instruction optimization | Book 2 Ch 11 | None | Absent | Missing | New lab | Medium | — |
| Capstone: evaluation-driven customer support system | Book 2 Ch 9–10 | capstone-01 (extraction), capstone-02 (creative) | Different scope | Missing | New capstone-03 | High | Neither capstone owns the support-triage + optimization + release-decision arc |
| Interview: DSPy/optimization/evaluation-depth questions | Book 4 | evaluation-qa, trade-offs-qa | No DSPy questions | Missing | New question bank + scenario bank | High | grep "DSPy" in interview-prep/ → zero |
| Interview: cumulative mastery assessment (scored /100) | Book 4 | study-plan, mocks | Absent | Missing | New mastery assessment file | Medium | No scored cumulative instrument exists |
| Book reading guides + reading-to-practice map | Mission | references.md | Books absent entirely | Missing | New books file + map; update references.md | High | references.md has zero book entries |
| Companion repo links (4) | Mission | references.md | Lists 1 of 4 | Improve | Add the 3 verified companions | Medium | AI-Engineering, System-Design-For-AI, Harness-Engineering all verified live via API today |
| Three learning pathways in README | Mission | README.md | Single path table | Improve | Add beginner / engineer / interview pathways | Medium | README has one "Learning Path" table |
| Glossary: DSPy + reasoning + lifecycle terms | — | 68 terms | Absent | Missing | Add as introduced (policy) | Medium | e.g. signature, optimizer, bootstrapping, step-back, self-consistency, prompt spec |

**Deliberately out of scope** (unchanged scope decisions): retrieval pipelines, memory, agent infrastructure (companion repos); PDF regeneration; provider-specific APIs beyond dated notes; mandatory paid dependencies. The DSPy experiment is taught with an isolated, optional environment — the repository's dependency-free core is preserved.

## Book verification record

All four books and the supporting sources were verified externally on 2026-12-18 (O'Reilly pages are bot-blocked from this environment; verification used Amazon, OpenLibrary, and the authors' own public repositories):

| Book | Verified metadata | Access status |
|---|---|---|
| *Prompt Engineering for LLMs: The Art and Science of Building Large Language Model-Based Applications* — Berryman & Ziegler | O'Reilly, Dec 2024; ebook ISBN 9781098156145 matches the catalog URL; public TOC available (Parts I–III, Ch 1–11) | TOC verified via public sources; chapters read: none (subscription content not redistributed; cited as further reading only) |
| *Context Engineering with DSPy: Self-Optimizing Prompt Pipelines for Building Reliable AI Agents* — Mike Taylor | O'Reilly, Nov 2026; chapter titles verified via the author's official companion repo | Same policy; the framework it teaches (DSPy 3.5.0) is documented at dspy.ai and verified against the stanfordnlp/dspy repo |
| *AI Engineering: Building Applications with Foundation Models* — Chip Huyen | O'Reilly, Jan 2025; TOC from the author's public aie-book repo | Same policy |
| *AI Engineering Interviews* — Ghashami & Torkamani | O'Reilly, listed Jan 2027 (forthcoming at audit date); no public TOC | **Unverified chapter structure** — used only as a competency reference from the public description; all interview questions written here are original and not sourced from any book |

Supporting sources verified live: dspy.ai (DSPy 3.5.0), github.com/stanfordnlp/dspy, platform.openai.com/docs (bot-blocked here; identity confirmed via official mirrors), docs.anthropic.com (now redirects to platform.claude.com/docs — citing canonical destination), ai.google.dev (redirects to ai.google), genai.owasp.org (OWASP GenAI Security Project; current LLM Top 10 list captured, including LLM01 Prompt Injection and LLM08 Hidden Context Exposure).

**DSPy API facts pinned for the new content** (verified against dspy.ai/current and the repo, 2026-12-18): version 3.5.0; `dspy.LM("provider/model")` + `dspy.configure`; signatures as inline strings or `dspy.Signature` classes with `InputField`/`OutputField`; modules `Predict`, `ChainOfThought`, `ReAct`, `Refine`, `BestOfN`; **`ProgramOfThought` was removed in 3.5** (RLM replaces it); optimizers `LabeledFewShot`, `BootstrapFewShot`, `BootstrapFewShotWithRandomSearch`, `MIPROv2`, `GEPA` all present (plus `SIMBA`, `COPRO`); splits are named **trainset/valset/test** in current docs; `num_trials` is a `compile()` parameter of MIPROv2, not a constructor parameter; `dspy.evaluate.EM` (not `exact_match`); `DummyLM` lives in `dspy.utils` for offline tests; Ollama and OpenAI-compatible local endpoints are supported without paid APIs.

## Confirmed inaccuracies to fix (Beginners guide)

1. §2.1 "22%" accuracy-improvement statistic — no verifiable source; remove or replace with an unsourced-claim-removed statement (ground rules: no invented claims).
2. §2.3 "Order Matters: Information presented earlier in the prompt has a stronger influence" — overgeneralized primacy claim; position effects are length- and model-dependent (Liu et al. is the repo's own reference).
3. §2.3 "typically 4,000–128,000 tokens" context window range — provider- and model-specific, changes monthly; replace with the concept + verify-against-docs note per repository policy.
4. §2.3 pipeline step 5 "Coherence Checking: Advanced models perform internal consistency checks" — not a guaranteed mechanism; fluent text is produced token-by-token without a separate verification pass.
5. §2.3 "Specificity Helps" as an unconditional rule — more detail is not always better (context budget, distraction); reframe as budgeted specificity.

## Execution plan

Implementation proceeds in dependency order (each item lands as individually validated commits on main, one at a time, under the owner's account):

1. Book reading guides + references update (foundation for citations everywhere else).
2. Beginners guide corrections and LLM-foundations deepening.
3. Reasoning-patterns guide (closes the biggest advanced-techniques gap).
4. Automatic Prompt Optimization guide (DSPy; the highest-value new module).
5. Decision guide + prompt lifecycle/spec template + production efficiency.
6. Defensive prompting extension + security regression exercise.
7. Six new labs + capstone-03.
8. Interview-prep extensions (DSPy/evaluation bank, scenarios, mastery assessment).
9. README pathways, CURRICULUM/ROADMAP integration, glossary terms, templates.
10. Final validation sweep, completion report.

## Completion record (end of pass)

Execution complete against the plan above: gap analysis committed first, then references (papers, companions, book library with reading guides), three new advanced guides (Automatic Prompt Optimization with DSPy; Reasoning Patterns and Verification; Prompt Selection Decision Guide), the Beginners guide foundations corrections (five confirmed inaccuracies plus the new chat-roles section), the Versioning guide's lifecycle and specification template, the Injection Defense security regression exercise, Labs 7–12, capstone C3, the interview-prep optimization bank and cumulative mastery assessment, the README's three learning pathways, curriculum and ROADMAP integration, template additions, and the pass's new glossary terms. Every commit was validated (`scripts/validate.py`, five checks), pushed individually, and verified against origin/main before the next. Book 4's chapter structure remains unverified (forthcoming, no public TOC); the DSPy content is pinned to the verified 3.5.0 API facts recorded above. Fixture-mode experiment results are marked illustrative; live-model validation of the optimization experiment is a listed ROADMAP iteration.
