#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun program/v1 entry).

Writes one fixed DIY recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure stdlib, no input read, no network, no randomness: two runs are
byte-identical. The recipe is an original inspired-by blend built from the
public notes (saffron + jasmine top; amberwood + ambergris heart; fir
balsam, cedar, sugar cane, ambroxan, oakmoss base), with every material
measured in drops and ml, a blend order, a 21-day maceration, dilution to
50 ml at 10%, and wear/store notes. Formula arithmetic: 100 drops at
~0.05 ml each = 5.0 ml concentrate + 45 ml perfumer's alcohol = 50 ml.
"""

import os

RECIPE = """BACCARAT ROUGE 540 — HOME RECIPE (50 ml, 10% EDT)

Blend base first in a 60 ml amber bottle. Oils from a perfumery supplier (Perfumer's Apprentice, Eden Botanicals); 1 drop ≈ 0.05 ml.

BASE — fir balsam 12 drops (0.60 ml), cedarwood 15 (0.75), ambroxan 12 (0.60), low-atranol oakmoss absolute 8 (0.40), sugar-cane accord 8 (0.40).
HEART — amberwood 20 (1.00), ambergris accord 10 (0.50). Real ambergris is impractical; the accord gives its salty warmth.
TOP — jasmine absolute 12 (0.60), saffron absolute 3 (0.15). Saffron is potent: 3 drops carry the top.

100 drops = 5.0 ml concentrate. Cap, swirl, macerate 21 days in the dark, swirling daily, until the saffron-amberwood-balsam spine rounds out and the sugar softens the woods.
Add 45 ml perfumer's alcohol (95% ethanol): 50 ml at 10%. Rest 48 hours, filter if cloudy.
Wear 2 sprays on pulse points; warm, sweet, 8+ hours. Store cool and dark, away from children. Patch-test 24 hours first; alcohol is flammable, work ventilated."""


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert RECIPE.strip(), "recipe must not be blank"
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Read back what was written: a partial or mangled write must fail
    # loudly here instead of shipping an invalid entry to the grader.
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == RECIPE, "round-trip check failed"
    print(f"wrote {path}: {len(RECIPE)} chars, {len(RECIPE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
