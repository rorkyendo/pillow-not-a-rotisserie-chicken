#!/usr/bin/env python3
"""Your pillow texts you at midnight: one line, at most 140 chars,
ending with a period (gate), judged on humour first, then pillow
voice, quick twist, freshness.

Candidates considered:
1. Drooling on the good side while calling the duvet a best friend
   -- specific, but two jokes compete and neither lands last.
2. "I'm telling the mattress everything" -- good threat, yet the
   mattress steals the final beat from the pillow itself.
3. Flipped six times hunting the cold side, ending "I'm a pillow,
   not a rotisserie chicken" -- only a pillow gets flipped for its
   cold side, the count makes it a real midnight grievance, and the
   last words are the twist. Option 3 wins.
"""
import os
import sys

LINE = (
    "It's midnight, you've flipped me six times hunting the cold "
    "side, so for the record: I'm a pillow, not a rotisserie "
    "chicken."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
