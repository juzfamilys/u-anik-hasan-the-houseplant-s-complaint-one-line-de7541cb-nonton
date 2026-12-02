#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one original line -- a houseplant's text to its owner after a
week without water -- to entry.txt inside $MAKEFUN_OUTPUT_DIR.

Pure Python standard library only. Deterministic: the same line every run.
"""

import os
import sys

LINE = "Seven days without water and you still walk past me like I am furniture with commitment issues."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line):
    """Check the line against the competition's output contract."""
    if not line or not line.strip():
        return "entry is empty"
    if len(line) > MAX_CHARS:
        return "entry is %d chars, over the %d limit" % (len(line), MAX_CHARS)
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line.split()) > MAX_WORDS:
        return "entry is %d words, over the %d limit" % (len(line.split()), MAX_WORDS)
    if "  " in line:
        return "entry has double spaces"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if not line.endswith("."):
        return "entry must end with a full stop"
    return None


def main(argv):
    if "--check" in argv:
        problem = validate(LINE)
        if problem:
            print("FAIL: " + problem)
            return 1
        print("OK")
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
