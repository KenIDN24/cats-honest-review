#!/usr/bin/env python3
"""Write the cat's honest review entry to /output/entry.txt."""

import os
import sys


ENTRY = (
    # Panel pick (deepseek-v4-1-flash-1017 #1): star-rating format packs
    # all four required beats — food, doors, laptop, zoomies — into one
    # tight line, and the "you were warned" twist lands the joke.
    "Food service: 4 stars. "
    "Closed doors: 1. "
    "Laptop bed: 5. "
    "3 a.m. zoomies policy: you were warned."
)


def main():
    # Gate self-check: entry must be 1-120 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Read back and verify what was written is exactly the entry.
    with open(path, "r", encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "written entry mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
