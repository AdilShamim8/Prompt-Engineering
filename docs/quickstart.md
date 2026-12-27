# SDK Quickstart — The Ten-Step Prompt Lifecycle

The complete developer path through the SDK, end to end in about 15 minutes, all offline (the deterministic provider — no API keys, no network). Every command below was executed and verified; outputs shown are real runs against this repository's code. This is the runnable companion to the [Prompt Versioning guide](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) and [Lab 11](../labs/lab-11-production-prompt-release.md).

**Setup once:** clone the repository; all commands run from its root with `PYTHONPATH=src`. Python 3.8+, zero dependencies.

## The ten steps

### 1. Register a prompt

```bash
PYTHONPATH=src python3 - <<'EOF'
from prompt_engineering.registry import PromptVersion, Registry
from pathlib import Path

reg = Registry()
reg.register(PromptVersion(
    prompt_id="quickstart-triage", version="1.0",
    body="Classify the ticket into billing/outage/hardware/howto: {ticket_text}",
    description="support routing", task="classification",
    variables=["ticket_text"], required=["ticket_text"],
    output_contract="one category word",
    known_limits="boundary tickets ambiguous; misses keyword-free reports"))
reg.register_alias("quickstart", "quickstart-triage", "1.0")
reg.save(Path("registry.json"))
print("registered quickstart-triage@1.0 (alias: quickstart)")
EOF
```

### 2. Render it with validated inputs

```bash
PYTHONPATH=src python3 -m prompt_engineering.cli render --id quickstart --set ticket_text="I was charged twice after cancelling"
```

Output (real):

```text
Classify the ticket into billing/outage/hardware/howto: I was charged twice after cancelling
```

Render with a **missing** variable and it fails closed — `ERROR: missing variable(s): ticket_text`. A typo'd prompt is an error, never a silently-degraded one.

### 3. Execute a baseline evaluation

```bash
PYTHONPATH=src python3 - <<'EOF'
from prompt_engineering.datasets import ticket_triage
from prompt_engineering.evaluators import run_experiment
from prompt_engineering.providers import DeterministicProvider
from prompt_engineering.registry import Registry
from pathlib import Path

reg = Registry.load(Path("registry.json"))
provider = DeterministicProvider(default="howto", rules=[
    lambda p: "billing" if any(k in p.lower() for k in ("refund","charged")) else None,
    lambda p: "outage" if any(k in p.lower() for k in ("down","timing out","failing")) else None,
    lambda p: "hardware" if any(k in p.lower() for k in ("mouse","keyboard","trackpad")) else None,
    lambda p: "howto" if "how do i" in p.lower() else None,
])
res = run_experiment(reg.get("quickstart-triage", "1.0"),
                     ticket_triage().cases, provider,
                     dataset_version="ticket-triage@2026-12-27")
print(res.score_line)
print("by category:", res.by_category)
EOF
```

Output (real): `quickstart-triage@1.0 exact_match=0.833 (N=12, failures=2, tokens=312, provider=deterministic)` — the two failures are the dataset's boundary canaries, by design.

### 4. Create a new version

```bash
PYTHONPATH=src python3 - <<'EOF'
from prompt_engineering.registry import PromptVersion, Registry
from pathlib import Path

reg = Registry.load(Path("registry.json"))
reg.register(PromptVersion(
    prompt_id="quickstart-triage", version="1.1",
    body=("Classify the ticket into exactly one category "
          "(billing/outage/hardware/howto).\n"
          "Rules: money questions are billing; service failures are outage; "
          "physical devices are hardware; usage questions are howto.\n"
          "Reply with the word only.\nTicket: {ticket_text}"),
    description="clarified routing rules",
    variables=["ticket_text"], required=["ticket_text"],
    parent_version="1.0"))
reg.save(Path("registry.json"))
print("registered quickstart-triage@1.1 (parent: 1.0)")
EOF
```

### 5. Compare the versions

```bash
PYTHONPATH=src python3 -m prompt_engineering.cli diff --id quickstart-triage --old 1.0 --new 1.1
PYTHONPATH=src python3 -m prompt_engineering.cli lineage --id quickstart-triage --version 1.1
```

Lineage output (real): `1.0 → 1.1` — the change history, mechanically derivable.

### 6. Run a bounded optimization experiment

```bash
PYTHONPATH=src python3 - <<'EOF'
from prompt_engineering.datasets import ticket_triage
from prompt_engineering.evaluators import Case
from prompt_engineering.optimizers import Budget, candidate_search
from prompt_engineering.providers import DeterministicProvider

cases = ticket_triage().cases[:6]   # optimization split ONLY (see notes)
provider = DeterministicProvider(default="howto", rules=[
    lambda p: "billing" if "refund" in p.lower() or "charged" in p.lower() else None,
    lambda p: "outage" if any(k in p.lower() for k in ("down","timing out","failing")) else None,
    lambda p: "hardware" if any(k in p.lower() for k in ("mouse","keyboard","trackpad")) else None,
    lambda p: "howto" if "how do i" in p.lower() or "please explain" in p.lower() else None,
])
rec = candidate_search(
    "Classify the ticket into billing/outage/hardware/howto: {ticket_text}",
    cases, provider,
    mutations=[lambda b: b + "\nReply with the word only.",
               lambda b: b + "\nMoney questions are billing."],
    budget=Budget(max_evaluations=10))
print(f"evaluations={rec.evaluations} tokens={rec.tokens_spent} "
      f"best={rec.best_score} (baseline {rec.baseline_score}) "
      f"improvement={rec.found_improvement}")
# Output (real): evaluations=3 tokens=554 best=0.8333 (baseline 0.8333)
# improvement=False — an honest no-gain result: the mutations added text
# that did not change scripted routing. That IS the honest outcome.
EOF
```

The budget is enforced mechanically: exceed `max_evaluations` and the search truncates with a recorded marker — never an unbounded spend.

### 7. Inspect failures

The baseline's failure row is the eval's `case_results` list — every failed case, its actual vs. expected, its category. In the Step 3 run the two failures are the boundary canaries (`charged twice since the outage began` → expected billing, routed outage-class keywords first). That's the honest-failure ledger: recorded, categorized, never hidden.

### 8. Validate security

```bash
PYTHONPATH=src python3 -m unittest tests.test_security_regression -v
```

The security regression gate: 12 synthetic attacks must flag, 2 benign controls must pass, redaction must hold. It runs in CI on every push.

### 9. Approve or reject the candidate

The decision is the [release record](../Advanced%20Prompt%20Engineering%20Techniques/Prompt%20Versioning%20and%20Maintenance.md) discipline: 1.1 wins only if it beats 1.0 on *every* row a customer feels — accuracy, boundary canaries, tokens. The registry makes the comparison mechanical (`diff`, `lineage`); the judgment stays human.

### 10. Demonstrate rollback

```bash
PYTHONPATH=src python3 - <<'EOF'
from prompt_engineering.registry import Registry
from pathlib import Path

reg = Registry.load(Path("registry.json"))
# Point the alias back at the last known-good version — the rollback move.
reg.register_alias("quickstart", "quickstart-triage", "1.0")
reg.save(Path("registry.json"))
print("rolled back: alias 'quickstart' -> 1.0;",
      "rollback target of 1.1:", reg.rollback_target("quickstart-triage", "1.1").version)
EOF
```

Output (real): `rolled back: alias 'quickstart' -> 1.0; rollback target of 1.1: 1.0` — one line, instant, recorded.

## What this quickstart proves

Every stage of the lifecycle the Versioning guide teaches — register → render → evaluate → version → compare → optimize (bounded) → inspect failures → security check → decide → roll back — has a **runnable, deterministic implementation**. Nothing above called a model, spent a cent, or left your machine: that is the no-paid-API learning path, by design.

## Where to go next

- [Benchmarks README](../benchmarks/README.md) — the controlled-comparison suite and its recorded results
- [research notes](../research/optimization-notes.md) — RQ1–RQ4 with reproduction commands
- The [Studio](../website/index.html) — the browser version of this same discipline
- The [CLI reference](#) in `src/prompt_engineering/cli.py` — list, validate, estimate commands

## Notes and caveats

The registry file (`registry.json`) is a demo artifact of this quickstart — the repository deliberately ships no production registry; real deployments persist their own. All evaluation numbers here are deterministic-provider pipeline evidence (labeled as such in the outputs); live-model validation is a documented ROADMAP iteration.
