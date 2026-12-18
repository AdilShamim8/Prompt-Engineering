# Optimization and Evaluation Questions — QA Bank

Original questions on automatic prompt optimization, evaluation datasets, and the production prompt lifecycle — the competencies added to the curriculum by the [Automatic Prompt Optimization guide](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md), the [Reasoning Patterns guide](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md), and the [Prompt Selection decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md). All questions here are original to this repository; none is sourced from any book or claimed to have been asked by a specific company. Format follows the annex [README](README.md) conventions.

## Beginner

### B1. What is a DSPy signature, and how does it differ from a prompt?

**Strong answer:** A signature is a typed task declaration — named input fields, named output fields, and (in class form) a docstring instruction. It is deliberately *smaller* than a prompt: no role, no examples, no formatting rules; those are generated and tuned by modules and optimizers. A prompt is one hand-written point in the space; a signature declares the task so the prompt can be produced, versioned, and re-tuned as an artifact. Includes a one-line example (`class TicketClassify(dspy.Signature)` with `ticket_text` in, `category` out).

**Weak answer:** "It's a way to write prompts in Python" — true-sounding, structure-free; misses the declaration-vs-artifact distinction that is the entire point.

**Follow-ups:** What does an optimizer change about the prompt a module renders? Where do few-shot demonstrations live after compilation?

**Scoring:** 5 = definition + example + the prompt-as-output distinction; 3 = definition only; 1 = vague.

**Lesson:** [Optimization guide §2](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

### B2. Why can't you optimize a prompt against the test set?

**Strong answer:** Because selection pressure leaks: if the search sees the test set's answers, it tunes to the test set's quirks rather than the task, and the "improvement" is memorization that will not transfer. The loop is train (search) → validate (select) → test once, sealed, at the end. If the test number disappoints, the honest responses are to change the program design or collect new held-out data — not to re-run the search aimed at the leak; re-optimizing after seeing test results turns the test set into a second validation set.

**Weak answer:** "It's cheating" — right conclusion, zero mechanism; the candidate cannot say *what* goes wrong statistically.

**Follow-ups:** What is the valset's job then? What does "repeated trials" protect against?

**Scoring:** 5 = leakage mechanism + the sealed-test discipline + what to do after a bad test result; 3 = first two; 1 = moralizing only.

**Lesson:** [Optimization guide §4](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

## Intermediate

### I1. Name the DSPy optimizer you would try first for a program with 40 labeled examples, and what it does.

**Strong answer:** `BootstrapFewShot` — the safe first try: run your program on the trainset, keep the traces that pass the metric as demonstrations, and re-compile with those demos. Cheap (one bootstrapping pass), interpretable (you can inspect which demos helped), and hard to misuse at small data. Then, by situation: `BootstrapFewShotWithRandomSearch` if variance across runs is the problem; `MIPROv2` (`auto="light"` first) when the *instruction* is the bottleneck; `GEPA` when the metric returns feedback text and budget allows reflection. Ends with the overfitting caution: every optimizer selects on validation data — small valset plus big search equals a prompt that learned the valset's quirks.

**Weak answer:** "MIPROv2 because it's the best" — ambition without a data budget; cannot say what bootstrap does or why it is the first rung.

**Follow-ups:** What does the k in LabeledFewShot do? When is *no* optimizer the right answer?

**Scoring:** 5 = first choice + mechanism + the graduation conditions; 3 = two of three; 1 = name-dropping.

**Lesson:** [Optimization guide §3](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

### I2. Your optimized prompt gained 4 accuracy points on validation but nothing on the test set. What happened, and what do you do?

**Strong answer:** Classic overfitting to the validation set — the search found structure that valset rewards but does not generalize (small valset, many candidates, or near-duplicate leakage between train and val). Response: report the honest result (do not ship the "gain"), diagnose (val-vs-test gap size; leakage audit on the splits; re-run with different seeds to see if the val gain itself was noise), and if the gain is real-but-fragile, collect more data or use a cheaper optimizer with less search. Names the cardinal rule: a valset claim is not a release claim.

**Weak answer:** "The test set must be wrong/harder" — externalizing the failure instead of diagnosing the process.

**Follow-ups:** How would you detect near-duplicate leakage? What does a large train→val gap tell you?

**Scoring:** 5 = overfitting diagnosis + leakage hypotheses + honest-report discipline; 3 = diagnosis + one response; 1 = blame-shifting.

**Lesson:** [Optimization guide §3–4](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md); [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

### I3. What is the difference between optimizing instructions and optimizing demonstrations, and can you do both?

**Strong answer:** Demonstrations (Bootstrap-family) fix the examples shown in-context while the instruction stays put; instruction optimization (MIPROv2, GEPA) rewrites the instruction text; MIPROv2 does *both* jointly (that is its core contribution — Bayesian search over instructions × demo subsets). They fail differently: bad demos = coverage problem (edge cases unseen); bad instruction = framing problem (right demos, wrong task reading). Diagnosis first: run with good demos and a plain instruction — if the ceiling lifts with demos alone, the instruction was not the bottleneck.

**Weak answer:** Conflates the two axes or names optimizers without the mechanism distinction.

**Follow-ups:** Which failure mode does GEPA's feedback-reading address? What is the demo-selection equivalent of the few-shot guide's coverage rule?

**Scoring:** 5 = both axes + joint search + the diagnostic; 3 = axes only; 1 = neither.

**Lesson:** [Optimization guide §3](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md); [Few-Shot guide](../Advanced%20Prompt%20Engineering%20Techniques/Few-Shot%20Mastery%20and%20Example%20Selection.md).

### I4. How do you design an evaluation dataset's splits when the underlying data drifts over time?

**Strong answer:** Stratify by class *and* by surface form; keep boundary twins in the same split; dedupe first; and — the drift-specific part — split temporally where timestamps exist (train on older, test on newer), because a random split silently assumes the world is stationary and will flatter a prompt that production drift will break. Adds the drift story and canary set: known future changes, and the earliest-warning straddlers that gate regressions.

**Weak answer:** "Random 80/20" — the default that answers nothing about drift.

**Follow-ups:** What is a majority-class baseline for? What belongs in a dataset card?

**Scoring:** 5 = stratification + twins + dedupe + temporal + canaries; 4 = all but temporal; 3 = stratification only; 1 = "random".

**Lesson:** [Lab 10](../labs/lab-10-evaluation-dataset-design.md).

### I5. Which reasoning pattern would you use for "is this date 90 days after Dec 31?", and why?

**Strong answer:** PAL / program-assisted — the task has a mechanical core (date arithmetic) where the model's token-level drift is the dominant error source, so let it write code and let the interpreter verify. Contrast: CoT would do the arithmetic in prose (drift surface); self-consistency would vote over a systematic error (unanimously wrong); step-back is irrelevant (no rule to retrieve). Includes the verification move: interpreter-as-verifier, and "if you cannot execute code, PAL is CoT with worse formatting."

**Weak answer:** "Chain-of-thought, always" — the reflex that mis-assigns the mechanical-core class.

**Follow-ups:** Now for "which vendor contract is strictest?" — same answer? (No: candidate generation + criteria.) For a units trap, does self-consistency help? (No: systematic errors vote unanimously.)

**Scoring:** 5 = PAL + the task-shape reasoning + one counter-case; 3 = PAL + task shape; 1 = reflex answer.

**Lesson:** [Reasoning guide §5](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md).

## Advanced

### A1. Design the evaluation for a prompt-change release in production. What gates does it pass before shipping?

**Strong answer:** A full gate sequence: (1) no-regression gate — the candidate beats or ties the incumbent on *every* customer-visible metric row, not just the average (gains on clear tickets cannot pay for boundary losses); (2) cost gate — tokens/call within budget, because optimized prompts often lengthen; (3) canary gate — the planted straddler tickets all pass (they fail first in production); (4) pre-declared rollback condition written *before* release ("revert if boundary accuracy in weekly runs drops below X for two checks") — decided calm, not during the incident; (5) monitoring hooks post-release: accuracy proxy (abstention/escalation rates, not raw accuracy), cost trend, drift tripwire (class-distribution shift). Bonus: the model-change trigger — any provider update re-opens the same gate sequence.

**Weak answer:** "Run the test set and compare accuracy" — one number, one gate, no rollback design, no monitoring.

**Follow-ups:** Why is abstention rate an accuracy proxy? Who owns the rollback decision?

**Scoring:** 5 = all five gates + rationale; 4 = four; 3 = two; 1 = accuracy-only.

**Lesson:** [Lab 11](../labs/lab-11-production-prompt-release.md); [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md).

### A2. Walk me through calibrating an LLM judge you intend to use as an optimization metric.

**Strong answer:** The judge is the optimizer's objective, so its biases *become* the optimized behavior. Calibration steps: (1) build a small human-scored set spanning the score range including hard cases; (2) check agreement (overall and per-class; know the per-rubric-row agreement); (3) probe known judge biases — verbosity preference, self-preference, position effects in the compared candidates; (4) fix with rubric anchors (score definitions tied to observable features, not adjectives) and position-randomized or order-swapped pairwise prompts; (5) re-check agreement after each fix. Ends with the rule: an uncalibrated judge optimizing your prompt means the search is optimizing the judge's quirks.

**Weak answer:** "Ask the LLM to score outputs" — no calibration step, no bias awareness.

**Follow-ups:** Why does an optimizer amplify judge bias more than a single manual evaluation? What agreement number would block shipping?

**Scoring:** 5 = human set + biases + fixes + re-check + the amplification insight; 4 = minus amplification; 3 = calibration concept only.

**Lesson:** [Evaluation guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Evaluation%20and%20Testing.md) (judge section); [Optimization guide §4](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md).

### A3. A stakeholder asks: "Why not fine-tune instead of all this prompt work?" — give the decision framework.

**Strong answer:** The ladder: diagnose the *cause* first (the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md)'s Step 0 table — most "we need fine-tuning" is a missing output contract or coverage gap). Fine-tuning pays when prompting's ceiling is genuinely reached: style/behavior shaping at scale, domain lexicon, latency/ token shrinkage via a smaller tuned model — and it *inherits* the same evaluation discipline (test sets, regression gates), so it is not an escape from measurement. Trade-off axes: build cost ($$$$ vs $), per-call cost (small model wins at volume), maintainability (retrain cycle vs prompt edit), and reversibility (a prompt reverts in one deploy; a model does not). Ends with the volume question — fine-tuning's per-call savings repay training only at scale.

**Weak answer:** Either extreme — "fine-tuning is always better" or "never fine-tune," both without axes.

**Follow-ups:** Which symptom table rows route *away* from fine-tuning? What does a fine-tuned model do to your regression story?

**Scoring:** 5 = diagnosis-first + the four axes + volume logic; 4 = axes only; 3 = names fine-tuning's use cases; 1 = either extreme.

**Lesson:** [Decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md).

### A4. Your triage prompt was reliable; after a silent model upgrade it misclassifies a class boundary. Diagnose and act.

**Strong answer:** A model-change regression event: optimized/ hand-tuned prompts are fitted to a model family, and the upgrade moved the boundary the prompt encoded (e.g., the register-sensitivity from [Lab 8](../labs/lab-08-classification-reliability.md) shifted). Act per the [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md)'s model-change trigger: freeze the regression suite, diff behavior (which pairs, which direction — confusion matrix old vs. new), re-run the optimize-validate-test loop against the new model, and re-declare the rollback conditions. Prevention: treat any model swap as a release with gates, not a free upgrade; keep canaries that make the drift visible within days, not quarters.

**Weak answer:** Retune the prompt by eyeball until it "seems right" — the regression disappears into folklore, no artifact records it.

**Follow-ups:** What in your spec should have recorded the model version? Why is the confusion-matrix diff better than accuracy alone here?

**Scoring:** 5 = diagnosis + trigger discipline + matrix diff + prevention; 4 = minus prevention; 3 = "re-test and retune" without the trigger concept.

**Lesson:** [Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md); [Lab 11](../labs/lab-11-production-prompt-release.md).

### A5. Explain how you would optimize the instruction file a coding agent runs under, with measurement.

**Strong answer:** The [Lab 12](../labs/lab-12-coding-agent-instruction-optimization.md) loop: freeze a task set with deterministic acceptance checks (tests pass/fail — objective, free); write an honest baseline instruction file; measure **first-run pass rate** (score retries separately — an instruction needing five loops is bad in a way the metric should feel); tally failure categories (wrong-file, test-ignored, scope-creep, hallucinated-API); change one rule aimed at the top category — with a worked demo in the file (demos are to instruction files what few-shot examples are to prompts); re-run the frozen set; report the honest two-way delta (did fixing one category surface another?). Version the winning instruction like any prompt asset, with the frozen task set as its recorded evaluation dataset.

**Weak answer:** "Write better instructions and see if the agent feels more reliable" — no frozen set, no metric, no taxonomy.

**Follow-ups:** Why fresh context per task? What is the instruction-side failure of optimizing against the same tasks twice?

**Scoring:** 5 = frozen set + first-run metric + taxonomy + one-change discipline; 4 = minus taxonomy; 3 = frozen set + metric only.

**Lesson:** [Optimization guide §5](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md); [Lab 12](../labs/lab-12-coding-agent-instruction-optimization.md).

### A6. An optimization improved accuracy but tripled inference cost. How do you decide?

**Strong answer:** The per-resolution arithmetic from the [decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md): cost per resolution = attempts × tokens × rate + amortized infra. A tripled per-call cost that cuts *attempts* per resolution (fewer retries, fewer escalations) can still win; a tripled cost that only raised per-call accuracy while attempts stayed flat loses at any scale. Compute both sides with real volume numbers; check the latency budget alongside; and consider the middle options — a cheaper optimizer (shorter prompts), or routing (the expensive prompt on the hard traffic slice only). Ship the decision with the two-sentence record: "symptom→cause; chose X over Y because [delta at cost] on [set, date]."

**Weak answer:** "Accuracy matters most" or "cost matters most" — a value assertion where an arithmetic answer exists.

**Follow-ups:** When does routing beat optimizing? What is tokens-per-*resolution* hiding in your current dashboard?

**Scoring:** 5 = the arithmetic + the middle options + the written record; 4 = arithmetic only; 3 = names the trade-off without computing it.

**Lesson:** [Decision guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Selection%20Decision%20Guide.md) (production section).

## Coverage note

Difficulty: 2 beginner, 4 intermediate, 6 advanced — spanning [optimization](../Advanced%20Prompt%20Engineering%20Techniques/Automatic%20Prompt%20Optimization%20with%20DSPy.md), [reasoning patterns](../Advanced%20Prompt%20Engineering%20Techniques/Reasoning%20Patterns%20and%20Verification.md), [dataset design](../labs/lab-10-evaluation-dataset-design.md), and [lifecycle](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md). Rehearse aloud; the follow-ups are where interviews actually live. For the cumulative instrument, see [mastery-assessment.md](mastery-assessment.md).
