#!/usr/bin/env python3
"""Velvet Café No. 9 — a vanilla-coffee room scent recipe.

Writes the recipe text to /output/entry.txt (creating /output if
needed). Standard library only.
"""

import os

RECIPE = """Velvet Café No. 9 — Vanilla-Coffee Room Scent

Ingredients: 18 g medium-roast coffee beans, cracked; 1 vanilla pod (3 g), split, seeds scraped; 5 g brown sugar; 2 g sea salt; 1 cinnamon stick (3 g); 2 cloves; 750 ml water.

Method: 1) Warm beans in a dry pan on low heat 90 seconds, until glossy and nutty, not smoking. 2) Add water, vanilla pod and seeds, sugar, salt, cinnamon, cloves. 3) Heat to 85°C; hold at barest simmer 25 minutes, lid ajar. 4) Rest 10 minutes off heat; strain into a clean jar.

Use: Simmer 250 ml in an open pot up to 2 hours, topping up water; never leave unattended. Refrigerate rest up to 5 days. Room scent only — never on skin or to drink.

Scent: vanilla cream over fresh espresso, soft caramel, a whisper of spice — rich, calm, never bitter.
"""


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"Wrote {output_path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
