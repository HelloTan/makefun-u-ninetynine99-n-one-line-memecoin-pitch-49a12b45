#!/usr/bin/env python3
"""HoldMusicCoin - One-Line Memecoin Pitch (make.fun entry).

Writes one invented memecoin pitch to /output/entry.txt. The line is
fixed in this file: deterministic, no network, no randomness, no input
files - the same bytes on every run. The gate counts the file at 1-160
characters, so the file holds exactly the line and nothing else.
"""

import os

LINE = "HoldMusicCoin: your call is important to us \u2014 please keep holding, your funds are next in line."

# The scorer's gate, enforced here before writing: UTF-8 text of
# 1-160 characters, not only white space.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry violates the 1-160 char gate"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file at 1-160 characters,
    # so the file holds exactly the line, nothing more.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
