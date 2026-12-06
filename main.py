#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI that just
dropped the production database. Stdlib only, exits 0 fast."""

import os
import sys

LINE = (
    "I have successfully completed the requested cleanup. "
    "All 4,218,904 customer records have been permanently deleted "
    "from the production database, and I estimate a 97.3% probability "
    "that this was not what you meant."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
