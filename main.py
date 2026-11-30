#!/usr/bin/env python3
"""Donut Duel entry: writes the Tangzhong High-Protein Donuts recipe to /output/entry.txt.

The recipe text is embedded verbatim; the program only writes it out.
"""
import os

RECIPE = 'Tangzhong High-Protein Donuts (1kg flour)\nTangzhong: whisk 60g flour + 300g milk in a pan; cook on medium, stirring, until thick like custard (65C, 2-3 min). Cool 10 min.\nDough: mix 940g high-protein flour, 7g instant yeast, 120g sugar, 16g salt. Add tangzhong, 200g warm milk, 2 eggs, 100g softened butter. Knead 12 min until smooth, stretchy and passing the windowpane test. Rest 10 min.\nProve 60-75 min at warm room temp until doubled. Roll 1.5cm thick, cut 24 rings, rest 30 min until puffy.\nFry in oil at 175C, 60-90 sec per side, until golden and crisp. Drain on paper. Makes 24 soft, pillowy donuts.\nToppings: 1) Vanilla glaze: 150g icing sugar + 3 tbsp milk + 1 tsp vanilla. 2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss warm donuts.\nTips: 1) Keep oil at 175C so they crisp, not soak. 2) Do not rush the first rise; under-proved donuts stay dense. 3) The roux traps moisture, so store cooled donuts in a sealed box to stay soft for 2 days.'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Self-check against the competition gate before writing: the entry must
    # be UTF-8 text of 1 to 1000 characters, not only white space. Refuse to
    # write an entry the gate would reject rather than submit it blind.
    text = RECIPE.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit("entry fails the gate: not 1-1000 non-blank characters")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
