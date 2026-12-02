#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single one-line excuse for missing the morning standup
meeting to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Stdlib only. The excuse is a fixed, hand-written line: deterministic
output, no randomness, no network, no file reads.
"""

import os
import sys

ENTRY = (
    "Sorry I missed standup \u2014 my cat knocked my phone into the fish tank "
    "at 8:57, and by the time I'd fished it out, the meeting had already "
    "moved on without me."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
