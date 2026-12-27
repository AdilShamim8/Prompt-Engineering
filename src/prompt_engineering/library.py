"""SDK ingestion of the repository's curated prompt collections.

Workstream C (G-12): the domain collections are curated Markdown with
rich prose metadata (Purpose / Use Case / Limitations & verification
lines per prompt). This module parses that metadata into SDK registry
entries so curated prompts become loadable, renderable, versioned assets
without rewriting the collections: the Markdown stays the source of
truth, the ingestion reads it.

Supported per-prompt fields (all already in the collections' house
style): id, title, purpose, use-case, limitations, template (the
prompt text itself, with [PLACEHOLDER] bracket variables).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

# Bracket placeholders: [DESCRIBE ...] / [N] / [paste table]
_PLACEHOLDER_RE = re.compile(r"\[([A-Z][A-Z0-9 _&/-]*|[a-z0-9]+)\]")


@dataclass
class CuratedPrompt:
    """One prompt parsed from a collection file."""

    collection: str
    file: str
    number: str           # "1", "2", ...
    title: str            # "Churn Signal Review"
    purpose: str = ""
    use_case: str = ""
    limitations: str = ""
    prompt_text: str = ""
    placeholders: List[str] = None  # type: ignore

    def __post_init__(self) -> None:
        if self.placeholders is None:
            found = _PLACEHOLDER_RE.findall(self.prompt_text)
            seen: List[str] = []
            for name in found:
                key = name.strip().split()[0].lower() if name.strip() else name
                if key not in seen:
                    seen.append(key)
            self.placeholders = seen

    def registry_id(self) -> str:
        slug = re.sub(r"[^a-z0-9]+", "-", self.title.lower()).strip("-")
        return f"{self.collection}-{self.number}-{slug}"[:60]


def parse_collection_file(path: Path, collection: str) -> List[CuratedPrompt]:
    """Parse one collection Markdown file into its CuratedPrompts."""
    text = path.read_text(encoding="utf-8")
    prompts: List[CuratedPrompt] = []
    # Sections are "## N. Title" (numbered prompts) followed by fields.
    # Anchor the first heading so a file that opens with its first
    # prompt (no leading intro) still splits correctly.
    sections = re.split(r"(?:^|\n)(?=## \d+\. )", text)
    for section in sections[1:]:   # [0] is the file header/intro
        header = re.match(r"## (\d+)\. (.+)", section)
        if not header:
            continue
        number, title = header.group(1), header.group(2).strip()
        purpose = _extract_field(section, "Purpose")
        use_case = _extract_field(section, "Use Case")
        limitations = _extract_field(section, "Limitations & verification") or \
            _extract_field(section, "Limitations")
        prompt_text = _extract_prompt_block(section)
        prompts.append(CuratedPrompt(
            collection=collection, file=path.name, number=number,
            title=title, purpose=purpose, use_case=use_case,
            limitations=limitations, prompt_text=prompt_text))
    return prompts


def _extract_field(section: str, field: str) -> str:
    m = re.search(r"\*\*" + re.escape(field) + r":?\*\*\s*(.+)", section)
    return m.group(1).strip() if m else ""


def _extract_prompt_block(section: str) -> str:
    """The prompt text: the first blockquote or fenced block after 'Prompt:'."""
    m = re.search(r"\*\*Prompt:\*\*\s*\n((?:>.*\n?)+)", section)
    if m:
        lines = [re.sub(r"^>\s?", "", ln) for ln in m.group(1).splitlines()]
        return "\n".join(lines).strip()
    m = re.search(r"\*\*Prompt:\*\*\s*\n```(?:\w+)?\n(.*?)```", section, re.S)
    if m:
        return m.group(1).strip()
    return ""


def load_collections(root: Path,
                     names: Optional[List[str]] = None) -> List[CuratedPrompt]:
    """Parse every collection file (or the named subset) under root."""
    default = [
        ("AI Prompt for Business", "business"),
        ("AI Prompt for Data Scientists & ML Engineers", "datascience"),
        ("AI Prompts For Researchers", "researchers"),
        ("AI Prompts For Students", "students"),
        ("AI Prompts For Teachers", "teachers"),
        ("AI Prompts for Human Resources (HR)", "hr"),
        ("AI Prompts for Marketing & Communications", "marketing"),
    ]
    pairs = [(d, c) for d, c in ([(n, n) for n in names] if names else default)]
    out: List[CuratedPrompt] = []
    for dirname, coll in pairs:
        d = root / dirname
        if not d.exists():
            continue
        for md in sorted(d.glob("*.md")):
            if md.name == "README.md" or md.stem == dirname:
                continue   # skip indexes and the collection main guide
            out.extend(parse_collection_file(md, coll))
    return out
