#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character rating its player.

Candidate selection: the obvious lanes (hoarded potions, AFK abandonment,
respawning into lava, skipped cutscenes, rage quits) are exactly the brief's
examples, so thousands of entries will crowd them. I drafted ten habits and
kept the one nobody reaches for first: grinding a crafting skill by forging
a thousand identical iron daggers, then dumping the whole pile on one
merchant. The line is built in three beats -- the paladin's oath (who is
speaking), the exact count and the dawn-to-lunch bankruptcy (the evidence),
and Marta's new job guarding the gate with one of the daggers (the social
consequence, in a two-word sting). The star rating leads, Yelp-style, and
the single filled star does part of the joking before the first word.
"""

import os
import sys
from pathlib import Path

LINE = (
    "★☆☆☆☆ I swore to defend the realm. He forged 1,000 iron daggers "
    "in my name just to grind smithing, sold all 1,000 to Marta at dawn, "
    "and bankrupted her by lunch. She guards the gate now — with one."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Exit 1 if the line would fail the gate or the review format."""
    if not text.strip():
        sys.exit("entry is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} characters, over the {MAX_CHARS} cap")
    stars, _, rest = text.partition(" ")
    if len(stars) != 5 or any(c not in "★☆" for c in stars) or "★" not in stars:
        sys.exit("entry must open with a five-star rating, e.g. ★☆☆☆☆")
    if not rest.strip():
        sys.exit("entry needs review text after its star rating")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
