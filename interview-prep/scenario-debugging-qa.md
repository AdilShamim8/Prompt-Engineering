# Interview Q&A — Scenario and Debugging Rounds

The scenario round is where prompt-engineering interviews are actually decided. The interviewer hands you a failing prompt or a production incident and watches you work: do you have a procedure, or do you guess; do you ask the right first question, or the convenient one.

Each scenario below gives the situation, a strong response (what it should *sound* like), and what weak responses miss. These are behavioral questions: the structure of your answer matters as much as its content — see Part 1 for how they are graded.

## How to read this file

- Practice each scenario out loud, in under two minutes. The time limit matters: a correct answer delivered as an essay reads as someone who cannot work under an incident.
- The scenarios are cumulative: techniques from [definitions](definitions-qa.md), [fundamentals](fundamentals-qa.md), and [patterns](patterns-qa.md) appear here under pressure.

## Part 1 — How behavioral questions are graded

### How to structure a scenario answer

A strong scenario answer has four moves, in order:

1. **Reproduce and characterize** — "First, I'd get a stable failing example and check *how* it fails." Naming the failure class (format? content? refusal? truncation?) before proposing fixes.
2. **Isolate the layer** — prompt, model, task, or architecture. The strongest candidates say out loud which layer they think failed and why, and what cheap test separates the layers.
3. **Fix with the cheapest lever** — instruction, then example, then constraint/schema, then architecture. Junior candidates reach for architecture; senior candidates reach for the smallest change that provably works.
4. **Verify and prevent** — re-run against a saved set, check for regressions, and name the guard that catches this class next time (test case, validation rule, monitor).

Interviewers score the *sequence*, not the fix: a lucky right answer with no procedure reads as a risk, not a hire.

### What kills an otherwise correct answer

- **Solution-first** — proposing a fix before characterizing the failure. Even when correct, it signals guessing as a working method.
- **Single-tool answers** — "I'd add few-shot examples" to every scenario. Interviewers design scenarios where the famous technique is the wrong one.
- **No verification step** — a fix that is never re-tested is a belief, not an engineering action.
- **Ignoring the trade-off** — every fix costs something (context, latency, complexity). Naming the cost of your own fix is the senior signal.

### The questions to ask back

Good candidates ask clarifying questions before answering — it is graded, not stalling: "Is this reproducible on every run or intermittent?" "Did anything change recently — model version, prompt version, input mix?" "What does 'failing' mean here — wrong content, wrong format, or refusal?" Asking what *changed* is the single highest-signal question in debugging interviews.

## Part 2 — Classic failure scenarios

### Scenario 1 — "The model ignores my format instructions"

**Situation:** You asked for a two-column table; the model keeps returning prose. You have said "important:" and "strictly:" and even capitalized the instruction.

**Strong response:** Diagnose before insisting. Check instruction position (buried mid-context instructions lose to beginning/end); check for conflicts (a few-shot example whose format disagrees with the instruction — the example usually wins); then make the requirement structural instead of rhetorical: show the table as a template with headers, or use a schema/structured-output feature so the format is enforced by decoding, not by politeness. Note the general law out loud: *format constraints enforced by structure beat format requests enforced by adjectives*.

**Weak response misses:** Escalating adjectives ("VERY IMPORTANT") without checking position, examples, or conflicts; never considering that the provider's structured-output feature exists precisely for this.

**Review:** [Structured Outputs guide](../Advanced%20Prompt%20Engineering%20Techniques/Structured%20Outputs%20and%20Schema%20Prompting.md) · [Few-Shot Mastery guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md)

### Scenario 2 — "Half the JSON responses are cut off mid-object"

**Situation:** An extraction prompt returns valid JSON about 60% of the time; the rest end mid-key.

**Strong response:** First test the hypothesis: cut-offs at a consistent length mean a token cap (max tokens), not model incompetence. Then fix in order of cost: raise the cap if budget allows; shrink the schema (fewer, shorter fields); trim few-shot examples that teach verbose preambles; page the work (extract in chunks, merge) if documents are long. Add a validation gate after generation so truncation is *caught* (parse failure → retry with higher cap) rather than shipped.

**Weak response misses:** Naming max tokens as the cause; "ask the model to be brief" as the primary fix; no validation gate so the failure ships anyway.

**Review:** [Glossary — Max tokens](../glossary/glossary.md) · [Fundamentals Q&A part 4](fundamentals-qa.md)

### Scenario 3 — "It worked yesterday, and the prompts didn't change"

**Situation:** Same prompts, same inputs, outputs regressed this week.

**Strong response:** Suspect the environment, in order: model version (providers update silently — check changelogs or run old-vs-new side by side on a saved set), input drift (users found new ways to use the feature; check the input mix), and volume (latency or truncation appearing at scale). Then: pin the model version if the platform allows, bisect the regression on the golden set, fix the stage prompts that regressed, and re-run the chain end to end. The preventive close: version pinning plus a scheduled regression run after provider updates is the standard hygiene this incident proves you have.

**Weak response misses:** Treating unchanged prompts as meaning nothing changed; no golden set to bisect against; blaming the users first.

**Review:** [Prompt Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) · [Lab 3](../labs/lab-03-evaluation-and-regression-testing.md)

### Scenario 4 — "Our extraction is 95% accurate and that's not good enough"

**Situation:** Field extraction from documents — 95% accuracy; the business needs 99%.

**Strong response:** Reframe the goal in terms of failure types: 95% means roughly one field in twenty wrong, and the *distribution* matters — are errors concentrated (specific field, specific document type) or diffuse? Fix concentrated errors with targeted few-shot examples of the failing pattern and a schema that splits the hard field into sub-fields. Then add the architecture the accuracy target implies: a confidence/escape flag, a validation pass on flagged outputs, and human review on the flagged minority. 99% from prompting alone is rarely the plan; 95% from prompting plus verification on the tail is the standard plan — say that out loud.

**Weak response misses:** "Prompt harder" as the path from 95 to 99; no error analysis; no verification layer; treating the accuracy number as uniform across fields.

**Review:** [Hallucination Reduction guide](../Advanced%20Prompt%20Engineering%20Techniques/Hallucination%20Reduction%20and%20Source%20Verification.md) · [Prompt Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md)
