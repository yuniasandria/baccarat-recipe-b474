#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Amber Saffron: an original inspired-by home perfume recipe (10 ml).

Prints the recipe text and, when ENTRY_OUT or MAKEFUN_OUTPUT_DIR is set,
writes it to entry.txt in that directory. Pure standard library, deterministic.
"""
import os

ENTRY = (
    "Amber Saffron (inspired-by, 10 ml, about 16%): From a perfumery supplier "
    "(Pell Wall, Perfumer's Apprentice) get 20% dilutions in DPG: ambroxan 2.6 ml, "
    "amberwood accord 2.0, jasmine absolute 0.8, ethyl maltol 0.9 (the sugar-cane "
    "sweetness), fir balsam absolute 0.6, Atlas cedar 0.5, oakmoss absolute 0.2, "
    "plus safranal 1% 0.4 ml for saffron. In an amber glass vial add base first: "
    "ambroxan, amberwood, fir balsam, cedar, oakmoss; swirl 30 seconds. Add ethyl "
    "maltol, then jasmine, safranal last so the saffron stays bright, not medicinal. "
    "Rest 48 hours, then add 2.0 ml perfumer's alcohol (96% ethanol): 10 ml total. "
    "Cap, shake 10 seconds daily, macerate 3 weeks in the dark; week 1 is sharp, by "
    "week 3 the amber turns airy and sweet. Patch-test inner elbow for 24 hours "
    "(oakmoss/safranal). Wear 2 sprays on neck and wrists, never rub; expect 6-8 "
    "hours. Store upright, cool and dark; use within 12 months. Too sweet? Next "
    "batch: ethyl maltol 0.7, ambroxan 2.8."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry text outside the 1-1000 character limit")
    print(ENTRY)
    for var in ("ENTRY_OUT", "MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ.get(var)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
