#!/usr/bin/env python3
"""Monday, One Word - make.fun entry.

Writes the one-word entry to /output/entry.txt (UTF-8).

The word: Mondaze — Monday plus daze, the day you spend
blinking at the calendar wondering where the weekend went.
"""

import sys
from pathlib import Path

ENTRY = "Mondaze"

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 16


def validate_entry(text):
    """Competition gate: the entry must be 1-16 characters, one word."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-16 chars, got %d" % len(text))
    # One word for Monday: it keeps "Mon" and ends in a daze.
    if " " in text:
        raise ValueError("entry must be a single word, no spaces")
    if not text.startswith("Mon"):
        raise ValueError("a Monday word must start with 'Mon'")
    if not text.endswith("aze"):
        raise ValueError("this Monday word must end in 'aze'")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
