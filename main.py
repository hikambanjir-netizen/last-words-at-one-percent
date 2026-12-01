#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Last Words at 1 Percent — make.fun bounty entry.

A phone's final words as its battery hits 1%: one line, under 200
characters, written to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure standard library. No network, no secrets, no input.
"""

import os
import sys

LINE = "My last act: deleting your ex's number. You're welcome. Goodbye."


def main() -> int:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200
    # characters, not only whitespace, on a single line.
    line = LINE.strip()
    if not line or len(line) > 200 or "\n" in line:
        print(f"entry violates the gate: {len(line)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
