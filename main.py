#!/usr/bin/env python3
"""One believable excuse for missing the 9 A.M. call.

No alarm clock, no traffic: a neighbor's toddler, a balcony,
and a negotiation. Specific enough to be lived, small enough
to be forgiven, and short enough for the 120-character gate.
"""

import os

LIMIT = 120  # the competition gate, in characters
LINE = (
    "Sorry I missed the 9 a.m. call: my neighbor's toddler "
    "locked us on the balcony at 8:58. I just negotiated release."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
