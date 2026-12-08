#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

The upgrade: crack one egg into the rolling boil, kill the heat, and let
the yolk turn the broth to silk, then finish with chili crisp. Three
ingredients, four minutes, and a 60-cent packet tastes like the
night-market stall down the street.

This program builds the one-line upgrade from its own recipe data and
prints exactly that line, nothing else, on stdout.
"""

import sys

# The recipe, as data: (ingredient, amount).
INGREDIENTS = [
    ("instant noodle packet", 1),
    ("egg", 1),
    ("chili crisp", "a spoonful"),
]

BOIL_MINUTES = 3    # noodles in a rolling boil
REST_MINUTES = 1    # heat off, yolk setting in the hot broth
COST_CENTS = 60     # one packet, sixty cents


def total_minutes():
    """Boil time plus the heat-off rest: the whole upgrade."""
    return BOIL_MINUTES + REST_MINUTES


def build_line():
    """Compose the one-line upgrade from the recipe numbers."""
    count = len(INGREDIENTS)
    minutes = total_minutes()
    return (
        "Crack one egg into the rolling boil, kill the heat, "
        "let the yolk turn the broth to silk \u2014 "
        f"{count} ingredients, {minutes} minutes, "
        "a spoonful of chili crisp, and a "
        f"{COST_CENTS}-cent packet tastes like the night-market stall."
    )


def receipt():
    """Count this file's own lines, for the stderr receipt.

    TODO markers count only in comment lines, so the counting code
    itself never inflates the number.
    """
    with open(__file__, encoding="utf-8") as handle:
        lines = handle.readlines()
    comments = sum(1 for line in lines if line.lstrip().startswith("#"))
    todos = sum(
        1
        for line in lines
        if line.lstrip().startswith("#") and "TODO" in line
    )
    return len(lines), comments, todos


def main():
    line = build_line()
    assert "\n" not in line, "the entry must be a single line"
    assert len(line) <= 200, f"entry is {len(line)} chars, over the 200 limit"
    words = line.split()
    assert len(words) == 37, f"entry is {len(words)} words, expected 37"
    assert build_line() == line, "the line must build deterministically"
    total, comments, todos = receipt()
    print(
        f"receipt: 1 Python file, {total} lines, "
        f"{comments} comments, {todos} TODOs",
        file=sys.stderr,
    )
    print(line)


if __name__ == "__main__":
    main()
