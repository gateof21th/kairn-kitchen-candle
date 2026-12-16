#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Writes the recipe to /output/entry.txt (gate: UTF-8, 1-1000 chars).
"""
import os

RECIPE = """Mahogany Teakwood, inspired-by (my blend from the public notes)

One 220 g candle in a 250 ml heatproof jar.
- Soy wax flakes: 200 g
- Fragrance, 10% load: 20 g — mahogany 8 g, black teakwood 6 g,
  dark oak 4 g, frosted lavender 2 g
- Cotton wick for a 75 mm jar (e.g. ECO 10), tabbed

1. Stick the wick dead-center; hold it upright with a clothespin.
2. Melt the wax in a jug in simmering water to 80 C (176 F).
3. Off the heat, stir in the fragrance for a full 2 minutes.
4. At 60 C (140 F) pour slowly; tap the jar to free bubbles.
5. Cool 24 hours undisturbed; trim the wick to 5 mm. A dip by the
   wick is normal in soy — level it with a hair dryer on the top.
Cure 10-14 days before burning; soy needs the wait for throw. The
lavender stays at 2 g: a cold edge over the woods, never floral.

Burn safety: first burn 2-3 hours until the melt pool reaches the
glass, never over 4 hours or unattended, stop with 10 mm of wax left.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
