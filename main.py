#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe entry.

Writes one beginner DIY perfume recipe (<=1000 chars) to entry.txt.
"""
import os

RECIPE = """Kitchen Black Opium (inspired-by, ~30g, ~17% perfume)
Weigh on a 0.01g scale into a clean glass bottle:
Base: vanilla absolute 1.2g, coffee absolute/CO2 extract 1.0g, cedarwood essential oil 0.6g, patchouli essential oil 0.5g.
Heart: jasmine absolute 0.7g, orange blossom absolute 0.5g.
Top: pear accord (skin-safe fragrance oil) 0.4g, pink pepper essential oil 0.1g.
Perfumer's alcohol (190-proof cosmetic) 25.0g. Total 30.0g.
Mix base first and swirl, then heart, then top. Pour in alcohol slowly, cap and shake 1 minute. Macerate dark and cool 2 weeks, shaking daily the first week; cure 2 more weeks (4 total). Chill overnight, coffee-filter if cloudy, then bottle.
Safety: patch-test 1 spray on inner elbow, wait 24h; stop if red or itchy. External use only; avoid eyes and broken skin. Flammable: keep from flame/heat, children and pets. Jasmine, pink pepper and patchouli can irritate/allergen. Use only skin-safe, IFRA-compliant materials and obey supplier max %."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
