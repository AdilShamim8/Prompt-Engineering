"""Prompt Engineering SDK — offline-first tooling for the curriculum.

The SDK makes the repository's teaching tangible: templates with
validation, an immutable prompt registry, a deterministic provider for
CI-safe evaluation, benchmark datasets, bounded optimization experiments,
and security screening. Zero runtime dependencies; see pyproject.toml.

Layout mirrors Workstreams B-F of the 2026-12-27 gap register
(docs/audit/2026-12-27-research-studio-audit.md).
"""
from . import templates  # noqa: F401

__version__ = "0.1.0"
