# Roadmap and Build Status

This file tracks what exists, what is planned, and what comes next. The curriculum itself is specified in [`CURRICULUM.md`](CURRICULUM.md); this page records execution status and maintenance decisions.

## Current status (updated 2026-12-02)

| Area | Contents | Status |
|---|---|---|
| Stage 0 — Orientation | README, CURRICULUM.md, this file | Complete |
| Stage 1 — Foundations | Beginners guide §1–6 (concepts, techniques, worked examples, pitfalls) | Complete |
| Stage 2 — Responsible use | Beginners guide §7–10 (ethics, tools, exercises, reference) | Complete |
| Stage 3 — Core techniques | 13 advanced guides, tiers A–E (CURRICULUM §3.1–3.13) | Complete |
| Stage 3 — Guide standards | Objectives/prerequisites headers and practice sections per guide | Complete |
| Stage 4 — Domain collections | 7 collections: Business, Data Science, Researchers, Students, Teachers, HR, Marketing | Complete |
| Stage 5 — Labs | 6 labs + capstone (baselines, few-shot, evaluation, red-teaming, chains, position effects, domain capstone) | Complete — more welcome |
| Stage 6 — Interview prep | 20-file annex: question banks, design cases, mocks, interviewer kit (CURRICULUM §6) | Complete — extend as the field moves |
| Templates | Universal and advanced reusable prompt templates | Complete — more welcome |
| Glossary | Repository-wide terminology (68 terms) | Complete — extend as terms appear |
| References | Curated sources with review dates | Complete — review every 6 months |
| Validation | `scripts/validate.py` (links, H1, index, coverage, anchors) | Complete |
| CI | GitHub Actions workflow running `scripts/validate.py` on every push and PR | Complete |

## Deliberate scope decisions

1. **Existing filenames are stable.** Guides keep their descriptive filenames rather than gaining numeric prefixes. The study order is defined by [`CURRICULUM.md`](CURRICULUM.md) (§3.1–3.13) and the section README, not by filenames. Renaming would break inbound links and the cross-references recently added across collections, for cosmetic gain.
2. **Provider-neutral content.** Techniques must work across major chat models. Provider-specific behavior is taught as a concept with a verify-against-current-docs note. Provider claims carry a review date in [`references/references.md`](references/references.md).
3. **No code dependencies.** This is a reading and practice repository. The only executable is `scripts/validate.py`, which runs on the Python standard library alone (3.8+).
4. **PDFs are snapshots.** Each collection's PDF is a frozen export of an earlier revision; the Markdown files are the maintained source of truth (the Beginners README documents this explicitly). Regenerating PDFs is a possible future task, not a standing obligation.
5. **Honest limits are content.** Guides state what a technique cannot do (prompts are not security boundaries; format constraints are not truth constraints). Overselling techniques is treated as a content bug.
6. **Scope boundary.** System-level topics (retrieval pipelines, memory, agent infrastructure) live in the companion [Context-Engineering](https://github.com/AdilShamim8/Context-Engineering) repository. This repo stays on the instruction layer.

## Suggested next iterations

Ordered by learning value; each is a self-contained contribution (see [`CONTRIBUTING.md`](CONTRIBUTING.md)):

1. **Second capstone** — a generative/creative-track capstone for readers who do not want the extraction focus; the long-context position-effects lab (§3.4) is now covered by Lab 6.
2. **PDF refresh** — regenerate collection PDFs from current Markdown for readers who want offline copies.
3. **CI integration** — run `scripts/validate.py` on push once a runner configuration is chosen.
4. **Interview-prep community feedback** — the question banks are model-written and dated; real interviewer feedback is the natural next review cycle.

## Maintenance policy

- Technical claims about provider capabilities are dated in [`references/references.md`](references/references.md). Claims older than six months should be re-verified before being relied upon.
- Every new guide must follow the module template in [`CONTRIBUTING.md`](CONTRIBUTING.md); `scripts/validate.py` must pass before a commit.
- Terminology is used consistently with [`glossary/glossary.md`](glossary/glossary.md); new terms get added there when introduced.
- Broken links are content bugs: run `python scripts/validate.py` locally before pushing.
