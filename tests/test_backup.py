"""Tests for local copy behavior."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bsaveup.backup import BackupError, save


class SaveTests(unittest.TestCase):
    def test_copies_directory_into_destination(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "documents"
            source.mkdir()
            (source / "note.txt").write_text("important", encoding="utf-8")

            target = save(source, root / "backups")

            self.assertEqual(target, (root / "backups" / "documents").resolve())
            self.assertEqual((target / "note.txt").read_text(), "important")

    def test_refuses_to_overwrite_existing_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "documents"
            source.mkdir()
            destination = root / "backups"
            (destination / "documents").mkdir(parents=True)

            with self.assertRaises(BackupError):
                save(source, destination)

    def test_refuses_destination_inside_source(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source = Path(temporary_directory) / "documents"
            source.mkdir()

            with self.assertRaises(BackupError):
                save(source, source / "backup")


if __name__ == "__main__":
    unittest.main()
