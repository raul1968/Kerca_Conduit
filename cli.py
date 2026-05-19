"""Command-line entry point for Conduit.

Dispatches ``python -m kerca_conduit <command>`` (or the installed ``conduit``
console script) to the appropriate protocol module.

Subcommands (v0.x roadmap):
    handshake           — read-only KB report (v0.1)
    propose             — write a PROPOSAL capsule (v0.1)
    resolve             — write a RESOLUTION capsule (v0.2)
    trace               — write an INSTANCE_TRACE capsule (v0.1)
    scan-consensus      — run consensus.scan once explicitly (v0.2)
    recommend-bedrock   — append signature to bedrock_recommended_by (v0.2)
    confirm-bedrock     — interactive TTY confirmation, promotes to Bedrock (v0.2)
    audit               — print full provenance trail for a capsule (v0.2)
    status              — diagnostic: bridge path, env vars, KB locations

This module is a stub at v0.0. Each subcommand currently prints "not yet
implemented" and exits non-zero. The implementations will land per the roadmap
in ``docs/ROADMAP.md``.
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="conduit",
        description="Coordination substrate between AI instances. See docs/PROTOCOL.md.",
    )
    sub = parser.add_subparsers(dest="command", metavar="<command>")

    sub.add_parser("handshake", help="Print KB state (Bedrock, tensions, proposals, traces).")

    p_propose = sub.add_parser("propose", help="Write a PROPOSAL capsule.")
    p_propose.add_argument("--title", required=True)
    p_propose.add_argument("--rationale", required=True)
    p_propose.add_argument("--affects", default="", help="Comma-separated list.")

    p_resolve = sub.add_parser("resolve", help="Write a RESOLUTION capsule.")
    p_resolve.add_argument("proposal_id")
    p_resolve.add_argument("--kind", required=True,
                           choices=["accept", "reject", "refine", "defer", "withdraw"])
    p_resolve.add_argument("--rationale", required=True)
    p_resolve.add_argument("--refined-text", default=None)

    p_trace = sub.add_parser("trace", help="Write an INSTANCE_TRACE capsule (session close).")
    p_trace.add_argument("--note", required=True)

    sub.add_parser("scan-consensus", help="Run consensus.scan(kb) once.")

    p_rec = sub.add_parser("recommend-bedrock",
                           help="Recommend a COMMITMENT for Bedrock promotion.")
    p_rec.add_argument("commitment_id")
    p_rec.add_argument("--rationale", required=True)

    p_conf = sub.add_parser("confirm-bedrock",
                            help="OWNER ONLY. Interactive TTY confirmation of Bedrock promotion.")
    p_conf.add_argument("commitment_id")

    p_audit = sub.add_parser("audit", help="Print full provenance trail for a capsule.")
    p_audit.add_argument("capsule_id")

    sub.add_parser("status", help="Diagnostic: bridge path, env vars, KB locations.")

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Entry point. Returns process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    # Dispatch table. v0.0: all routes print "not yet implemented" except status.
    if args.command == "status":
        return _cmd_status()

    # v0.1+ will wire these to protocol.* modules.
    print(f"[conduit] command '{args.command}' is not yet implemented in v0.0.")
    print(f"[conduit] See docs/ROADMAP.md for the implementation schedule.")
    return 2


def _cmd_status() -> int:
    """Print diagnostic information — useful even at v0.0 to verify the install."""
    from . import __version__, __protocol_version__
    from .kerca_bridge import kerca_path
    from .config import project_root, kb_path, timeline_path

    print(f"kerca_conduit version:   {__version__}")
    print(f"protocol version:        {__protocol_version__}")
    print(f"Kerca bridge resolved:   {kerca_path()}")
    print(f"project root:            {project_root()}")
    print(f"KB path:                 {kb_path()}  "
          f"({'exists' if kb_path().exists() else 'does not exist yet'})")
    print(f"timeline path:           {timeline_path()}  "
          f"({'exists' if timeline_path().exists() else 'does not exist yet'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
