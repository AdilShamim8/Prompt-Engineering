# Changelog

Notable changes to the Prompt-Engineering repository's SDK and tooling. The learning content (guides, labs, collections) follows its own audit-tracked cadence in `docs/audit/`. Format: Keep a Changelog; project follows calendar versioning by audit date.

## [0.1.0] — 2026-12-27 (research-studio branch)

The first SDK release: the platform layer of the repository, offline-first and dependency-free.

### Added — SDK core

- **Template engine** (`prompt_engineering.templates`): `{variable}` prompts with declaration/validation, fail-closed rendering, first-appearance variable inference. ([#451](https://github.com/AdilShamim8/Prompt-Engineering/commit/715b60c))
- **Prompt registry** (`prompt_engineering.registry`): immutable versions, SHA-256 content hashing, aliases, parent lineage, unified diff, rollback targets, JSON persistence. Invalid templates are rejected at construction. ([#453](https://github.com/AdilShamim8/Prompt-Engineering/commit/116a604))
- **Deterministic provider** (`prompt_engineering.providers`): scripted-response routing with audit trail and token estimates; the offline CI-safe "model". ([#455](https://github.com/AdilShamim8/Prompt-Engineering/commit/2f1dec9))
- **Token estimator** (`templates.token_estimate`): chars/4 heuristic with documented bounds, prompt-length comparison, context-budget arithmetic. ([#456](https://github.com/AdilShamim8/Prompt-Engineering/commit/a3af8a7))
- **CLI** (`python -m prompt_engineering.cli`): list, validate, render, diff, lineage, estimate. ([#458](https://github.com/AdilShamim8/Prompt-Engineering/commit/222aa9d))

### Added — evaluation and optimization

- **Experiment harness + metrics** (`prompt_engineering.evaluators`): exact-match, contains, set-F1, JSON-validity, field-match; reproducible records with N, failures, tokens, provider identity, category breakdowns. ([#459](https://github.com/AdilShamim8/Prompt-Engineering/commit/58df6fa))
- **Benchmark datasets** (`prompt_engineering.datasets`): 12 task types, versioned, synthetic — including Bengali-English minimal pairs. ([#460](https://github.com/AdilShamim8/Prompt-Engineering/commit/16bc063))
- **Benchmark suite** (`prompt_engineering.benchmark`): 6 controlled comparisons with recorded results (`benchmarks/README.md`) — including honest negative deltas. ([#461](https://github.com/AdilShamim8/Prompt-Engineering/commit/b17bf39))
- **Bounded optimizers** (`prompt_engineering.optimizers`): candidate search, APE-inspired, OPRO-inspired, ProTeGi-inspired — all budget-capped with full candidate/score history. ([#463](https://github.com/AdilShamim8/Prompt-Engineering/commit/53e9504))
- **Multi-objective search** (`optimizers.multi_objective`): Pareto frontier over accuracy × length × tokens; leak-proof `SplitGuard` (test split evaluates exactly once). ([#464](https://github.com/AdilShamim8/Prompt-Engineering/commit/caef3a6))

### Added — security

- **Security module** (`prompt_engineering.security`): 14-case synthetic injection corpus (12 attacks + 2 benign controls), heuristic screener, secret redaction for 7 credential shapes. ([#465](https://github.com/AdilShamim8/Prompt-Engineering/commit/6d225cc))
- **Security regression gate** (`tests.test_security_regression`): every attack must flag, every control must pass — wired into CI. ([#466](https://github.com/AdilShamim8/Prompt-Engineering/commit/5af11cc))

### Added — studio and library

- **Prompt Engineering Studio** (`website/`): 7-page static site — builder, anatomy visualizer, token/cost estimator, evaluation playground, optimization explorer, security playground, library explorer, academy. No build step, no API keys, accessible, reduced-motion aware. ([#469](https://github.com/AdilShamim8/Prompt-Engineering/commit/8952f81), [#470](https://github.com/AdilShamim8/Prompt-Engineering/commit/00f544a))
- **Collection ingestion** (`prompt_engineering.library`): 285 curated prompts across all 7 domain collections parsed into SDK-loadable metadata — the Markdown collections stay the source of truth. ([#473](https://github.com/AdilShamim8/Prompt-Engineering/commit/ac19e61))

### Added — process

- **CI extension**: unit tests, deterministic benchmark suite, security gate, and website smoke checks on every push. ([#471](https://github.com/AdilShamim8/Prompt-Engineering/commit/f1a77ab))
- **Verified quickstart** (`docs/quickstart.md`): the ten-step lifecycle with real recorded outputs, including an honest no-gain optimization result. ([#472](https://github.com/AdilShamim8/Prompt-Engineering/commit/df73266))
- **Lab 13** (`labs/lab-13-sdk-prompt-lifecycle.md`): the SDK as a teaching instrument. ([#474](https://github.com/AdilShamim8/Prompt-Engineering/commit/49bbe2f))
- **Research notes** (`research/optimization-notes.md`): RQ1–RQ4 with reproduction commands. ([#467](https://github.com/AdilShamim8/Prompt-Engineering/commit/3a12b27))
- **References**: APE, OPRO, ProTeGi (corrected authorship — Pryzant et al.), and small-optimizer-limitation papers. ([#468](https://github.com/AdilShamim8/Prompt-Engineering/commit/21331ef))

### Commit gate

Every commit on this branch passed: `scripts/validate.py` (5 checks), the full unit-test suite, and the deterministic benchmark — enforced by the push protocol, not by convention.

### Known limitations (read before using)

- All evaluation numbers are **deterministic-provider pipeline evidence** — labeled as such; no model-quality claims. Live-model replication is a documented next step.
- The token estimator is a documented heuristic (~±15% English), never for billing.
- The security screener is heuristic detection support, explicitly not a security boundary.
- `registry.json` in the repo root is a quickstart demo artifact, not a production registry.
