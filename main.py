"""Kitchen Scale, No Drops: a 30g inspired-by La Vie Est Belle blend.

Writes the recipe text to /output/entry.txt. The amounts are grams a
beginner can weigh on a 0.1g kitchen scale, and they add up to 30.0g.
"""

import os

ENTRY = (
    "Kitchen Scale, No Drops: inspired-by La Vie Est Belle (30g). "
    "You need a 0.1g scale, dark 30ml spray bottle, clean pipettes, and "
    "ready fragrance accords, not fresh fruit. "
    "1) Tare the bottle between oils; weigh base first: praline accord "
    "0.7g, vanilla 0.6g, tonka bean 0.4g, patchouli 0.3g. "
    "2) Heart: iris 0.5g, jasmine 0.5g, orange blossom 0.4g. "
    "3) Top: pear accord 0.6g, blackcurrant accord 0.5g. "
    "4) Add perfumer's alcohol 25.5g; total 30.0g, 15% fragrance. "
    "Cap, shake 30 seconds, label with the date, macerate 14 days in a "
    "drawer, shaking daily in week one. Test on paper at day 7 and 14; "
    "if alcohol still bites, rest 3 more days. Too sweet? Next batch: "
    "praline 0.5g, alcohol plus 0.2g. One spray first. "
    "Patch-test a drop inside your elbow, wait 24 hours, and wear it "
    "only if skin stays calm."
)

# Every public note the brief names, checked before anything is written.
NOTES = (
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka",
)
# Ingredient weights in grams, listed in weighing order; the alcohol is last.
GRAMS = (0.7, 0.6, 0.4, 0.3, 0.5, 0.5, 0.4, 0.6, 0.5, 25.5)


def main() -> None:
    for note in NOTES:
        assert note in ENTRY, note
    assert abs(sum(GRAMS) - 30.0) < 1e-9
    assert 1 <= len(ENTRY) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
