#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin name plus a one-sentence, straight-faced
pitch to /output/entry.txt. The pitch is built from two plain facts about the
coin: it calls itself community-first, and the split of its supply says
otherwise. The joke is the numbers, stated calmly.
"""

import os

ENTRY = (
    "TeamAllocation is a community-first memecoin: the community gets 10% "
    "of the supply, and the team keeps the other 90% for safekeeping."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
