#!/usr/bin/env python3
"""One-Line Memecoin Pitch: COUCH.

A memecoin mined by sitting still. The name and the pitch need each
other: only a couch yields coins when you stand up.
"""

import os

ENTRY = (
    "COUCH is the memecoin mined by sitting still, and its total "
    "supply is however many coins fall out when you stand up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
