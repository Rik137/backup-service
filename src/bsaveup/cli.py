"""Command-line interface for BSaveUp."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from bsaveup import __version__
from bsaveup.backup import BackupError, save


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser."""

    parser = argparse.ArgumentParser(
        prog="dsave",
        description="Safely copy a file or directory to a backup location.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument("source", type=Path, help="file or directory to save")
    parser.add_argument("destination", type=Path, help="backup directory")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface."""

    args = build_parser().parse_args(argv)

    try:
        target = save(args.source, args.destination)
    except BackupError as error:
        print(f"dsave: error: {error}")
        return 1

    print(f"Saved to: {target}")
    return 0
