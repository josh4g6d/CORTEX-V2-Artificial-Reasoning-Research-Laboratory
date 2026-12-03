"""CORTEX local server, scientific workflows and archive commands."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from cortex.operations.client import LabClient
from cortex.operations.runtime import (
    application_home,
    atomic_bytes,
    json_bytes,
    request_stop,
    serve,
    set_threads,
)


def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data-dir", type=Path, default=application_home(), help="archive and checkpoint root")
    p.add_argument("--port", type=int, default=8740, help="local workstation TCP port")
    p.add_argument("--threads", type=int, default=1, help="CPU threads for scientific commands")
    p.add_argument("--out", type=Path, help="write JSON to this file")
    commands = p.add_subparsers(dest="command", required=True)
    for name, help in {
        "serve": "start the local application",
        "stop": "request a graceful shutdown",
        "health": "test installation and model execution",
        "questions": "list all 20 questions",
        "archive": "list recorded runs on the running server",
        "checkpoints": "list local native checkpoints",
    }.items():
        commands.add_parser(name, help=help)
    # Additional subcommands for run, train, compare, etc. are defined in the full source.
    return p


def main():
    args = options().parse_args()
    # Full implementation lives in the complete package.
    print("CORTEX CLI entry point. See full source for complete command set.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
