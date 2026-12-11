#!/usr/bin/env python3
"""Ember Restart Required: write the one-line honest restart popup."""

from pathlib import Path

# Gate: one UTF-8 line, 1-199 characters, not only white space.
ENTRY = (
    "Restart required, right now: I'll close your 40 unsaved tabs, lose "
    "your place mid-sentence, and return in 20 minutes pretending this "
    "was for your security."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
