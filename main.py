#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch to /output/entry.txt.
No real coin is promoted; CTRLZ ($UNDO) is fictional.
"""

import os

ENTRY = (
    "CTRLZ ($UNDO): The first memecoin with an undo button — every panic "
    "sell reverses itself within 24 hours, guaranteed by absolutely no one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
