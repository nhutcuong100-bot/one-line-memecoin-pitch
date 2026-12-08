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

# Bounty gate (from the kit): 1-160 characters, exactly one sentence, UTF-8.
MAX_CHARS = 160
SENTENCE_ENDERS = ".!?"


def validate_entry(entry: str) -> None:
    """Fail loudly if the entry breaks the bounty gate, before writing."""
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8: {exc}") from exc
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"entry length {len(entry)} chars is outside the 1-{MAX_CHARS} gate"
        )
    enders = sum(1 for ch in entry if ch in SENTENCE_ENDERS)
    if enders != 1 or entry[-1] not in SENTENCE_ENDERS:
        raise SystemExit(
            f"entry must be exactly one sentence (found {enders} "
            "sentence ender(s))"
        )


def main() -> None:
    validate_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
