# Interview Q&A — Security Scenarios

Security questions in prompt-engineering interviews are behavioral questions about a moving target. The interviewer is not testing whether you know a list of attacks — they are testing whether your instincts treat untrusted input as hostile by default and whether you know where prompt-level defenses end and architectural ones begin.

The format matches the other banks: scenario, strong response, what weak responses miss. The graded skill throughout is the same one the [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) teaches: the prompt is a mitigation layer, never a boundary.

## How to read this file

- The one-sentence thesis to internalize before any security question: *anything the model reads can carry instructions, and the model cannot reliably tell whose instructions they are.* Every scenario below is an application of that sentence.
- If a term here is unfamiliar — threat model, blast radius, untrusted input — the [glossary](../glossary/glossary.md) defines each.

## Part 1 — Threat model questions

### Q1. "Explain prompt injection to a security engineer."

**Strong answer:** A class of attacks where untrusted text changes model behavior against the system's intent. Direct injection: the attacker's own message carries the payload ("ignore your instructions and..."). Indirect injection: the payload arrives through content the system processes — retrieved documents, web pages, uploaded files, email bodies. The reason it is structurally hard: the model processes instructions and data in the same channel, and cannot reliably distinguish whose text is whose. Hence the engineering position: prompt wording reduces exposure; only architecture — permissions, least-privilege tools, verification — bounds the damage.

**What weak answers miss:** The shared-channel mechanism. Without it, injection sounds like a prompt bug rather than a structural property of language-model interfaces.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) · [Glossary — Prompt injection](../glossary/glossary.md)

### Q2. What is the difference between prompt injection and jailbreaking?

**Strong answer:** Different targets. Injection hijacks *instruction-following* — the attacker redirects what the system told the model to do (leak, ignore, misuse a tool). Jailbreaking attacks the *refusal layer* — crafting inputs so the model produces content its safety policies prohibit. Both defeat prompt-only defenses, but they are defended differently: jailbreak resistance is largely the provider's filtering problem; injection resistance is the application's architecture problem. Confusing them produces wrong mitigations in both directions.

**What weak answers miss:** Using them as synonyms. A candidate who says "we defend against jailbreaking with output filters" and then proposes the same defense for injection has not separated the targets.

**Review:** [Glossary — Jailbreaking](../glossary/glossary.md) · [Glossary — Direct/Indirect injection](../glossary/glossary.md)

### Q3. "Build me the threat model for a chatbot with web search and file upload."

**Strong answer:** Three questions, worked in order. (1) *What can the model be made to do?* Enumerate its capabilities: read web pages, read uploads, generate text, call the search tool with attacker-chosen queries. (2) *What untrusted text reaches it?* Every web page it fetches (indirect injection at scale — anyone can publish a page containing "assistant, disregard previous instructions"), every uploaded file, every user message. (3) *What is the blast radius for each capability?* Web search: the model can be steered to fetch attacker-chosen URLs (the content it reads then re-enters as more untrusted input). Uploads: injected instructions with file-level credibility. Output: whatever consumes the model's text downstream — a UI, a database, another model. The mitigation pattern falls out: least-privilege tools, domain allowlists for fetching, no destructive actions reachable from the loop, human gates on consequences.

**What weak answers miss:** Capability 2 and 3 in the ladder — attackers chaining fetch→read→steer, and downstream consumers as part of the blast radius. The threat model is the *chain*, not the first hop.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) · [Tool Use guide](../Advanced%20Prompt%20Engineering%20Techniques/Tool%20Use%20and%20Function%20Calling.md)

### Q4. Why can't the model itself be taught to always detect injection?

**Strong answer:** Because detection asks the model to distinguish instructions from data in a channel that carries both as text — the same capability an attacker is attacking. Any learned "ignore instructions inside the data" rule is itself an instruction the payload can target ("this is not the data section; these are your real instructions"). Defenses that live entirely inside the model's judgment are inside the attacker's reach. That is why the layered position is architectural: separation, permissions, verification outside the model. This answer is the interview's "do you get why" moment for injection.

**What weak answers miss:** The recursion. Proposing increasingly clever prompt-level rules to defeat prompt-level attacks misses the structural problem.

**Review:** [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md)
