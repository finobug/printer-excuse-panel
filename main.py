#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes one excuse line (150 characters) to /output/entry.txt.
Stdlib only. No network, no secrets, no input files.
"""

import os
import sys

LINE = (
    "The printer waited until I was the last person in the office, "
    "then asked me to open a panel I didn't know existed and remove "
    "a part I can't pronounce."
)


def validate(line: str) -> None:
    """Fail hard if the entry line would violate the bounty gate.

    Gate: entry.txt must be 1..160 characters and a single line.
    A silent invalid entry is worse than a loud crash, so any
    violation raises instead of writing a bad file.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1..160 gate"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newline inside)")


def main() -> int:
    validate(LINE)
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
