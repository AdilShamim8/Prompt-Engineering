# Roadmap and Build Status

This file tracks what exists, what is planned, and what comes next. The curriculum itself is specified in [`CURRICULUM.md`](CURRICULUM.md); this page records execution status and maintenance decisions.

## Current status (updated 2026-12-18, book-integration pass)

| Area | Contents | Status |
|---|---|---|
| Stage 0 — Orientation | README, CURRICULUM.md, this file | Complete |
| Stage 1 — Foundations | Beginners guide §1–6 (concepts, techniques, worked examples, pitfalls) | Complete |
| Stage 2 — Responsible use | Beginners guide §7–10 (ethics, tools, exercises, reference) | Complete |
| Stage 3 — Core techniques | 16 advanced guides, tiers A–E (CURRICULUM §3.1–3.16; the book-integration pass added Automatic Prompt Optimization, Reasoning Patterns, and the Prompt Selection Decision Guide) | Complete |
| Stage 3 — Guide standards | Objectives/prerequisites headers and practice sections per guide | Complete |
| Stage 4 — Domain collections | 7 collections: Business, Data Science, Researchers, Students, Teachers, HR, Marketing | Complete |
| Stage 5 — Labs | 12 labs + 3 capstones (CURRICULUM §5.1–5.15; the book-integration pass added Labs 7–12 — assembly, reliability, DSPy, dataset design, release, coding-agent — and capstone C3) | Complete — more welcome |
| Stage 6 — Interview prep | 22-file annex: question banks (incl. optimization), design cases, mocks, interviewer kit, mastery assessment /100 (CURRICULUM §6) | Complete — extend as the field moves |
| Templates | Universal and advanced reusable prompt templates | Complete — more welcome |
| Glossary | Repository-wide terminology (79 terms) | Complete — extend as terms appear |
| References | Curated sources with review dates; curated book library with reading guides ([books.md](references/books.md)) | Complete — review every 6 months |
| Validation | `scripts/validate.py` (links, H1, index, coverage, anchors) | Complete |
| CI | GitHub Actions workflow running `scripts/validate.py` on every push and PR | Complete |
| Book integration | Four-book audit, reading guides, DSPy/optimization curriculum, production lifecycle (see [the 2026-12-18 audit](docs/audit/2026-12-18-book-integration-audit.md)) | Complete |
| SDK 0.1.0 | Templates, registry, deterministic provider, datasets, benchmark suite, bounded optimizers, security module, CLI, collection ingestion (285 prompts) — [CHANGELOG](CHANGELOG.md), [gap register](docs/audit/2026-12-27-research-studio-audit.md) | Complete (branch feat/prompt-engineering-research-studio) |
| Studio | 7-page static website (builder/anatomy/estimator/playgrounds/library/academy) — no build, no keys, accessible | Complete |
| CI | validate.py + SDK unit tests + benchmark suite + security gate + website smoke | Complete |

## Deliberate scope decisions

1. **Existing filenames are stable.** Guides keep their descriptive filenames rather than gaining numeric prefixes. The study order is defined by [`CURRICULUM.md`](CURRICULUM.md) (§3.1–3.13) and the section README, not by filenames. Renaming would break inbound links and the cross-references recently added across collections, for cosmetic gain.
2. **Provider-neutral content.** Techniques must work across major chat models. Provider-specific behavior is taught as a concept with a verify-against-current-docs note. Provider claims carry a review date in [`references/references.md`](references/references.md).
3. **No code dependencies.** This is a reading and practice repository. The only executable is `scripts/validate.py`, which runs on the Python standard library alone (3.8+).
4. **PDFs are snapshots.** Each collection's PDF is a frozen export of an earlier revision; the Markdown files are the maintained source of truth (the Beginners README documents this explicitly). Regenerating PDFs is a possible future task, not a standing obligation.
5. **Honest limits are content.** Guides state what a technique cannot do (prompts are not security boundaries; format constraints are not truth constraints). Overselling techniques is treated as a content bug.
6. **Scope boundary.** System-level topics (retrieval pipelines, memory, agent infrastructure) live in the companion [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering) repository. This repo stays on the instruction layer.

## Suggested next iterations

Ordered by learning value; each is a self-contained contribution (see [`CONTRIBUTING.md`](CONTRIBUTING.md)):

1. **PDF refresh** — regenerate collection PDFs from current Markdown for readers who want offline copies.
2. **Interview-prep community feedback** — the question banks are model-written and dated; real interviewer feedback is the natural next review cycle. The optimization and mastery content has never faced a live interviewer.
3. **Live-model validation of the optimization experiment** — Lab 9's experiment ships in fixture mode (deterministic, offline); a live-API replication with recorded model versions is the natural first reader contribution. The DSPy version pin (3.5.0) will drift; re-verify [dspy.ai](https://dspy.ai/) before running.
4. **SDK live-model adapter** — the deterministic provider proves pipelines; an authorized, isolated, budget-capped real-model adapter (never imported by default) is the SDK's next horizon. Real-model evaluation remains explicitly opt-in per the scope decision on dependencies.
5. **Studio deployment** — `website/` is Pages-ready; enabling GitHub Pages (or linking a Pages deployment) is an owner decision, documented as pending.

## Maintenance policy

- Technical claims about provider capabilities are dated in [`references/references.md`](references/references.md). Claims older than six months should be re-verified before being relied upon.
- Every new guide must follow the module template in [`CONTRIBUTING.md`](CONTRIBUTING.md); `scripts/validate.py` must pass before a commit.
- Terminology is used consistently with [`glossary/glossary.md`](glossary/glossary.md); new terms get added there when introduced.
- Broken links are content bugs: run `python scripts/validate.py` locally before pushing.
