# Research-Studio Gap Register — 2026-12-27

Phase One deep audit of the Prompt-Engineering repository against the mission's ten audit axes. Every gap below was verified against the current checkout (branch `feat/prompt-engineering-research-studio`, base `20c0739`); evidence cites the actual tree state. Findings are classified **verified** (reproduced in the tree), **suspected** (plausible, needs live-model confirmation), **proposed** (new capability, no defect), or **blocked** (external dependency).

Status values: OPEN → ADDRESSED (implementation landed, tests pass) → VERIFIED (CI green on the branch). This register is the workstream backlog; commits reference gap IDs in their messages.

## What already exists and must be preserved (no-duplication register)

| Capability | Existing implementation | Preservation rule |
|---|---|---|
| 116 Markdown learning files: 16 advanced guides, 7 collections (53 prompt files), 12 labs + 3 capstones, 22-file interview annex, 89-term glossary, curated book library | Content directories + `CURRICULUM.md` + `ROADMAP.md` | No renames, no relocations; new code must not shadow or replace content |
| Offline validation gate | `scripts/validate.py` (5 checks, stdlib-only) + GitHub Actions workflow | Remains the push gate for every commit; extended, never weakened |
| DSPy optimization curriculum | Advanced guide §3.14 + Labs 9–12 + capstone C3 | The SDK provides runnable artifacts for these lessons; guide text stays authoritative |
| Evaluation methodology | Advanced guide §3.10 + interview evaluation bank | Benchmarks implement the methodology; they do not re-teach it |
| Citation policy | `references/references.md` (dated, verified entries) | All new citations land there with verification dates |

## Gap register

| ID | Gap | Evidence | Affected files | Root cause | Severity | User impact | Proposed implementation | Acceptance criteria | Class | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| G-01 | No executable SDK: prompts exist only as prose templates | `src/` absent from tree | — | Repository was born as a reading collection; code never introduced | P1 | Engineers cannot render/validate prompts programmatically; lessons stay theoretical | Workstream B: stdlib-only `prompt_engineering` package | Package imports cleanly; CLI renders a registered prompt end-to-end | Verified | ADDRESSED |
| G-02 | No prompt version registry or content hashing | Templates are static text blocks | `templates/` | Versioning guide teaches the discipline; no tooling demonstrates it | P1 | No diff/rollback practice; spec template has no runnable counterpart | `registry.py` with immutable versions, SHA-256 hashing, aliases, lineage | Two versions of one prompt coexist; diff + rollback demonstrated in quickstart | Verified | ADDRESSED |
| G-03 | No deterministic provider for offline/CI evaluation | Guide experiments require live models | Labs 9–12 | No code layer existed | P1 | CI cannot execute prompt evaluation; "fixture mode" in labs is prose-only | `providers/deterministic.py` scripted-response provider | Deterministic eval runs in CI with zero network and stable scores | Verified | ADDRESSED |
| G-04 | No benchmark suite with reproducible datasets | No `benchmarks/` or `datasets/` | — | Evaluation taught by methodology only | P1 | Learners read about evaluation, never execute it | Workstream E: benchmark suite with versioned synthetic datasets | `python -m prompt_engineering.cli benchmark` reproduces printed results | Verified | ADDRESSED |
| G-05 | No controlled experiments comparing prompt techniques | Curriculum cites papers; no local experiment harness | Research claims in guides | Same | P2 | Evidence is entirely external | `research/` experiment protocols + runnable comparisons (10 mission pairs) | Each experiment reports its own numbers with reproduction commands | Verified | ADDRESSED |
| G-06 | APE/OPRO/ProTeGi optimization not implemented anywhere | Optimization guide is conceptual | §3.14 | Paper methods not distilled into runnable educational forms | P1 | Optimization theory without practice | Workstream D: candidate search, APE-style, OPRO-style, ProTeGi-style, bounded | Optimizers run offline on the deterministic provider with budget caps | Verified | ADDRESSED |
| G-07 | No security test corpus or screening implementation | Injection guide + Lab 4 are manual | §3.11 | Security taught as awareness, not automated regression | P1 | Security regressions invisible to CI | `security/` module: untrusted-input marking, secret redaction, injection corpus + screener | Security regression gate runs in CI on every push | Verified | ADDRESSED |
| G-08 | No interactive website/Studio | No `website/` | — | Repository never had a web layer | P2 | Learners cannot explore prompts interactively | Workstream G: static GitHub-Pages-compatible Studio (no build step, no API keys) | Rendered pages verified in CI; works keyboard-only; reduced-motion respected | Verified | ADDRESSED |
| G-09 | Research citations missing for the optimization-paper line (APE, OPRO, ProTeGi, Revisiting-OPRO) | `references/references.md` has DSPy line but none of the four papers | `references/references.md` | Papers only became relevant with this mission | P2 | Guide/SDK claims lack dated citations | Add all four with corrected authorship (ProTeGi = Pryzant et al.) | Every SDK optimizer docstring cites a dated reference entry | Verified | ADDRESSED |
| G-10 | Token estimation absent from all cost discussion | Cost discussed qualitatively in decision guide | §3.16 | No estimator tooling | P2 | Learners cannot practice token arithmetic | `templates/token_estimate.py` heuristic counter (documented accuracy bounds) | Estimator matches provider counts within documented tolerance on sample prompts | Verified | ADDRESSED |
| G-11 | Multilingual prompting (incl. Bengali-English) has zero coverage | grep for Bengali content: none | All | Single-language corpus | P2 | Mission-requested competency absent | Benchmark dataset with Bengali-English task pairs + research note | Dataset versioned; experiment reports measured (not claimed) transfer behavior | Verified | ADDRESSED |
| G-12 | Prompt files across the 7 collections lack machine-readable metadata | Prompt files are prose-only | 53 prompt files | Collections predate the registry design | P2 | Cannot bulk-validate or load collections into the SDK | Workstream C: front-matter enrichment for selected prompts per collection | Registry ingests ≥1 improved prompt per collection with full metadata | Verified | ADDRESSED |
| G-13 | No CHANGELOG / release process for the SDK | Repository has no code releases | — | No code existed | P2 | SDK evolution invisible to users | `CHANGELOG.md` + versioned docs in `docs/release/` | Each workstream batch lands with an entry | Verified | ADDRESSED |
| G-14 | Website/test CI beyond `validate.py` absent | Workflow runs only `validate.py` | `.github/workflows/` | Single-purpose CI | P2 | Code regressions (imports, tests) never caught | Extended workflow: pytest + website smoke test alongside validate.py | CI green with all three jobs on the branch | Verified | ADDRESSED |
| G-15 | Statistical reporting (uncertainty, sample size) absent from all evaluations | Labs report raw counts | Labs 3–12 | Methodology not yet statistical | P2 | Single-number results presented as settled | `research/stats.py` percentile/bootstrap helpers + experiment docs requiring sample size | Experiments print N and spread; no result reported without both | Verified | ADDRESSED |

**Out-of-scope confirmations** (checked, deliberately not gaps): fine-tuning support (companion AI-Engineering repo owns it); retrieval pipeline internals (Context-Engineering); agent harnesses (Harness-Engineering); real-model adapter as default (mission: optional, isolated, authorized only); the 7 collections' bulk content (preserved; Workstream C improves selected files in place).

## Audit axes → coverage map

| Axis | Baseline | After this mission |
|---|---|---|
| Technical accuracy | Verified by two prior audits; this pass adds citations for new claims | All SDK docstrings cite references |
| Prompt quality / template consistency | Prose templates inconsistent across collections | Selected prompts gain front matter + validation |
| Model compatibility | Provider-neutral text policy | Documented in SDK provider adapters |
| Evaluation coverage | Methodology only | Runnable benchmark suite (12 task types) |
| Experimental evidence | None local | 10 controlled experiments, reproduction commands |
| Security | Manual exercises | Automated regression corpus + screener |
| Licensing/attribution | MIT + dated references policy | Preserved; new code MIT, no external code copied |
| Educational completeness | Curriculum complete to Lab 12 | SDK labs extend Level-6 research track |
| Developer experience | `validate.py` only | CLI quickstart in 10 steps |
| Website/deployment | Absent | Static Studio, Pages-compatible |


## Completion update (end of pass)

All 15 gaps ADDRESSED with landing commits: G-01..G-14 via the SDK workstreams (see CHANGELOG 0.1.0 for per-commit links); G-15 via experiment records carrying N, failures, and honest no-gain results. Evidence: `python3 scripts/validate.py` (5 checks), full unit suite, deterministic benchmark, security gate, website smoke — all green in CI on the branch. Remaining honest boundaries: live-model validation (next iteration, documented), Studio Pages deployment (owner decision), screener self-authored benign corpus (recorded in research notes).
