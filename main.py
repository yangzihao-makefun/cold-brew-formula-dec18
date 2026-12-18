#!/usr/bin/env python3
"""Cold Brew Concentrate Formula.

180 characters must carry grams, grind, steep,
dilution and a secret. A 1:8 concentrate (100g to
800g) is strong enough to cut 1:1 and forgiving
if the steep runs long. Coarse like raw sugar,
16 hours at room temperature, then the secret:
a pinch of salt and a paper rinse, which kill
the papery bitterness home batches usually have.
"""

import os

# Revision pass: wording tightened, output unchanged.


def text():
    line = '100g coarse coffee (raw-sugar grind) + 800g cold water, stir, steep 16h covered; strain through rinsed paper, add a pinch of salt, dilute 1:1 over ice.'
    assert len(line) <= 180
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
