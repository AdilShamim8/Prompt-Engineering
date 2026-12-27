"""Prompt registry: immutable versions, content hashing, lineage, rollback.

Implements the discipline the Prompt Versioning guide teaches (§ "The
Prompt Lifecycle"): every registered prompt version is frozen, hashed
(SHA-256 over canonical fields), addressable by ID or alias, and carries
its parent lineage so experiments and releases can be audited.

Registry entries are dataclass instances kept in memory and persisted to
JSON on disk (``registry.json``); the store is append-only — registering
the same content twice under the same version raises, and nothing is
ever mutated in place (G-02).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Dict, List, Optional

from .templates import PromptTemplate, TemplateError

# Fields included in the content hash: everything that changes rendered
# behavior. Metadata (owner, notes) is deliberately excluded — re-tagging
# a prompt is not a new prompt.
_HASHED_FIELDS = ("body", "variables", "required", "output_contract")


class RegistryError(ValueError):
    """Registry consistency violation."""


@dataclass
class PromptVersion:
    """One immutable version of a registered prompt."""

    prompt_id: str
    version: str          # semver-ish: major.minor
    body: str
    description: str = ""
    task: str = ""
    variables: List[str] = field(default_factory=list)
    required: List[str] = field(default_factory=list)
    output_contract: str = ""
    known_limits: str = ""
    examples: List[str] = field(default_factory=list)
    parent_version: Optional[str] = None   # lineage
    content_hash: str = ""
    registered_at: str = ""

    def __post_init__(self) -> None:
        # Validate through the template engine so a broken body can never
        # enter the registry.
        try:
            PromptTemplate(body=self.body, variables=self.variables or None,
                            required=self.required)
        except TemplateError as exc:
            raise RegistryError(f"invalid template for {self.prompt_id}: {exc}") from exc

    def template(self) -> PromptTemplate:
        return PromptTemplate(body=self.body, variables=self.variables,
                              required=self.required)

    def canonical(self) -> str:
        """Canonical string used for hashing (stable field order)."""
        return json.dumps({f: getattr(self, f) for f in _HASHED_FIELDS},
                          sort_keys=True, ensure_ascii=False)

    def compute_hash(self) -> str:
        return hashlib.sha256(self.canonical().encode("utf-8")).hexdigest()[:16]

    def render(self, **values: str) -> str:
        return self.template().render(**values)


@dataclass
class Registry:
    """Append-only store of prompt versions with aliases and lineage."""

    prompts: Dict[str, PromptVersion] = field(default_factory=dict)
    aliases: Dict[str, str] = field(default_factory=dict)  # alias -> "id@version"

    # --- registration -----------------------------------------------

    def register(self, entry: PromptVersion) -> PromptVersion:
        key = f"{entry.prompt_id}@{entry.version}"
        if key in self.prompts:
            raise RegistryError(f"{key} already registered (registry is immutable)")
        if not entry.content_hash:
            entry.content_hash = entry.compute_hash()
        if entry.registered_at == "":
            from datetime import datetime, timezone
            entry.registered_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.prompts[key] = entry
        return entry

    def register_alias(self, alias: str, prompt_id: str, version: str) -> None:
        key = f"{prompt_id}@{version}"
        if key not in self.prompts:
            raise RegistryError(f"cannot alias {alias!r} to unknown {key}")
        self.aliases[alias] = key

    # --- lookup -----------------------------------------------------

    def get(self, prompt_id: str, version: Optional[str] = None) -> PromptVersion:
        if version is None:
            alias_target = self.aliases.get(prompt_id)
            if alias_target:
                prompt_id, version = alias_target.split("@")
            else:
                version = self.latest_version(prompt_id)
        key = f"{prompt_id}@{version}"
        if key not in self.prompts:
            raise RegistryError(f"unknown prompt: {key}")
        return self.prompts[key]

    def latest_version(self, prompt_id: str) -> str:
        versions = [k.split("@")[1] for k in self.prompts if k.startswith(prompt_id + "@")]
        if not versions:
            raise RegistryError(f"unknown prompt id: {prompt_id}")
        return sorted(versions)[-1]

    def versions_of(self, prompt_id: str) -> List[str]:
        return sorted(k.split("@")[1] for k in self.prompts
                      if k.startswith(prompt_id + "@"))

    def lineage(self, prompt_id: str, version: str) -> List[str]:
        """Ancestry chain (oldest → newest) by parent_version links."""
        chain: List[str] = []
        current: Optional[str] = version
        seen = set()
        while current and current not in seen:
            seen.add(current)
            entry = self.get(prompt_id, current)
            chain.append(current)
            current = entry.parent_version
        return list(reversed(chain))

    # --- diff and rollback ------------------------------------------

    def diff(self, prompt_id: str, old: str, new: str) -> List[str]:
        """Unified-diff-style body comparison between two versions."""
        import difflib
        a = self.get(prompt_id, old).body.splitlines()
        b = self.get(prompt_id, new).body.splitlines()
        return list(difflib.unified_diff(a, b, lineterm="",
                                         fromfile=f"{prompt_id}@{old}",
                                         tofile=f"{prompt_id}@{new}"))

    def rollback_target(self, prompt_id: str, current: str) -> PromptVersion:
        """The parent of the given version — the rollback destination."""
        entry = self.get(prompt_id, current)
        if not entry.parent_version:
            raise RegistryError(f"{prompt_id}@{current} has no parent to roll back to")
        return self.get(prompt_id, entry.parent_version)

    # --- persistence ------------------------------------------------

    def to_json(self) -> str:
        return json.dumps(
            {"prompts": {k: asdict(v) for k, v in self.prompts.items()},
             "aliases": self.aliases},
            indent=2, ensure_ascii=False)

    @classmethod
    def from_json(cls, text: str) -> "Registry":
        raw = json.loads(text)
        reg = cls()
        for key, data in raw.get("prompts", {}).items():
            reg.prompts[key] = PromptVersion(**data)
        reg.aliases = raw.get("aliases", {})
        return reg

    def save(self, path: Path) -> None:
        path.write_text(self.to_json(), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> "Registry":
        if not path.exists():
            return cls()
        return cls.from_json(path.read_text(encoding="utf-8"))
