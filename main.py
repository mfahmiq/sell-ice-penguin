"""Sell Ice to a Penguin in One Line — make.fun text-bounty entry.

Writes the tournament-champion pitch line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only. Deterministic: the same line every run.
"""

import os
import sys

ENTRY = (
    "Your old floe runs on dial-up \u2014 this is the upgrade: "
    "faster sliding, smoother landings, zero buffering, "
    "one very smug penguin."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 199):
        print(f"entry is {len(ENTRY)} characters, must be 1-199", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
