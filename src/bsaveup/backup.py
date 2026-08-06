"""Safe local copy operations used by the command-line interface."""

from __future__ import annotations

import shutil
from pathlib import Path


class BackupError(Exception):
    """Raised when a requested copy cannot be performed safely."""


def save(source: Path, destination: Path) -> Path:
    """Copy *source* into *destination* and return the created path.

    The destination is treated as a storage directory. A source named
    ``documents`` is therefore copied to ``destination/documents``.
    Existing targets are never overwritten.
    """

    source = source.expanduser().resolve()
    destination = destination.expanduser().resolve()

    if not source.exists():
        raise BackupError(f"Source does not exist: {source}")

    if source == destination or destination.is_relative_to(source):
        raise BackupError("Destination cannot be the source or be inside it")

    destination.mkdir(parents=True, exist_ok=True)
    target = destination / source.name

    if target.exists() or target.is_symlink():
        raise BackupError(f"Target already exists: {target}")

    try:
        if source.is_dir():
            shutil.copytree(source, target, symlinks=True)
        else:
            shutil.copy2(source, target, follow_symlinks=False)
    except OSError as error:
        raise BackupError(f"Copy failed: {error}") from error

    return target
