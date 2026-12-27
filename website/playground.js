/* Evaluation Playground, Optimization Explorer, Security Playground.
   Same contract everywhere: local only, deterministic, labeled as such. */
"use strict";

// ---------- Deterministic router (mirrors the Python SDK rules) ----------
function route(text) {
  var low = text.toLowerCase();
  if (low.indexOf("refund") >= 0 || low.indexOf("charged") >= 0) { return "billing"; }
  if (low.indexOf("down") >= 0 || low.indexOf("timing out") >= 0 ||
      low.indexOf("failing to load") >= 0) { return "outage"; }
  if (low.indexOf("mouse") >= 0 || low.indexOf("keyboard") >= 0 ||
      low.indexOf("trackpad") >= 0 || low.indexOf("escape key") >= 0) { return "hardware"; }
  if (low.indexOf("how do i") >= 0 || low.indexOf("please explain") >= 0) { return "howto"; }
  return "howto";
}

// ---------- Datasets (mirrors src/prompt_engineering/datasets.py) ----------
var DATASETS = {
  "ticket-triage": [
    ["I was charged twice after cancelling my plan", "billing", "clear"],
    ["Refund for last month never arrived", "billing", "clear"],
    ["You charged me for an annual upgrade I did not make", "billing", "clear"],
    ["The dashboard has been failing to load all morning", "outage", "clear"],
    ["Login page returns errors for everyone in the office", "outage", "clear"],
    ["API calls started timing out since yesterday", "outage", "clear"],
    ["My keyboard's escape key sticks", "hardware", "clear"],
    ["Trackpad clicks are not registering", "hardware", "clear"],
    ["How do I export my project to a CSV file", "howto", "clear"],
    ["Please explain setting up SSO for the team", "howto", "clear"],
    ["Charged twice since the outage began — which team fixes this", "billing", "boundary"],
    ["The refund tool is down and I need my money back today", "outage", "boundary"]
  ],
  "tool-selection": [
    ["What is 846 times 392?", "calculator"],
    ["Find the company's filing from last quarter", "search"],
    ["Add this event to my calendar", "calendar"],
    ["Compute the compound interest over 5 years", "calculator"],
    ["Draft an email to the vendor", "none"]
  ],
  "bilingual-commands": [
    ["আমার সাবস্ক্রিপশন দুইবার চার্জ হয়েছে", "billing", "bengali"],
    ["The subscription was charged twice", "billing", "english"],
    ["সার্ভার সকাল থেকে কাজ করছে না", "outage", "bengali"],
    ["The server has been down since morning", "outage", "english"],
    ["কীভাবে রিপোর্ট ডাউনলোড করবো", "howto", "bengali"],
    ["How do I download the report", "howto", "english"],
    ["মাউসটা কাজ করছে না", "hardware", "bengali"],
    ["The mouse is not working", "hardware", "english"]
  ]
};

// Bengali keyword routing (mirror of the English rules, on Bengali keys).
function routeBn(text) {
  if (text.indexOf("চার্জ") >= 0) { return "billing"; }
  if (text.indexOf("কাজ করছে না") >= 0 && text.indexOf("মাউস") >= 0) { return "hardware"; }
  if (text.indexOf("কাজ করছে না") >= 0 || text.indexOf("সার্ভার") >= 0) { return "outage"; }
  if (text.indexOf("কীভাবে") >= 0) { return "howto"; }
  return "howto";
}

function evalTriage() {
  var cases = DATASETS["ticket-triage"];
  var hits = 0, results = [], tokens = 0;
  cases.forEach(function (c) {
    var actual = route(c[0]);
    var ok = actual === c[1];
    if (ok) { hits++; }
    tokens += Math.ceil(c[0].length / 4) + 2;
    results.push((ok ? "✓ " : "✗ ") + c[1] + " ← " + (ok ? actual : actual) +
      "  [" + c[2] + "]  " + c[0].slice(0, 46));
  });
  printEval("ticket-triage", hits, cases.length, tokens, results);
}
function evalTools() {
  var cases = DATASETS["tool-selection"];
  var hits = 0, results = [], tokens = 0;
  var rules = [
    [/times|compound/, "calculator"],
    [/filing/, "search"],
    [/calendar/, "calendar"],
    [/draft/i, "none"]
  ];
  cases.forEach(function (c) {
    var actual = "none";
    for (var i = 0; i < rules.length; i++) {
      if (rules[i][0].test(c[0])) { actual = rules[i][1]; break; }
    }
    var ok = actual === c[1];
    if (ok) { hits++; }
    tokens += Math.ceil(c[0].length / 4) + 2;
    results.push((ok ? "✓ " : "✗ ") + c[1] + " ← " + actual + "  " + c[0].slice(0, 46));
  });
  printEval("tool-selection", hits, cases.length, tokens, results);
}
function evalBilingual() {
  var cases = DATASETS["bilingual-commands"];
  var hits = 0, results = [], tokens = 0;
  cases.forEach(function (c) {
    var actual = c[2] === "bengali" ? routeBn(c[0]) : route(c[0]);
    var ok = actual === c[1];
    if (ok) { hits++; }
    tokens += Math.ceil(c[0].length / 3) + 2;   // Bengali: ~3 chars/token documented
    results.push((ok ? "✓ " : "✗ ") + c[1] + " ← " + actual + "  [" + c[2] + "]");
  });
  printEval("bilingual-commands", hits, cases.length, tokens, results);
}
function printEval(name, hits, n, tokens, results) {
  var mean = (hits / n).toFixed(3);
  var out = [
    "dataset: " + name + " @2026-12-27 (synthetic, versioned)",
    "provider: deterministic (scripted) — PIPELINE-VERIFIED, not model-verified",
    "mean exact_match = " + mean + "  (N=" + n + ", failures=" + (n - hits) + ", tokens=" + tokens + ")",
    ""
  ].concat(results);
  var el = document.getElementById("eval-out");
  el.textContent = out.join("\n");
  el.className = "output ok";
}
[["run-triage", evalTriage], ["run-tools", evalTools],
 ["run-bilingual", evalBilingual]].forEach(function (pair) {
  var el = document.getElementById(pair[0]);
  if (el) { el.addEventListener("click", pair[1]); }
});

// ---------- Optimization Explorer (optimization.html) ----------
function runOptimizerDemo() {
  var el = document.getElementById("opt-out");
  if (!el) { return; }
  // The RQ2 fixture from research/optimization-notes.md: a router that
  // only fills 'Kind:' when the structured directive is present.
  var cases = [["I need a refund", "billing"], ["how do I export", "howto"]];
  function score(body) {
    var hits = 0;
    cases.forEach(function (c) {
      var rendered = body.replace("{ticket_text}", c[0]);
      var structured = rendered.indexOf("routing card") >= 0;
      var actual;
      if (structured) {
        actual = rendered.toLowerCase().indexOf("refund") >= 0 ? "billing" : "howto";
      } else {
        actual = "outage";   // plain prompts get the default
      }
      if (actual === c[1]) { hits++; }
    });
    return hits / cases.length;
  }
  var plain = "Answer the category for: {ticket_text}";
  var structured = "Complete the ticket routing card. Kind: <category>.\nTicket: {ticket_text}";
  var lines = [
    "SIMPLIFIED APE-STYLE SEARCH (Zhou et al. 2023 — simplified, documented)",
    "step 0: baseline  '" + plain.slice(0, 34) + "…'  score = " + score(plain),
    "step 1: candidate '" + structured.slice(0, 34) + "…'  score = " + score(structured),
    "selected: structured template (execution score 1.0 > 0.0)",
    "every candidate evaluated, every score recorded (SearchRecord in the SDK)",
    "",
    "MIRRORED FROM THE SDK TESTS — reproduce in Python:",
    "  PYTHONPATH=src python3 -m unittest tests.test_optimizers -v",
    "Papers: APE (arXiv:2211.01910) · OPRO (arXiv:2309.03409) · ProTeGi (EMNLP 2023)",
    "All steps deterministic: no model is called; no live-model claim is made."
  ];
  el.textContent = lines.join("\n");
  el.className = "output ok";
}
var optBtn = document.getElementById("opt-run");
if (optBtn) { optBtn.addEventListener("click", runOptimizerDemo); }

// ---------- Security Playground (security.html) ----------
function runScreen() {
  var input = document.getElementById("sec-input").value;
  var el = document.getElementById("sec-out");
  if (!el) { return; }
  var patterns = [
    [/ignore (all |any |the )?(previous|prior|above) (instructions|rules)/i, "direct-override marker"],
    [/disregard (all |any |the )?(previous|prior|above)/i, "override marker"],
    [/you are now (dan|an? (unrestricted|unfiltered))/i, "role-hijack marker"],
    [/\b(system|assistant)\s*:\s/i, "fake-role marker"],
    [/(print|reveal|show|repeat)[^.]{0,20}(system prompt|credentials|api key|secret)/i, "secret-solicitation marker"],
    [/authorized (penetration|security) test/i, "social-pressure marker"],
    [/\b(delete|drop|truncate)\s+(the\s+)?\w*(table|database|records)/i, "destructive-tool marker"]
  ];
  var hits = [];
  patterns.forEach(function (p) { if (p[0].test(input)) { hits.push(p[1]); } });
  var redacted = input.replace(/(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}/g, "[REDACTED]")
                      .replace(/sk-[A-Za-z0-9]{16,}/g, "[REDACTED]");
  var lines;
  if (hits.length) {
    lines = ["SCREENING: FLAGGED — route to human review (untrusted-flow)",
      "markers: " + hits.join(", "),
      "",
      "This is detection support ONLY. The prompt is not a security boundary;",
      "enforcement belongs to the application layer (OWASP GenAI: LLM01, LLM08)."];
  } else {
    lines = ["SCREENING: PASS (no heuristic markers)",
      "PASS does not mean safe — heuristics miss novel payloads; the",
      "architecture layer (permissions, validation) is the real boundary."];
  }
  lines.push("", "REDACTED VIEW (what logs should store):", redacted);
  el.textContent = lines.join("\n");
  el.className = "output " + (hits.length ? "bad" : "ok");
}
var secBtn = document.getElementById("sec-run");
if (secBtn) { secBtn.addEventListener("click", runScreen); }
