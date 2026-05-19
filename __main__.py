"""Entry point for ``python -m kerca_conduit ...``.

Dispatches to :func:`kerca_conduit.cli.main`. This module exists so that the
canonical AI-instance handshake command (``python -m kerca_conduit handshake``)
works from any directory after ``pip install -e .``.
"""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
