# Interview Q&A — Stakeholder Communication

The communication round tests the skill the question banks cannot: can you explain what you do to people who do not care about prompts — executives, lawyers, designers — and hold the line on what the technology actually promises? Many technically strong candidates fail here, and interviews weight it deliberately: the person who cannot set expectations becomes the person who overpromises.

Each drill: the situation, the strong response (what it sounds like out loud), and what weak responses miss.

## How to read this file

- These answers are short by design — communication rounds grade compression. If your version takes two paragraphs, it is the wrong version.
- The recurring skill is translation without overclaiming: accurate enough to trust, calibrated enough to survive.

## Part 1 — The explanation drills

### Drill 1. "Explain prompt engineering to a board that has ten minutes and no technical background."

**Strong response (say it in ~30 seconds):** "These AI systems produce output based on what we give them to work with — the instructions, examples, and information included in each request. Prompt engineering is designing those inputs so the output is reliably useful and safe for our specific purpose. It is a design discipline: like good interface design, but the user is the model. Done well, it is why one team gets mediocre results and another gets production-grade results from the same underlying system."

**Why it works:** Concrete without jargon, positions the skill as engineering not magic, and gives a business-relevant contrast at the end. **Weak versions miss:** the "conversation with AI" framing (invites overclaiming), or diving into temperature and tokens (audience mismatch — the board concludes you cannot prioritize).

### Drill 2. "A stakeholder asks: 'So if the AI writes our reports, we can cut the analyst team?'"

**Strong response:** "It changes what the team does; it doesn't remove the need for judgment. The model drafts, and drafts are cheap. What remains expensive — and what the analysts own — is knowing whether the draft is *right*: the source of every number, the framing of every conclusion. Our design routes everything consequential through a human check, so the team moves from writing first drafts to verifying and directing — that's a quality and volume improvement, not a headcount story."

**Why it works:** Answers the question honestly (no false reassurance, no capitulation), redirects to what the stakeholder actually controls (quality, volume), and shows you have already designed for it. **Weak versions miss:** Either "absolutely" (overpromise you will be blamed for) or a lecture on hallucination that reads as obstruction. The strong answer names what changes *in the team's favor*.

### Drill 3. "Explain to a designer why the AI feature keeps drifting off the mockups."

**Strong response:** "The model produces its best guess at the format we described, and our description isn't tight enough yet — so every run drifts a little differently. Two fixes: give it exact templates instead of descriptions (structure over adjectives), and one worked example of what 'right' looks like. It's the same as handing a new hire a style guide versus telling them 'make it clean' — the guide wins. Give me one canonical example and I'll lock the format."

**Why it works:** Meets the designer in their world (style guides, mocks), converts the complaint into a request they can act on. **Weak versions miss:** The collaborative ending — a technical explanation without a next action leaves the stakeholder with nothing.

## Part 2 — Expectation setting

### Drill 4. "The product owner wants a guarantee: zero hallucinations. Go."

**Strong response:** "No one can guarantee that — not any vendor, not any method — because the model generates plausible text, and plausibility is not truth. What we *can* commit to: a design where wrong answers are caught before consequence — grounded in our sources, checked against them, and flagged for review when confidence is low. So the honest promise is 'no unverified answer reaches a customer,' not 'no wrong answer exists.' The first is achievable and it's what our architecture is for."

**Why it works:** Refuses the impossible promise *in the same breath* as offering the achievable one. That contrast — and refusing it fast — is the entire test. **Weak versions miss:** The alternative commitment. "We can't guarantee that" alone is accurate but useless; the strong answer replaces the impossible guarantee with the real design contract.

### Drill 5. "Legal asks whether customer data in prompts is safe. What do you say?"

**Strong response:** "Three questions decide it: what data goes into the prompt, what the provider does with it (retention, training use — that's a contract and policy question, and providers publish data-usage terms we can verify), and what comes out. My prompt design treats customer data as content to be processed, never as instruction; but the data-handling question is bigger than my layer — it needs our security and legal teams to own the provider terms, and I can tell you exactly what leaves our system and where it goes."

**Why it works:** Precise about what the prompt layer owns and honest about what it does not, then hands off correctly. **Weak versions miss:** The boundary honesty. Claiming "prompts are safe" or deferring entirely ("that's legal's problem") both fail — the strong answer knows exactly what it owns and routes the rest.

### Drill 6. "Marketing wants a number: 'How much better is the new prompt?'"

**Strong response:** "Better on what? On our test set, the new prompt moved extraction accuracy from 85% to 92% — that's caught by evaluation, not opinion. What that means for the business metric (returns processed, hours saved) I can show with the same measurement after a week in production. I'll always give you the test number immediately and the business number after production data — those are different numbers and mixing them is how teams fool themselves."

**Why it works:** Gives a real number, distinguishes test metrics from business outcomes, and sets the *pace* of evidence. **Weak versions miss:** The two-numbers discipline — "it feels twice as good" and "92%!" without the test-set context are both failures.

## Part 3 — Writing prompts documentation for others

The quiet skill: your prompts will be read by reviewers, successors, and auditors who did not write them. Documenting them is stakeholder communication in written form.

### What a prompt's documentation must carry

1. **Purpose and consumer** — one sentence: what this prompt produces and who/what consumes it (human, program, next stage). A reviewer's first question is always "why does this exist."
2. **The output contract** — the schema or format spec, with the meaning of each escape value. This is the interface; it belongs in the doc, not just in the prompt.
3. **Constraints and why** — each non-obvious constraint with one line of rationale ("`not_stated` exists because forced answers were our top failure class in October"). Rationale is what lets a successor change the prompt safely; without it, nobody dares touch it.
4. **Test coverage** — where the golden set lives, what it covers, how to run it before changing anything. The sentence "changes go through the golden set" is the difference between a maintained asset and a landmine.
5. **Known failure modes** — what this prompt does badly, stated honestly. A doc that lists its own failure modes is credible in a way marketing copy never is.

### The reviewer's checklist (use it on your own prompts)

- Could someone who has never seen this prompt correctly predict its output for a new input?
- Is every escape value's behavior specified?
- Is there a test that fails if this prompt regresses?
- Does the reader know what this prompt is *bad* at?

Four yeses is a documented prompt. Anything less is a riddle.

**Review:** [Prompt Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) · [Glossary — Prompt library](../glossary/glossary.md)
