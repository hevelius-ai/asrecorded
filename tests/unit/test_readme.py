"""The README keeps the record's wording rules (BRD section 7: "Wording rules for every file and for the README")."""

from __future__ import annotations

from pathlib import Path

from asrecorded.wording import found

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
RECORD = ROOT / "records" / "2026-11-10_to_2026-11-28" / "record.md"


def test_the_readme_holds_no_banned_word_and_no_email_address() -> None:
    assert found(README.read_text(encoding="utf-8")) == []


def test_the_readme_says_on_its_first_screen_that_nothing_else_is_needed() -> None:
    first_screen = README.read_text(encoding="utf-8").splitlines()[:8]
    assert any("It needs nothing else installed" in line for line in first_screen)


def test_the_readme_sample_is_copied_from_the_first_record_in_its_order() -> None:
    text = README.read_text(encoding="utf-8")
    sample = text.split("```\n", 2)[1].splitlines()
    record = RECORD.read_text(encoding="utf-8").splitlines()
    at = 0
    for line in (x for x in sample if x):
        assert line in record[at:], line
        at = record.index(line, at) + 1
