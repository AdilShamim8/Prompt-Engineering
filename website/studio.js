/* Prompt Engineering Studio — vanilla JS, no build, no network, no keys.
   The client-side sibling of the Python SDK: same discipline (variable
   validation, token estimation, honest labels), running in the browser. */
"use strict";

// ---------- Tab navigation (index.html) ----------
document.querySelectorAll(".tab").forEach(function (tab) {
  tab.addEventListener("click", function () {
    document.querySelectorAll(".tab").forEach(function (t) {
      var active = t === tab;
      t.classList.toggle("is-active", active);
      t.setAttribute("aria-selected", active ? "true" : "false");
    });
    document.querySelectorAll(".panel").forEach(function (p) {
      var show = p.id === "panel-" + tab.dataset.panel;
      p.classList.toggle("is-hidden", !show);
      if (show) { p.hidden = false; } else { p.hidden = true; }
    });
  });
});

// ---------- Shared: variable extraction & token estimate ----------
function extractVars(text) {
  var names = {};
  var re = /\{([a-zA-Z_][a-zA-Z0-9_]*)\}/g, m;
  while ((m = re.exec(text)) !== null) { names[m[1]] = true; }
  return Object.keys(names);
}
function parseVarLines(text) {
  var out = {};
  text.split("\n").forEach(function (line) {
    var i = line.indexOf("=");
    if (i > 0) { out[line.slice(0, i).trim()] = line.slice(i + 1).trim(); }
  });
  return out;
}
function estimateTokens(text) { return Math.max(1, Math.ceil(text.length / 4)); }

// ---------- Prompt Builder ----------
function renderBuilder(validateOnly) {
  var role = document.getElementById("b-role").value.trim();
  var task = document.getElementById("b-task").value.trim();
  var context = document.getElementById("b-context").value.trim();
  var contract = document.getElementById("b-contract").value.trim();
  var examples = document.getElementById("b-examples").value.trim();
  var varLines = document.getElementById("b-vars").value;
  var out = document.getElementById("b-output");

  // Assemble the five components in the canonical order.
  var parts = [];
  if (role) { parts.push(role); }
  if (task) { parts.push(task); }
  if (context) { parts.push("Context:\n" + context); }
  if (examples) { parts.push("Examples:\n" + examples); }
  if (contract) { parts.push("Output contract:\n" + contract); }
  var prompt = parts.join("\n\n");

  // Validate: variables referenced vs. declared, mirroring the SDK.
  var referenced = extractVars(task + " " + context + " " + contract);
  var declared = parseVarLines(varLines);
  var problems = [];
  var missing = referenced.filter(function (v) { return !(v in declared); });
  if (missing.length) { problems.push("missing variable value(s): " + missing.join(", ")); }
  var unused = Object.keys(declared).filter(function (v) { return referenced.indexOf(v) < 0; });
  if (unused.length) { problems.push("declared but unreferenced: " + unused.join(", ") + " (typo or dead data)"); }

  var report = [];
  report.push("VALIDATION " + (problems.length ? "FAILED" : "PASSED"));
  problems.forEach(function (p) { report.push("  ! " + p); });
  report.push("components: " + [role && "role", task && "task", context && "context",
    examples && "examples", contract && "contract"].filter(Boolean).join(", "));
  report.push("variables referenced: " + (referenced.join(", ") || "(none)"));
  if (!validateOnly) {
    report.push("");
    report.push("RENDERED PROMPT (estimated " + estimateTokens(prompt) + " tokens):");
    report.push(prompt);
    var rendered = prompt;
    referenced.forEach(function (v) {
      rendered = rendered.split("{" + v + "}").join(declared[v] || "{" + v + "}");
    });
    if (Object.keys(declared).length) {
      report.push("");
      report.push("AFTER SUBSTITUTION (estimated " + estimateTokens(rendered) + " tokens):");
      report.push(rendered);
    }
  }
  out.textContent = report.join("\n");
  out.className = "output " + (problems.length ? "bad" : "ok");
}
["b-render", "b-validate"].forEach(function (id) {
  var el = document.getElementById(id);
  if (el) { el.addEventListener("click", function () { renderBuilder(id === "b-validate"); }); }
});

// ---------- Token & Cost Estimator ----------
function runEstimator() {
  var a = document.getElementById("est-a").value;
  var b = document.getElementById("est-b").value;
  var price = parseFloat(document.getElementById("est-price").value) || 0;
  var volume = parseInt(document.getElementById("est-volume").value, 10) || 0;
  var ta = estimateTokens(a), tb = estimateTokens(b);
  var costA = ta / 1e6 * price, costB = tb / 1e6 * price;
  var lines = [
    "ESTIMATES (chars/4 heuristic — labeled estimates, not tokenizer counts):",
    "  Prompt A: " + a.length + " chars ≈ " + ta + " tokens",
    "  Prompt B: " + b.length + " chars ≈ " + tb + " tokens",
    "  delta: " + (tb - ta) + " tokens (" + (tb - ta >= 0 ? "+" : "") + (tb - ta) + ")",
    "",
    "COST MODEL (your assumed price/volume — no live pricing API is consulted):",
    "  per-call A/B: $" + costA.toFixed(6) + " / $" + costB.toFixed(6),
    "  monthly @ " + volume.toLocaleString() + " completions:",
    "    A: $" + (costA * volume).toFixed(2) + "   B: $" + (costB * volume).toFixed(2),
    "    delta: $" + ((costB - costA) * volume).toFixed(2) + "/month",
    "",
    "PER-RESOLUTION VIEW (the decision-guide lesson): a longer prompt is",
    "cheaper than a retry — cost per resolution = attempts × tokens.",
    "If B cuts attempts from 3.0 to 1.2, B wins despite " + (tb - ta) + " extra tokens."
  ];
  document.getElementById("est-out").textContent = lines.join("\n");
}
var estBtn = document.getElementById("est-run");
if (estBtn) { estBtn.addEventListener("click", runEstimator); }
