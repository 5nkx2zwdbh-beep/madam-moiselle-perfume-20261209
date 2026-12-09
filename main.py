#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume (inspired-by recreation).

Writes a compact DIY recipe to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output): every public note with its share of the oil blend,
the ethanol dilution, maceration, and the two safety notes that matter
(patch test, citrus phototoxicity). Percentages of the oil blend sum
to 100, checked below. Deterministic, standard library only.
"""

import os

# Share of the fragrance-oil blend, by note, top to base.
BLEND = {
    "orange": 9, "mandarin": 7, "bergamot": 8, "orange blossom": 5,
    "Turkish rose": 11, "jasmine": 8, "ylang-ylang": 6, "mimosa": 5,
    "patchouli": 13, "white musk": 10, "vanilla": 6, "vetiver": 5,
    "tonka": 4, "opoponax": 3,
}

RECIPE = (
    "18% oils/82% ethanol. Top%: orange 9, mandarin 7, bergamot 8, "
    "orange blossom 5. Heart%: Turkish rose 11, jasmine 8, "
    "ylang-ylang 6, mimosa 5. Base%: patchouli 13, white musk 10, "
    "vanilla 6, vetiver 5, tonka 4, opoponax 3. Macerate 4wk dark, "
    "chill, filter. Patch-test; no sun."
)


def validate(recipe):
    # The gate accepts 1..280 characters of UTF-8 text.
    assert 1 <= len(recipe) <= 280, len(recipe)
    assert sum(BLEND.values()) == 100, sum(BLEND.values())
    for note in BLEND:
        assert note in recipe, note
    return recipe


def main():
    validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(f"wrote {target} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
