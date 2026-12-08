#!/usr/bin/env python3
"""One-Line Memecoin Pitch: COUCH.

A memecoin mined by sitting still. The name and the pitch need each
other: only a couch yields coins when you stand up.
"""

import os
import sys

ENTRY = (
    "COUCH is the memecoin mined by sitting still, and its total "
    "supply is however many coins fall out when you stand up."
)

MIN_LEN = 1
MAX_LEN = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition's entry gate: 1-160 UTF-8 characters."""
    if not (MIN_LEN <= len(entry) <= MAX_LEN):
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(entry)}"
        )
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single non-blank line")


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)


def main() -> int:
    validate(ENTRY)
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
