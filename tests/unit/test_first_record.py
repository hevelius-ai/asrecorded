"""The committed first record keeps its bytes in every checkout, so its printed checksums hold (PR #15 review, M5)."""

from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RECORD = ROOT / "records" / "2026-11-10_to_2026-11-28"


def test_the_printed_checksums_equal_the_committed_files() -> None:
    lines = (RECORD / "record.md").read_text(encoding="utf-8").splitlines()
    for name in ("changes.csv", "record.json"):
        digest = hashlib.sha256((RECORD / name).read_bytes()).hexdigest()
        assert f"- {name} SHA-256: {digest}" in lines, name


def test_git_keeps_the_record_files_byte_for_byte() -> None:
    assert "records/** -text" in (ROOT / ".gitattributes").read_text(encoding="utf-8").splitlines()
