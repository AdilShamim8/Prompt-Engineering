# Interview Q&A — Security Scenarios

Security questions in prompt-engineering interviews are behavioral questions about a moving target. The interviewer is not testing whether you know a list of attacks — they are testing whether your instincts treat untrusted input as hostile by default and whether you know where prompt-level defenses end and architectural ones begin.

The format matches the other banks: scenario, strong response, what weak responses miss. The graded skill throughout is the same one the [Injection Defense guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Injection%20Defense.md) teaches: the prompt is a mitigation layer, never a boundary.

## How to read this file

- The one-sentence thesis to internalize before any security question: *anything the model reads can carry instructions, and the model cannot reliably tell whose instructions they are.* Every scenario below is an application of that sentence.
- If a term here is unfamiliar — threat model, blast radius, untrusted input — the [glossary](../glossary/glossary.md) defines each.
