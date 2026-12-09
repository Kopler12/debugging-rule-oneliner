#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule — one sentence, under 200 characters —
to /output/entry.txt for make.fun's "The One-Sentence Debugging Rule"
bounty. Standard library only, no network, no input files.
"""

# A repro you can run on demand is the whole diagnosis; everything after it is just typing.

import os

RULE = (
    "Before you touch a line of code, reproduce the bug with the smallest "
    "input that triggers it \u2014 if you can\u2019t trigger it on demand, "
    "you don\u2019t understand it yet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE + "\n")


if __name__ == "__main__":
    main()
