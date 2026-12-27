/* Prompt Library Explorer — static catalog of the repository's collections.
   Filenames mirror the real repository tree; links target the GitHub-rendered
   Markdown sources. */
"use strict";

var REPO_BASE = "https://github.com/AdilShamim8/Prompt-Engineering/blob/main/";

var CATALOG = [
  { c: "beginners", t: "Prompt Engineering for Beginners", u: "AI Prompt for Beginners/Prompt Engineering for Beginners.md",
    p: "The full foundations curriculum: anatomy, techniques, worked examples, pitfalls" },
  { c: "business", t: "Business Presentations & Storytelling", u: "AI Prompt for Business/Business Presentations & Storytelling Prompts.md",
    p: "Structure narratives and executive-ready presentations" },
  { c: "business", t: "Customer Success & Retention", u: "AI Prompt for Business/Customer Success & Retention Prompts.md",
    p: "Retention analysis, health scoring, outreach drafts" },
  { c: "business", t: "Business main guide", u: "AI Prompt for Business/AI Prompt Engineering for Business.md",
    p: "The collection's index and business prompting playbook" },
  { c: "datascience", t: "Code Review & Validation", u: "AI Prompt for Data Scientists & ML Engineers/Code Review & Validation Prompts.md",
    p: "Validate generated code, catch data leakage, require reproducible methodology" },
  { c: "datascience", t: "Data Leakage Prevention & Validation", u: "AI Prompt for Data Scientists & ML Engineers/Data Leakage Prevention & Validation Prompts.md",
    p: "Leakage audits, split hygiene, validation discipline" },
  { c: "datascience", t: "Data Visualization", u: "AI Prompt for Data Scientists & ML Engineers/Data Visualization Prompts.md",
    p: "Chart design, honest axes, audience-appropriate encoding" },
  { c: "researchers", t: "Citation Verification & Literature Integrity", u: "AI Prompts For Researchers/Citation Verification & Literature Integrity Prompts.md",
    p: "Prevent fabricated citations; verify sources; evidence-vs-hypothesis separation" },
  { c: "researchers", t: "Academic Writing & Revision", u: "AI Prompts For Researchers/Academic Writing & Revision Prompts.md",
    p: "Structured revision passes with section-level constraints" },
  { c: "researchers", t: "Researchers main guide", u: "AI Prompts For Researchers/AI Prompts For Researchers.md",
    p: "The collection's research-prompting playbook" },
  { c: "students", t: "Exam Preparation", u: "AI Prompts For Students/Exam Preparation Prompts.md",
    p: "Active recall practice, spaced review schedules" },
  { c: "students", t: "Academic Integrity & AI Prompts", u: "AI Prompts For Students/Academic Integrity & AI Prompts.md",
    p: "Use AI to learn, not to substitute assessment" },
  { c: "teachers", t: "Assessment & Feedback", u: "AI Prompts For Teachers/Assessment & Feedback Prompts.md",
    p: "Rubric-anchored feedback that supports, not replaces, judgment" },
  { c: "teachers", t: "AI Literacy for Students", u: "AI Prompts For Teachers/AI Literacy for Students Prompts.md",
    p: "Teach how models work and fail" },
  { c: "teachers", t: "Accessibility & Inclusive Design", u: "AI Prompts For Teachers/Accessibility & Inclusive Design Prompts.md",
    p: "Inclusive materials and accessible formats" },
  { c: "hr", t: "Compensation & Benefits Communication", u: "AI Prompts for Human Resources (HR)/Compensation & Benefits Communication Prompts.md",
    p: "Clear, compliant benefits messaging" },
  { c: "hr", t: "Employee Relations & Conflict Resolution", u: "AI Prompts for Human Resources (HR)/Employee Relations & Conflict Resolution Prompts.md",
    p: "Synthetic scenarios, human oversight, fairness discipline" },
  { c: "hr", t: "HR main guide", u: "AI Prompts for Human Resources (HR)/AI Prompts for Human Resources (HR).md",
    p: "The collection's HR prompting playbook with fairness rules" },
  { c: "marketing", t: "Crisis Communications & PR", u: "AI Prompts for Marketing & Communications/Crisis Communications & PR Prompts.md",
    p: "Holding statements, escalation discipline, no fabricated claims" },
  { c: "marketing", t: "Email & Lifecycle Marketing", u: "AI Prompts for Marketing & Communications/Email & Lifecycle Marketing Prompts.md",
    p: "Segment-aware lifecycle copy with factual constraints" }
];

function renderLibrary() {
  var q = (document.getElementById("lib-search").value || "").toLowerCase();
  var c = document.getElementById("lib-filter").value;
  var rows = CATALOG.filter(function (e) {
    var matchC = c === "all" || e.c === c;
    var matchQ = !q || e.p.toLowerCase().indexOf(q) >= 0 ||
      e.t.toLowerCase().indexOf(q) >= 0;
    return matchC && matchQ;
  });
  var lines = [rows.length + " prompt file(s) matched; links open the Markdown source on GitHub:", ""];
  rows.forEach(function (e) {
    lines.push("[" + e.t + "]  (" + e.c + ")");
    lines.push("   " + e.p);
    lines.push("   " + REPO_BASE + encodeURI(e.u).replace(/%20/g, "%20"));
    lines.push("");
  });
  document.getElementById("lib-out").textContent = lines.join("\n");
}
var libBtn = document.getElementById("lib-run");
if (libBtn) {
  libBtn.addEventListener("click", renderLibrary);
  renderLibrary();   // initial render
}
