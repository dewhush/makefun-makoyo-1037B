#!/usr/bin/env python3
"""Gate tests for the prompt line: ENTRY must be one non-blank UTF-8 line
of 1-200 characters with no trailing whitespace, and the file main.py
writes must match ENTRY exactly."""

from pathlib import Path

from main import ENTRY, MAX_CHARS, check_entry


def expect_reject(bad_text: str) -> None:
    try:
        check_entry(bad_text)
    except AssertionError:
        return
    raise AssertionError(f"check_entry accepted invalid text: {bad_text!r}")


def main() -> None:
    check_entry(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS, "ENTRY must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be single line"
    assert ENTRY.strip(), "ENTRY must not be blank"
    assert ENTRY == ENTRY.rstrip(), "ENTRY must not end with whitespace"
    expect_reject("")
    expect_reject("   \t  ")
    expect_reject("x" * (MAX_CHARS + 1))
    expect_reject("two\nlines")
    expect_reject("two\rlines")
    expect_reject(ENTRY + " ")
    written = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt must equal ENTRY exactly"
    print("gate ok")


if __name__ == "__main__":
    main()
