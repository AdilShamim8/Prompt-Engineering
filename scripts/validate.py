#!/usr/bin/env python3
"""Validation checks for the Prompt-Engineering repository.

Runs on the Python standard library alone (3.8+), per the no-dependencies
scope decision in ROADMAP.md.

Checks:
  1. LINKS    - every relative Markdown link in every .md file resolves
                to an existing file (URL-decoded, anchors stripped)
  2. H1       - every content file in a subdirectory starts with an H1
  3. INDEX    - every content file is listed in its directory's README
                (every subdirectory that has a README.md)
  4. COVERAGE - every advanced guide and interview-prep file is
                referenced by CURRICULUM.md
  5. ANCHORS  - every intra-repository link with an #anchor matches a
                heading in the target file (GitHub slug rules)

Usage:  python scripts/validate.py [--root PATH]
Exit code 0 = all checks pass; 1 = failures (printed with file:line).
"""

import argparse
import re
import sys
import urllib.parse
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
H1_RE = re.compile(r"^# \S")

EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "irc://")


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        yield path


def check_links(root: Path, report: list):
    """Every relative link in every .md file must resolve to a file."""
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8", errors="replace")
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for target in LINK_RE.findall(line):
                if target.startswith(EXTERNAL_PREFIXES):
                    continue
                if target.startswith("#"):
                    continue
                decoded = urllib.parse.unquote(target.split("#")[0].strip())
                if not decoded:
                    continue
                resolved = (path.parent / decoded).resolve()
                if not resolved.exists():
                    report.append(
                        f"BROKEN LINK {path.relative_to(root)}:{lineno} -> {target}"
                    )


def check_h1(root: Path, report: list):
    """Every content file in any content directory must open with an H1 title.

    Applies to every .md file inside a subdirectory except README.md files
    (indexes may use their own conventions)."""
    for path in iter_markdown(root):
        rel = path.relative_to(root)
        if len(rel.parts) < 2:
            continue  # root-level files (README, CURRICULUM, ...) are exempt
        if rel.name == "README.md":
            continue
        first_line = path.read_text(encoding="utf-8", errors="replace").lstrip().splitlines()
        if not first_line or not H1_RE.match(first_line[0]):
            report.append(f"MISSING H1 {rel}")


def check_index(root: Path, report: list):
    """Content files must be linked from their directory's README.

    Applies to every subdirectory that contains a README.md (directories
    without an index file, such as glossary/ or docs/, are skipped)."""
    for directory in sorted(d for d in root.iterdir() if d.is_dir()):
        if directory.name.startswith("."):
            continue
        index = directory / "README.md"
        if not index.exists():
            continue
        index_text = index.read_text(encoding="utf-8", errors="replace")
        for md in sorted(directory.glob("*.md")):
            if md.name == "README.md":
                continue
            encoded = urllib.parse.quote(md.name)
            if md.name not in index_text and encoded not in index_text:
                report.append(
                    f"NOT INDEXED {md.relative_to(root)} "
                    f"(not linked from {index.relative_to(root)})"
                )


def check_curriculum_coverage(root: Path, report: list):
    """Every advanced guide and interview-prep file must be in CURRICULUM.md."""
    curriculum = root / "CURRICULUM.md"
    if not curriculum.exists():
        report.append("MISSING CURRICULUM.md at repository root")
        return
    text = curriculum.read_text(encoding="utf-8", errors="replace")
    for directory in (root / "Advanced Prompt Engineering Techniques",
                      root / "interview-prep"):
        if not directory.exists():
            report.append(f"MISSING DIRECTORY {directory.relative_to(root)}")
            continue
        for md in sorted(directory.glob("*.md")):
            if md.name == "README.md":
                continue
            encoded = urllib.parse.quote(md.name)
            if md.name not in text and encoded not in text:
                report.append(
                    f"NOT IN CURRICULUM {md.relative_to(root)} "
                    f"(no reference in CURRICULUM.md)"
                )


MD_LINK_RE = re.compile(r"(!?)\[[^\]]*\]\(([^)]+)\)")


def github_slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation (keep word
    characters and hyphens), spaces become hyphens."""
    out = []
    for ch in heading.strip().lower():
        if ch.isalnum() or ch in "-_":
            out.append(ch)
        elif ch == " ":
            out.append("-")
    return "".join(out)


def extract_heading_slugs(path: Path) -> list:
    """All heading anchors a GitHub-rendered page of this file would have."""
    slugs = []
    in_fence = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            slugs.append(github_slug(m.group(1)))
    return slugs


def check_anchors(root: Path, report: list):
    """Every intra-repository link with an #anchor must match a heading in
    the target file (same-page anchors check against the linking file)."""
    cache = {}

    def slugs_for(path: Path):
        key = path.resolve()
        if key not in cache:
            cache[key] = extract_heading_slugs(path)
        return cache[key]

    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8", errors="replace")
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for is_image, target in MD_LINK_RE.findall(line):
                if is_image or target.startswith(EXTERNAL_PREFIXES):
                    continue
                if "#" not in target:
                    continue
                path_part, anchor = target.split("#", 1)
                if not anchor:
                    continue
                anchor = urllib.parse.unquote(anchor.strip())
                if path_part:
                    decoded = urllib.parse.unquote(path_part.strip())
                    resolved = (path.parent / decoded).resolve()
                    if not resolved.exists():
                        continue  # broken file link: reported by LINKS check
                    slugs = slugs_for(resolved)
                else:
                    slugs = slugs_for(path)
                if anchor not in slugs:
                    report.append(
                        f"BROKEN ANCHOR {path.relative_to(root)}:{lineno} "
                        f"-> {target}"
                    )


CHECKS = [
    ("LINKS", check_links),
    ("H1", check_h1),
    ("INDEX", check_index),
    ("COVERAGE", check_curriculum_coverage),
    ("ANCHORS", check_anchors),
]


def main():
    parser = argparse.ArgumentParser(description="Validate repository consistency")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()
    root = Path(args.root).resolve()

    failures = 0
    for name, fn in CHECKS:
        report = []
        try:
            fn(root, report)
        except Exception as exc:  # a crashing check is a failed check
            report.append(f"CHECK ERROR {name}: {exc}")
        status = "PASS" if not report else "FAIL"
        print(f"[{status}] {name} ({len(report)} problem(s))")
        for line in report:
            print(f"    {line}")
        failures += len(report)

    if failures:
        print(f"\n{failures} problem(s) found. Fix before committing.")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
