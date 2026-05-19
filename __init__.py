"""kerca_conduit — coordination substrate between AI instances working on shared projects.

This package is built on the Kerca v2.0 Phase 2 cognitive engine (sibling repo
Kerca_Cayde). It adds four capsule kinds (PROPOSAL, RESOLUTION, COMMITMENT,
INSTANCE_TRACE), a write protocol, instance signatures, and a deterministic
consensus mechanism.

See:
- ``docs/PROTOCOL.md`` for the formal protocol spec.
- ``docs/AI_PROTOCOL_HANDSHAKE.md`` for the AI boot sequence.
- ``docs/ARCHITECTURE.md`` for how Conduit layers on Kerca.

Conduit is intentionally a thin layer: it never modifies Kerca dynamics. The
``kerca_bridge`` module is imported first, here, so that downstream imports of
Kerca primitives resolve correctly through the sys.path shim.
"""

# Resolve the Kerca import path before anything else imports Kerca primitives.
from . import kerca_bridge  # noqa: F401  (import for side effect: sys.path mutation)

__version__ = "0.0.0"
"""Library version. Bumped per docs/ROADMAP.md milestones."""

__protocol_version__ = "0.0"
"""Wire protocol version. Stamped on every capsule via metadata.protocol_version.
Bumped only on breaking protocol changes — see docs/PROTOCOL.md §9."""

__all__ = ["__version__", "__protocol_version__"]
