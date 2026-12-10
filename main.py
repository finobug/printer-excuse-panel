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


def main() -> int:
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
