#!/usr/bin/env python3
"""Write the competition artifact: one funny line about an AI coworker.

The line lives in entry.txt beside this file. main.py reads it, trims the
trailing newline and writes exactly those bytes to $MAKEFUN_OUTPUT_DIR
(default /output) as entry.txt -- no clock, no randomness, no network, so
every run produces identical bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 120  # gate: UTF-8 text, 1..120 characters, not only whitespace


def main():
    with open(SOURCE, encoding="utf-8") as fh:
        line = fh.read().strip()

    if not line or len(line) > MAX_CHARS:
        sys.exit("entry text fails the gate: %d characters" % len(line))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(line.encode("utf-8"))

    print(line)


if __name__ == "__main__":
    main()
