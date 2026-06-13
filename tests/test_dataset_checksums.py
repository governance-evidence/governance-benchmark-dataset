"""Guard the committed dataset files against silent drift."""

from __future__ import annotations

import hashlib
from pathlib import Path

DATASET_DIR = Path(__file__).resolve().parents[1] / "dataset"
CHECKSUMS = DATASET_DIR / "CHECKSUMS.sha256"


def test_dataset_files_match_pinned_checksums() -> None:
    """Every committed dataset file matches its pinned sha256.

    If this fails, a dataset file changed: regenerate the manifest
    intentionally, review the data diff, and note the change in the
    changelog.
    """
    entries: dict[str, str] = {}
    for line in CHECKSUMS.read_text(encoding="utf-8").splitlines():
        digest, _, rel = line.partition("  ")
        entries[rel] = digest
    assert entries, "checksum manifest is empty"

    repo_root = DATASET_DIR.parent
    actual = {
        path.relative_to(repo_root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(DATASET_DIR.rglob("*"))
        if path.is_file() and path.suffix in (".json", ".parquet")
    }
    assert actual == entries
