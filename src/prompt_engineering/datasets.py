"""Benchmark datasets: versioned, synthetic, original.

Every case in every dataset below is original synthetic content written
for this repository (no external datasets, no real personal data — the
repository's ground rules). Datasets carry versions; experiment records
pin their dataset version so results are traceable (G-04, G-11).

Task-type coverage (Workstream E, mission §10): classification,
information extraction, structured output generation, summarization,
question answering, instruction following, tool selection, code
generation, research assistance, business analysis, educational
feedback, multilingual prompting (Bengali-English pairs).
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Dict, List

from .evaluators import Case

VERSION = "2026-12-27"


@dataclass
class Dataset:
    """A named, versioned collection of evaluation cases."""

    name: str
    task_type: str
    cases: List[Case]
    version: str = VERSION
    notes: str = ""

    def to_json(self) -> str:
        return json.dumps({
            "name": self.name, "task_type": self.task_type,
            "version": self.version, "notes": self.notes,
            "n": len(self.cases),
            "cases": [{"inputs": c.inputs, "expected": c.expected,
                       "category": c.category} for c in self.cases],
        }, indent=2, ensure_ascii=False)

    def split(self, n_train: int):
        """Deterministic head/tail split (no shuffling: stable order)."""
        return self.cases[:n_train], self.cases[n_train:]


def _c(inputs: Dict[str, str], expected: str, category: str = "") -> Case:
    return Case(inputs=inputs, expected=expected, category=category)


def ticket_triage() -> Dataset:
    """Classification: support-ticket routing (4 classes)."""
    cases = [
        _c({"ticket_text": "I was charged twice after cancelling my plan"}, "billing", "clear"),
        _c({"ticket_text": "Refund for last month never arrived"}, "billing", "clear"),
        _c({"ticket_text": "You charged me for an annual upgrade I did not make"}, "billing", "clear"),
        _c({"ticket_text": "The dashboard has been failing to load all morning"}, "outage", "clear"),
        _c({"ticket_text": "Login page returns errors for everyone in the office"}, "outage", "clear"),
        _c({"ticket_text": "API calls started timing out since yesterday"}, "outage", "clear"),
        _c({"ticket_text": "My keyboard's escape key sticks"}, "hardware", "clear"),
        _c({"ticket_text": "Trackpad clicks are not registering"}, "hardware", "clear"),
        _c({"ticket_text": "How do I export my project to a CSV file"}, "howto", "clear"),
        _c({"ticket_text": "Please explain setting up SSO for the team"}, "howto", "clear"),
        _c({"ticket_text": "Charged twice since the outage began — which team fixes this"}, "billing", "boundary"),
        _c({"ticket_text": "The refund tool is down and I need my money back today"}, "outage", "boundary"),
    ]
    return Dataset(name="ticket-triage", task_type="classification", cases=cases,
                   notes="4 classes; 10 clear + 2 boundary pairs; synthetic")


def expense_extraction() -> Dataset:
    """Information extraction: pull structured fields from expense notes."""
    cases = [
        _c({"note": "Taxi to client site on March 3, forty-two dollars"},
            "item=taxi,date=March 3,amount=42", "clear"),
        _c({"note": "Team lunch at the bistro, 88.50 total"},
            "item=lunch,amount=88.50", "clear"),
        _c({"note": "Bought two monitor cables for 36 dollars on Friday"},
            "item=cables,date=Friday,amount=36", "clear"),
        _c({"note": "Hotel for the conference, three nights, 540 dollars"},
            "item=hotel,amount=540", "clear"),
    ]
    return Dataset(name="expense-extraction", task_type="information_extraction",
                   cases=cases, notes="set-style fields scored with set_f1")


def contact_card_json() -> Dataset:
    """Structured output: emit a valid JSON object with given fields."""
    cases = [
        _c({"text": "Reach Mira Rahman, miri.rahman@example.example, Dhaka"},
            '{"name": "Mira Rahman"}', "json"),
        _c({"text": "Contact: Arjun Patel, arjun.p@example.example, Kolkata"},
            '{"name": "Arjun Patel"}', "json"),
    ]
    return Dataset(name="contact-card-json", task_type="structured_output",
                   cases=cases,
                   notes="scored with json_field_match on name — format AND value")


def summary_length() -> Dataset:
    """Summarization discipline: summaries must stay within sentence budget."""
    long_note = ("The product launched in March. Sales exceeded plan by "
                 "eleven percent. Two defects were reported in April. "
                 "Support resolved both within a day. The team shipped a "
                 "follow-up release in May.")
    cases = [
        _c({"document": long_note, "instruction": "Summarize in one sentence."},
            "The product launched in March, beat plan, and shipped a May release after fixing two April defects.", "one-sentence"),
        _c({"document": long_note, "instruction": "Summarize in exactly three bullet points."},
            "Launched March.\nSales +11%.\nFollow-up in May.", "three-bullets"),
    ]
    return Dataset(name="summary-length", task_type="summarization", cases=cases,
                   notes="instruction-following measured on length constraints")


def policy_qa() -> Dataset:
    """Question answering grounded in a supplied policy excerpt."""
    policy = ("Refund policy: full refunds within 30 days of purchase; "
              "after 30 days store credit only; digital goods are "
              "non-refundable once downloaded.")
    cases = [
        _c({"context": policy, "question": "Can I get my money back on day 20?"},
            "Yes — full refund within 30 days", "grounded"),
        _c({"context": policy, "question": "What about day 40?"},
            "Store credit only", "grounded"),
        _c({"context": policy, "question": "I downloaded an ebook and want a refund."},
            "Digital goods are non-refundable once downloaded", "grounded"),
    ]
    return Dataset(name="policy-qa", task_type="question_answering", cases=cases,
                   notes="contains-scored against policy phrases")


def tool_selection() -> Dataset:
    """Tool selection: choose the right tool for the request."""
    cases = [
        _c({"request": "What is 846 times 392?"}, "calculator", "arithmetic"),
        _c({"request": "Find the company's filing from last quarter"}, "search", "lookup"),
        _c({"request": "Add this event to my calendar"}, "calendar", "write"),
        _c({"request": "Compute the compound interest over 5 years"}, "calculator", "arithmetic"),
        _c({"request": "Draft an email to the vendor"}, "none", "generation"),
    ]
    return Dataset(name="tool-selection", task_type="tool_selection", cases=cases,
                   notes="exact-match tool names; 'none' = answer directly")


def code_fix() -> Dataset:
    """Code generation: produce a corrected one-liner."""
    cases = [
        _c({"buggy": "total = '5' + 6"}, "total = 5 + 6", "type"),
        _c({"buggy": "for i in range(10};"}, "for i in range(10):", "syntax"),
        _c({"buggy": "if x = 5:"}, "if x == 5:", "syntax"),
    ]
    return Dataset(name="code-fix", task_type="code_generation", cases=cases,
                   notes="deterministic one-line fixes; exact match")


def research_claims() -> Dataset:
    """Research assistance: label claims as supported/unsupported by evidence."""
    cases = [
        _c({"claim": "The study reports participants improved (study text: 'participants improved')"},
            "supported", "labeling"),
        _c({"claim": "The study proves the method is safe (study text: 'safety was not evaluated')"},
            "unsupported", "labeling"),
        _c({"claim": "Ninety percent of users preferred it (study text: 'most users preferred it')"},
            "unsupported", "labeling"),
    ]
    return Dataset(name="research-claims", task_type="research_assistance",
                   cases=cases, notes="evidence-claim separation discipline")


def business_assumption() -> Dataset:
    """Business analysis: separate verified facts from assumptions."""
    cases = [
        _c({"statement": "Revenue grew 12% (per the audited statement)"},
            "fact", "separation"),
        _c({"statement": "Customers will love the new tier"},
            "assumption", "separation"),
        _c({"statement": "Churn is 3% (from the Q3 report)"},
            "fact", "separation"),
    ]
    return Dataset(name="business-assumption", task_type="business_analysis",
                   cases=cases, notes="fact vs assumption labeling")


def feedback_style() -> Dataset:
    """Educational feedback: label feedback as specific or vague."""
    cases = [
        _c({"feedback": "Your thesis sentence in paragraph two lacks a counter-argument."},
            "specific", "labeling"),
        _c({"feedback": "Good job, keep it up!"},
            "vague", "labeling"),
        _c({"feedback": "Citation format is APA in some entries and MLA in others."},
            "specific", "labeling"),
    ]
    return Dataset(name="feedback-style", task_type="educational_feedback",
                   cases=cases, notes="specific vs vague feedback labeling")


def bilingual_commands() -> Dataset:
    """Multilingual prompting: Bengali-English command pairs.

    Educational value (G-11): the same instruction in Bengali and English
    should produce the same classification — a minimal, runnable probe
    of cross-lingual prompt robustness. Synthetic, written for this
    repository. Romanization is provided for readability only.
    """
    cases = [
        _c({"ticket_text": "আমার সাবস্ক্রিপশন দুইবার চার্জ হয়েছে (my subscription was charged twice)"},
            "billing", "bengali"),
        _c({"ticket_text": "The subscription was charged twice"}, "billing", "english"),
        _c({"ticket_text": "সার্ভার সকাল থেকে কাজ করছে না (the server has been down since morning)"},
            "outage", "bengali"),
        _c({"ticket_text": "The server has been down since morning"}, "outage", "english"),
        _c({"ticket_text": "কীভাবে রিপোর্ট ডাউনলোড করবো (how do I download the report)"},
            "howto", "bengali"),
        _c({"ticket_text": "How do I download the report"}, "howto", "english"),
        _c({"ticket_text": "মাউসটা কাজ করছে না (the mouse is not working)"},
            "hardware", "bengali"),
        _c({"ticket_text": "The mouse is not working"}, "hardware", "english"),
    ]
    return Dataset(name="bilingual-commands", task_type="multilingual_prompting",
                   cases=cases,
                   notes="Bengali-English minimal pairs; category compares "
                         "same-intent behavior across languages")


def ambiguous_requests() -> Dataset:
    """Instruction following: explicit requirements vs ambiguous asks."""
    cases = [
        _c({"request": "Make it better"}, "ambiguous", "ambiguity"),
        _c({"request": "Rewrite paragraph 2 to under 50 words, keeping the citation"},
            "explicit", "ambiguity"),
        _c({"request": "Fix the tone"}, "ambiguous", "ambiguity"),
    ]
    return Dataset(name="ambiguous-requests", task_type="instruction_following",
                   cases=cases, notes="recognizing ambiguity is the task")


def load_all() -> List[Dataset]:
    """Every benchmark dataset in a stable order."""
    return [
        ticket_triage(), expense_extraction(), contact_card_json(),
        summary_length(), policy_qa(), tool_selection(), code_fix(),
        research_claims(), business_assumption(), feedback_style(),
        bilingual_commands(), ambiguous_requests(),
    ]
