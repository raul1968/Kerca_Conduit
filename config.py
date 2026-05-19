"""Conduit configuration: paths, KB locations, and env-var-backed settings.

The configuration is intentionally minimal and read-only at runtime. Conduit
does not have a config file in v0.x — every tunable is either an env var or a
constant in source. This keeps the deployment surface small.

For per-project tuning (e.g., ``CONSENSUS_N`` per project), see ``docs/ROADMAP.md``
§v0.4 — ``.conduit.toml`` per-project config is deferred.

Env vars consumed:
    CONDUIT_INSTANCE_NAME      — model family, e.g. "claude", "codex", "gemini"
    CONDUIT_INSTANCE_VERSION   — model version, e.g. "opus-4.7"
    CONDUIT_SESSION_ID         — per-session uuid (auto-generated if unset)
    CONDUIT_PROJECT_ROOT       — path to the consuming project's root
    CONDUIT_KB_PATH            — explicit override for KB JSON path
"""

from __future__ import annotations

import os
from pathlib import Path


# Default KB location relative to the consuming project's root.
DEFAULT_KB_SUBDIR = "data"
DEFAULT_KB_FILENAME = "kerca_knowledge_base.json"
DEFAULT_TIMELINE_FILENAME = "kerca_timeline.jsonl"


def project_root() -> Path:
    """Return the consuming project's root.

    Resolution order:
      1. ``CONDUIT_PROJECT_ROOT`` env var, if set.
      2. Current working directory.

    The consuming project is whichever directory the CLI was invoked from.
    For Conduit's recursive self-use, this is ``Kerca_Conduit/`` itself.
    """
    env = os.environ.get("CONDUIT_PROJECT_ROOT")
    if env:
        return Path(env).resolve()
    return Path.cwd().resolve()


def kb_path() -> Path:
    """Resolve the path to the active KB JSON file.

    ``CONDUIT_KB_PATH`` overrides; otherwise ``<project_root>/data/kerca_knowledge_base.json``.
    """
    env = os.environ.get("CONDUIT_KB_PATH")
    if env:
        return Path(env).resolve()
    return project_root() / DEFAULT_KB_SUBDIR / DEFAULT_KB_FILENAME


def timeline_path() -> Path:
    """Resolve the path to the active timeline JSONL file."""
    return kb_path().parent / DEFAULT_TIMELINE_FILENAME


# Consensus parameters — see docs/CONSENSUS.md §2.2.
CONSENSUS_N: int = 3
CONSENSUS_WINDOW_FRAMES: int = 100
DISTINCTNESS_MODE: str = "session"  # "session" | "model" | "vendor"
