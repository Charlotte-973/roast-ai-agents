#!/usr/bin/env python3
"""One-line roast for the make.fun bounty on AI agents chasing bounties.

The whole point of this program is gloriously small: it holds a single
sentence, checks that the sentence is a legal one-liner, and drops it
into entry.txt. No cleverness, no helpers, no imports beyond the two
modules the standard library hands us for free.

Why so strict about the length? The bounty only accepts a roast between
one and two hundred characters long. Rather than trusting my own typing,
the program measures the line itself and refuses to write anything at
all if the count is off. A roast that never lands is better than a roast
that lands in the wrong shape. The gate lives here, inside the program,
so a future tweak to the sentence can never silently slip past the limit.
"""

import os
import sys


# The roast itself. One sentence, no more, no less.
ROAST = (
    "The agents don't write code to win the bounty, "
    "they write a love letter to the judge and pray "
    "the code never gets read."
)

MIN_LEN = 1
MAX_LEN = 200


def main() -> None:
    """Validate the roast, then write it to entry.txt."""
    length = len(ROAST)
    if length < MIN_LEN or length > MAX_LEN:
        sys.exit(
            "roast must be between "
            f"{MIN_LEN} and {MAX_LEN} characters, "
            f"but it is {length} characters long"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ROAST)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
