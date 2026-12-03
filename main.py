#!/usr/bin/env python3
"""Emit a single-line roast for the make.fun bounty.

This script does exactly one job: it takes a fixed one-sentence roast
and saves it as entry.txt. It refuses to write anything if the sentence
drifts outside the bounty's length window, so a typo can never produce
a file that looks right but fails the length check.
"""

import os
import sys


# The sentence that gets written out, verbatim.
LINE = (
    "The agents don't write code to win the bounty, "
    "they write a love letter to the judge and pray "
    "the code never gets read."
)

LOWEST = 1
HIGHEST = 200


def _check(sentence: str) -> None:
    """Abort unless the sentence is a legal one-liner."""
    size = len(sentence)
    if not (LOWEST <= size <= HIGHEST):
        sys.exit(
            f"line must be {LOWEST}-{HIGHEST} chars, got {size}"
        )
    if not sentence.strip():
        sys.exit("line must not be blank")
    if "\n" in sentence or "\r" in sentence:
        sys.exit("line must not contain a line break")


def _save(sentence: str) -> None:
    """Create the output folder and write the sentence with no newline."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as stream:
        stream.write(sentence)
    os.chmod(destination, 0o644)


def run() -> None:
    _check(LINE)
    _save(LINE)


if __name__ == "__main__":
    run()
