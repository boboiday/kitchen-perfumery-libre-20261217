#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to /output/entry.txt."""
import os

ENTRY = """Kitchen Libre, inspired-by (original blend, not the proprietary formula)
One small 30.00 g bottle. Weigh fragrance oils/accords on a fine scale.
Carrier: perfumer's alcohol 24.00 g
Top: lavender 1.20 g (bridges top and heart), mandarin 0.60 g, blackcurrant 0.30 g, petitgrain 0.40 g
Heart: orange blossom 1.00 g, jasmine 0.60 g
Base: musk accord 0.80 g, vanilla 0.50 g, cedar 0.40 g, ambergris accord 0.20 g
Total: 30.00 g.
Mix: add base, then heart, then top materials to the alcohol in a clean jar. Swirl gently, seal, and keep in a dark, cool cupboard for 2 weeks, shaking gently every few days. Rest 2 days, then funnel into the bottle.
Patch test: dab a little on your inner forearm, wait 24 hours, and do not use it if irritation occurs."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
