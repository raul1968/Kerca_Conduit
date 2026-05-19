"""sys.path shim that locates the sibling Kerca_Cayde/Kerca/ package.

Conduit imports Kerca primitives (``Capsule``, ``KERCAKernel``, ``bootstrap_kernel``,
``deterministic_embed``, etc.) at module load time. Those primitives live in
``Kerca_Cayde/Kerca/`` which is a sibling repository, not a PyPI package. This
module prepends the sibling path to ``sys.path`` so the imports resolve.

This mirrors the pattern used by ``Kerca_Paperclip/paperclip/kerca_bridge.py``.
If Kerca_Cayde ever moves, **this is the only file that needs to be edited.**

Failure mode: if the sibling path cannot be found, this module raises
``ImportError`` with a precise message. We refuse to silently import a broken
or mis-located Kerca rather than producing confusing AttributeError stack traces
deep in the protocol code.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Resolve location of the Kerca package relative to this file.
#
#   <Conduit root>/kerca_conduit/kerca_bridge.py   ← this file
#   <Conduit root>/                                ← project root
#   <parent of Conduit root>/                      ← Documents/
#   <parent of Conduit root>/Kerca_Cayde/Kerca/    ← target

_HERE = Path(__file__).resolve().parent              # .../kerca_conduit
_CONDUIT_ROOT = _HERE.parent                          # .../Kerca_Conduit
_DOCUMENTS_ROOT = _CONDUIT_ROOT.parent                # .../Documents
_KERCA_PATH = _DOCUMENTS_ROOT / "Kerca_Cayde" / "Kerca"

if not _KERCA_PATH.is_dir():
    raise ImportError(
        f"Conduit cannot locate Kerca at expected sibling path:\n"
        f"  {_KERCA_PATH}\n\n"
        f"Conduit expects the sibling repository layout:\n"
        f"  Documents/\n"
        f"    Kerca_Cayde/Kerca/   (canonical engine, v2.0 Phase 2)\n"
        f"    Kerca_Conduit/       (this repo)\n\n"
        f"If Kerca_Cayde lives elsewhere on your machine, edit\n"
        f"kerca_conduit/kerca_bridge.py to point _KERCA_PATH at it.\n"
        f"See docs/ARCHITECTURE.md §3."
    )

_KERCA_PATH_STR = str(_KERCA_PATH)
if _KERCA_PATH_STR not in sys.path:
    sys.path.insert(0, _KERCA_PATH_STR)


def kerca_path() -> Path:
    """Return the resolved path to the Kerca package directory.

    Useful for diagnostic CLI output (``conduit status``) and for tests that
    want to verify the bridge resolved correctly without doing an actual import.
    """
    return _KERCA_PATH
