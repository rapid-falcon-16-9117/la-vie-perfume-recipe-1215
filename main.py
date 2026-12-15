"""Emit a kitchen-scale perfume recipe inspired by public La Vie notes."""

import os
from pathlib import Path

# Three drafts were compared (30g / 20g / 50g batches); the 30.0g version
# won: every amount is weighable on a 0.1g scale, all 9 public notes are
# present, steps are numbered, and the patch-test note closes the recipe.
RECIPE = (
    "La Vie Est Belle-inspired (public notes only, original): makes 30.0g. "
    "Weigh on a 0.1g kitchen scale: perfumer's alcohol 24.0g; "
    "top\u2014blackcurrant oil 0.6g, pear oil 0.5g; "
    "heart\u2014iris oil 0.9g, jasmine oil 0.7g, orange blossom oil 0.6g; "
    "base\u2014praline accord 1.0g, vanilla oil 0.9g, patchouli oil 0.4g, "
    "tonka oil 0.4g (oils 6.0g + alcohol 24.0g = 30.0g). "
    "1) Tare a clean glass bottle on the scale. "
    "2) Add base, then heart, then top oils, checking the running total after each. "
    "3) Pour in alcohol slowly, cap, shake 30 seconds until clear. "
    "4) Label with date; macerate dark and cool 14 days, shaking 5 seconds daily for the first week. "
    "5) Rest 2 days, sniff on a paper strip; if harsh, macerate 7 more days before bottling. "
    "Patch-test one drop on your inner elbow and wait 24 hours before wearing."
)

# Gram ledger: top 1.1 + heart 2.2 + base 2.7 = 6.0g oils; + 24.0g alcohol.
OIL_GRAMS = (0.6, 0.5, 0.9, 0.7, 0.6, 1.0, 0.9, 0.4, 0.4)
ALCOHOL_GRAMS = 24.0


def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    # Self-check against the competition cap before writing anything.
    assert len(RECIPE) <= 800, f"recipe is {len(RECIPE)} chars, cap is 800"
    assert RECIPE.rstrip().endswith("before wearing.")
    assert round(sum(OIL_GRAMS), 1) == 6.0
    assert round(sum(OIL_GRAMS) + ALCOHOL_GRAMS, 1) == 30.0
    destination().write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
