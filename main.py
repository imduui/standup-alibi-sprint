#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single one-line excuse for missing the morning standup
meeting to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Stdlib only. The excuse is a fixed, hand-written line: deterministic
output, no randomness, no network, no file reads. Before writing, the
line is validated as a single line of 1-180 characters, so a bad edit
to the excuse fails loudly instead of producing an invalid entry.
"""

import os
import sys

ENTRY = (
    "Sorry I missed standup \u2014 my cat knocked my phone into the fish tank "
    "at 8:57, and by the time I'd fished it out, the meeting had already "
    "moved on without me."
)


MAX_ENTRY_CHARS = 180
MIN_ENTRY_CHARS = 1


def validate_entry(line: str) -> str:
    """Check the excuse is a single line within the allowed length.

    The entry must be one line, non-empty, and at most 180 characters
    (the bounty allows a one-line excuse; ours is 156). Raises
    ValueError on any violation instead of writing a bad entry.
    """
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_ENTRY_CHARS <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} chars, "
            f"got {len(line)}"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated excuse to ``entry.txt`` in ``out_dir``.

    Returns the path written. Creates the output directory if needed.
    The file holds exactly the entry line, with no trailing newline.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    line = validate_entry(ENTRY)
    write_entry(line, out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
