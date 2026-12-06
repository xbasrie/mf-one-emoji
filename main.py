#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the sleeping face.

Why this pick: today is Sunday 6 December 2026, so every major market is
closed and the whole market is, literally, asleep. No charts are moving,
no tickers are ticking, and the deadpan read on the day is that the market
is doing what everyone else is doing on a Sunday morning: sleeping in.
It is a read that only fits today -- on a trading day the same glyph would
be a lie -- and it says the whole joke at a glance, with no words needed.
"""

import os
import sys

# The entry: one emoji, nothing else. No words, no newline, no caption.
EMOJI = "\U0001F634"  # 😴 sleeping face


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Keep the file readable; never touch the output directory's mode.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Verify what actually landed on disk: the gate rejects anything that
    # is not one single character, so fail loudly here instead of shipping
    # a bad file to the grader.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        print(f"error: entry.txt holds {written!r}, expected {EMOJI!r}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
