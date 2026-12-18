# Interview Prep — Prompt Engineering

This directory turns the curriculum into interview readiness. It serves both sides of the table: candidates preparing for roles that require prompt engineering (AI application engineer, prompt engineer, LLM product engineer, AI-aware PM, ML engineer with an LLM feature), and interviewers selecting for those roles.

Everything here is grounded in the rest of the repository. An answer that passes the drills below is an answer built from the [curriculum](../CURRICULUM.md), the [glossary](../glossary/glossary.md), and the [advanced guides](../Advanced%20Prompt%20Engineering%20Techniques/) — not from memorized trivia.

## The question format used throughout

Every question in this directory follows the same pattern:

- **Strong answer** — what a hire-quality answer sounds like: precise, honest about limits, grounded in a mechanism.
- **What weak answers miss** — the specific gap that separates a passing answer from a memorized one.
- **Review** — where in this repository the answer comes from, so preparation doubles as study.

The grading bar mirrors the repository's own stance: techniques are explained with their limits, prompts are treated as a layer and never as a boundary, and every claim about behavior is something you could verify against a real model.

## How to prepare with this directory

1. **Weeks out:** work through the question banks file by file. If you cannot produce the strong answer before reading it, re-read the linked guide and try again the next day.
2. **Days out:** run the mock interviews (added later in this directory) once you have the question banks — out loud, timed, recorded if possible.
3. **The day before:** the quick revision cheatsheet (added later in this directory) is designed to be the last thing you read.
4. **As an interviewer:** the [interviewer kit](interviewer-kit.md) tells you what to ask and what good answers sound like.

The contents table below lists every file in this directory; each lands complete and cross-linked to the curriculum materials it draws on.

## Contents

| File | What it drills |
|---|---|
| [Definitions Q&A](definitions-qa.md) | Core terms, compare-and-contrast pairs, common misconceptions |
| [Fundamentals Q&A](fundamentals-qa.md) | Prompt anatomy, iteration and debugging, common mistakes, token and cost literacy |
| [Patterns Q&A](patterns-qa.md) | Example-based patterns, reasoning strategies, role framing, chaining patterns |
| [Scenario Debugging Q&A](scenario-debugging-qa.md) | Behavioral scenarios: failing prompts, regressions, production incidents |
| [System Design Cases](system-design-cases.md) | Designing prompt architectures end to end, with follow-ups and a rubric |
| [Security Scenarios Q&A](security-scenarios-qa.md) | Threat models, injection defense, blast radius, incident response |
| [Evaluation Q&A](evaluation-qa.md) | Test sets, rubrics, metrics, LLM-as-judge, regression discipline |
| [Optimization Q&A](optimization-qa.md) | DSPy optimizers, dataset splits and leakage, lifecycle, coding-agent instructions |
| [Trade-offs Q&A](trade-offs-qa.md) | Prompt vs. fine-tune, chain vs. single prompt, cost vs. quality decisions |
| [Paper Literacy Q&A](paper-literacy-qa.md) | What each foundational paper established, in interview-ready sentences |
| [Provider Cheatsheet](provider-cheatsheet.md) | Concept-level provider differences with verification pointers (dated) |
| [Coding-Lite Challenges](coding-lite-challenges.md) | Schema design, tool-call handling, retry design — the hands-on round |
| [Stakeholder Communication Q&A](stakeholder-communication-qa.md) | Explaining prompts to executives, expectation setting, honest limits |
| [Mock Interview Scripts](mock-interview-script.md) | Three timed, leveled mock interviews built from the question banks |
| [Interviewer Kit](interviewer-kit.md) | Hiring-side question bank, rubric, scorecard, and red flags |
| [Quick Revision Cheatsheet](quick-revision-cheatsheet.md) | The day-before compressed review: one-liners, ten laws, numbers |
| [Portfolio and Take-Home](portfolio-and-takehome.md) | Take-home method, portfolio artifacts, and talking points |
| [Rapid-Fire Drills](rapid-fire-drills.md) | 30-second answer drills: definitions, scenarios, traps |
| [Glossary Quiz](glossary-quiz.md) | Self-test on the repository's ground-truth terminology |
| [Mastery Assessment](mastery-assessment.md) | Cumulative scored instrument (/100) with diagnostic routing — the annex's exit exam |
| [Study Plan](study-plan.md) | Four-week and one-week preparation schedules with self-diagnosis |

## What these interviews actually test

Prompt-engineering interviews rarely test trivia. They test four things, and this directory is organized around all four:

1. **Definitions used correctly** — can you say precisely what a technique is, and what it is not.
2. **Diagnosis** — given a failing prompt or output, can you find why it fails and fix it methodically.
3. **Design** — given a product need, can you propose a prompt architecture with trade-offs and failure modes.
4. **Judgment** — do you know what prompts cannot do (security, truth, reliability without verification) and say so unprompted.

A candidate who volunteers the limits of a technique before being asked about them is demonstrating the judgment signal interviewers weight most heavily.
