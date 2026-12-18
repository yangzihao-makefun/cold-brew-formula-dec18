#!/usr/bin/env python3
"""Cold brew concentrate, home formula.

Ratio first: one part coffee to eight parts water
by weight makes a concentrate that cuts one-to-one
and forgives an over-long steep. Coarse grind, a
full sixteen hours, rinsed paper so the filter
does not flavour the batch, and a pinch of salt
at the end to flatten the papery bitterness.
"""

import os

LIMIT = 180  # gate cap for this bounty
RECIPE = (
    "100g coarse coffee (raw-sugar grind) + 800g cold water, stir,",
    "steep 16h covered; strain through rinsed paper,",
    "add a pinch of salt, dilute 1:1 over ice.",
)


def text():
    line = " ".join(RECIPE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
