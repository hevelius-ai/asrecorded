"""The README keeps the record's wording rules (BRD section 7: "Wording rules for every file and for the README")."""

from __future__ import annotations

from pathlib import Path

from asrecorded.wording import found

README = Path(__file__).resolve().parents[2] / "README.md"


def test_the_readme_holds_no_banned_word_and_no_email_address() -> None:
    assert found(README.read_text(encoding="utf-8")) == []


def test_the_readme_says_on_its_first_screen_that_nothing_else_is_needed() -> None:
    first_screen = README.read_text(encoding="utf-8").splitlines()[:8]
    assert any("It needs nothing else installed" in line for line in first_screen)
