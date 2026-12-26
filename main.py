#!/usr/bin/env python3
"""Write an original inspired-by Black Opium kitchen-perfumery recipe."""
import os
import sys

ENTRY = """Midnight Roast, Vanilla Afterglow (original inspired-by, not a dupe)
20.00g batch: 3.80g oils (19%) + perfumer's alcohol 16.20g.
Top: pear accord 0.30g, pink pepper oil 0.15g, orange blossom absolute 0.35g.
Heart: black coffee CO2 extract 1.10g, jasmine absolute 0.45g.
Base: vanilla absolute 0.90g, patchouli oil 0.25g, cedarwood oil 0.30g.
Coffee leads, dark and bitter; vanilla close behind makes a deep gourmand, not cafe/dessert. Pear, pepper and florals lift; patchouli/cedar ground without swamping.
Mix: weigh (0.01g scale) into amber glass. Stir vanilla, coffee, patchouli, cedar into half the alcohol till dissolved; add jasmine/orange blossom, then pear/pink pepper; top with remaining alcohol, swirl. Never heat near flame.
Macerate sealed, dark/cool 14 days, shaking daily in week 1. Chill 2h, paper-filter, bottle; cure 7 more days before use.
Safety: patch-test inside elbow, wait 24-48h. Allergens/sensitisers present; stop if red/itchy, avoid broken skin/eyes, keep from flame."""

def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
