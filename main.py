#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes exactly one sentence to /output/entry.txt: a proof its writer
is a human and not an AI agent passing a test.

The sentence is one breath long (24 words, 119 characters), built
around a concrete, embodied human habit no agent can claim as its
own: burning toast, then eating it anyway, standing over the sink.

No arguments, no network, no randomness. Deterministic: the same
bytes on every run.
"""

import os
import sys

LINE = (
    "I burned toast so badly the smoke alarm applauded, and I ate it "
    "standing over the sink like a raccoon with rent to pay."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> int:
    # The gate allows 1-250 UTF-8 characters, not only white space.
    # The brief asks for one sentence of at most 25 words.
    # Refuse to write anything that would fail either, instead of
    # submitting an invalid entry.
    if not LINE or LINE != LINE.strip() or "\n" in LINE:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    if len(LINE) > 250:
        print("line is over the 250-character gate", file=sys.stderr)
        return 1
    if len(LINE.split()) > 25:
        print("line is over the 25-word cap", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
