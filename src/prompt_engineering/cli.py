"""Command-line interface for the Prompt Engineering SDK.

Operations (Workstream B, G-01):
  list      — registered prompts, versions, aliases
  validate  — check a template file's variables and structure
  render    — render a registered prompt with supplied values
  diff      — compare two prompt versions
  lineage   — show a version's ancestry chain
  estimate  — token estimate + context budget for a template file

The CLI is deliberately stdlib-only (argparse). Evaluation, optimization,
and benchmark commands arrive with their workstreams (E/D) and register
subcommands on the same parser.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .registry import PromptVersion, Registry, RegistryError
from .templates import PromptTemplate, TemplateError
from .templates.token_estimate import context_budget, estimate_tokens


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt-engineering",
        description="Offline-first prompt engineering SDK "
                    "(templates, registry, evaluation, optimization)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="list registered prompts")

    v = sub.add_parser("validate", help="validate a template file")
    v.add_argument("file", help="path to a .md or .txt template body")

    r = sub.add_parser("render", help="render a registered prompt")
    r.add_argument("--id", required=True, help="prompt id")
    r.add_argument("--version", default=None, help="version (default: latest)")
    r.add_argument("--set", action="append", default=[], metavar="VAR=VALUE",
                   help="variable binding (repeatable)")

    d = sub.add_parser("diff", help="diff two prompt versions")
    d.add_argument("--id", required=True)
    d.add_argument("--old", required=True)
    d.add_argument("--new", required=True)

    l = sub.add_parser("lineage", help="show a version's ancestry")
    l.add_argument("--id", required=True)
    l.add_argument("--version", required=True)

    e = sub.add_parser("estimate", help="token estimate for a template file")
    e.add_argument("file")
    e.add_argument("--window", type=int, default=8192,
                   help="context window for budget arithmetic")
    e.add_argument("--reserve", type=int, default=1024,
                   help="tokens reserved for output")
    e.add_argument("--var", action="append", default=[], metavar="VAR=VALUE",
                   help="sample variable binding for accurate estimates")

    return parser


def _load_registry(path: Path) -> Registry:
    return Registry.load(path)


def cmd_list(args, reg: Registry) -> int:
    if not reg.prompts:
        print("registry empty (no prompts registered)")
        return 0
    by_id = {}
    for key in reg.prompts:
        pid, ver = key.split("@")
        by_id.setdefault(pid, []).append(ver)
    for pid in sorted(by_id):
        versions = ", ".join(sorted(by_id[pid]))
        aliases = ", ".join(a for a, t in reg.aliases.items()
                            if t.startswith(pid + "@"))
        line = f"{pid}  [{versions}]"
        if aliases:
            line += f"  aliases: {aliases}"
        print(line)
    return 0


def cmd_validate(args) -> int:
    body = Path(args.file).read_text(encoding="utf-8")
    try:
        t = PromptTemplate(body=body)
    except TemplateError as exc:
        print(f"INVALID: {exc}")
        return 1
    print(f"VALID template with {len(t.variables)} variable(s): "
          + ", ".join(t.variables))
    est = estimate_tokens(body)
    print(f"estimated tokens: {est.tokens} ({est.method})")
    return 0


def cmd_render(args, reg: Registry) -> int:
    try:
        entry = reg.get(args.id, args.version)
    except RegistryError as exc:
        print(f"ERROR: {exc}")
        return 1
    values = {}
    for pair in args.set:
        if "=" not in pair:
            print(f"ERROR: --set expects VAR=VALUE, got {pair!r}")
            return 1
        k, v = pair.split("=", 1)
        values[k] = v
    try:
        print(entry.render(**values))
    except TemplateError as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


def cmd_diff(args, reg: Registry) -> int:
    try:
        lines = reg.diff(args.id, args.old, args.new)
    except RegistryError as exc:
        print(f"ERROR: {exc}")
        return 1
    print("\n".join(lines) if lines else "(no body changes)")
    return 0


def cmd_lineage(args, reg: Registry) -> int:
    try:
        chain = reg.lineage(args.id, args.version)
    except RegistryError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(" → ".join(chain))
    return 0


def cmd_estimate(args) -> int:
    body = Path(args.file).read_text(encoding="utf-8")
    for pair in args.var:
        if "=" in pair:
            k, v = pair.split("=", 1)
            body = body.replace("{" + k + "}", v)
    est = estimate_tokens(body)
    budget = context_budget(args.window, args.reserve, [body])
    print(json.dumps({
        "tokens_estimated": est.tokens,
        "characters": est.characters,
        "method": est.method,
        "window": budget["window"],
        "headroom": budget["headroom"],
        "fits": budget["fits"],
    }, indent=2))
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    # Registry lives beside the repo root by default (not required).
    reg_path = Path("registry.json")
    reg = _load_registry(reg_path) if reg_path.exists() else Registry()

    if args.command == "list":
        return cmd_list(args, reg)
    if args.command == "validate":
        return cmd_validate(args)
    if args.command == "render":
        return cmd_render(args, reg)
    if args.command == "diff":
        return cmd_diff(args, reg)
    if args.command == "lineage":
        return cmd_lineage(args, reg)
    if args.command == "estimate":
        return cmd_estimate(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
