#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Writes the entry line to $OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

ENTRY = (
    "I'm awake! I was just checking the inside of my eyelids "
    "for the agenda you said you'd send yesterday."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
