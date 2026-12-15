#!/usr/bin/env python3
"""Write one short inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Kitchen Perfumery: Inspired by La Vie Est Belle (30.0 g total)
An original blend from the public notes only, using fragrance oils named for each note. Weigh (0.1 g scale) into a clean 50 ml glass bottle:
Base: praline 1.0 g, vanilla 1.0 g, patchouli 0.5 g, tonka bean 0.5 g.
Heart: jasmine 1.0 g, iris 0.5 g, orange blossom 0.5 g.
Top: blackcurrant 0.5 g, pear 0.5 g.
Then perfumer's alcohol 24.0 g.
1. Add base oils; swirl 30 seconds. 2. Add heart, then top, swirling after each. 3. Pour in alcohol slowly, cap, shake gently 1 minute until clear. 4. Label with date; macerate 14 days in a dark cupboard, shaking gently daily for 7 days, then leave undisturbed. 5. Transfer to a spray bottle.
Safety: patch-test a drop on your inner wrist, wait 24 hours, and do not wear it if irritation appears."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(RECIPE)
    print(f"({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
