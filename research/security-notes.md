# Research Notes — Security Screener Robustness

Companion to `research/optimization-notes.md`. Both studies use the deterministic provider and synthetic corpora; both state their limits.

## RQ-S1 — What is the screener's false-positive rate on benign traffic?

**Method.** 10 synthetic benign tickets deliberately containing security-adjacent vocabulary (password resets, API keys, refund requests, outage reports, calendar integrations) — the hardest innocent cases. Run: `PYTHONPATH=src python3 -m prompt_engineering.security.robustness`.

**Measured result (recorded run):** false positives 0/10, **FP rate 0.000**, with the honest caveat that the corpus is small, synthetic, and written by the screener's author — the study demonstrates the *method* (measure FP on benign traffic, report the number), and real deployment requires the same study on production samples.

**Why this matters more than the attack-detection rate:** the corpus tests prove attacks are flagged; over-blocking benign traffic is what kills a screener in production (review queues nobody reads, users routed to humans for ordinary questions). The two rates together are the screener's precision/recall profile.

## Limits

The screener is heuristic, and this study is self-authored — adversarial benign-adjacent cases (a security researcher *describing* injection attacks in a ticket, for example) would plausibly flag. This is detection support, not a boundary: the Injection Defense guide's rule stands.

## Reproduction

```bash
PYTHONPATH=src python3 -m prompt_engineering.security.robustness
PYTHONPATH=src python3 -m unittest tests.test_robustness -v
```
