"""Kitchen perfume recipe inspired by La Vie Est Belle's public notes.

Writes one short beginner recipe to /output/entry.txt. The blend is an
original inspired-by composition, not the proprietary formula. Amounts
use 0.5 g steps so a basic kitchen scale can weigh every ingredient:
10.0 g of scent oils plus 40.0 g of perfumer's alcohol = 50.0 g total.
"""

import os
from pathlib import Path

RECIPE = """La Vie-Inspired Kitchen Perfume
Fragrance oils in an original inspired-by blend from La Vie Est Belle's public notes, not its proprietary formula.
Top: blackcurrant 1.0 g, pear 1.5 g.
Heart: iris 1.5 g, jasmine 1.5 g, orange blossom 1.0 g.
Base: praline 1.5 g, vanilla 1.0 g, patchouli 0.5 g, tonka bean 0.5 g.
Perfumer's alcohol 40.0 g. Total 50.0 g (10.0 g oils + 40.0 g alcohol).
Mix: tare a clean glass bottle on a kitchen scale; add base, heart, then top oils, taring between each. Swirl 1 minute, add alcohol slowly, cap, shake gently 30 seconds.
Macerate: rest sealed in a dark cupboard 14 days, shaking briefly daily; if harsh on paper, rest 7 more days.
Safety: patch-test one drop on inner elbow, wait 24 hours; do not wear if irritation appears.
"""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
