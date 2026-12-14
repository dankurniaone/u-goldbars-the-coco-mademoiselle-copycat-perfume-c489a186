import os

TEXT = """Mademoiselle Weekend, a 30 ml spray you mix in one afternoon.
You need: a small spray bottle, 25 ml plain vodka, 1 tsp distilled water, essential oils, vanilla extract, a teaspoon of lychee syrup.
1. Base first, so it anchors: 6 drops patchouli, 3 vetiver, 4 vanilla extract, 5 white musk fragrance oil. Shake 20 seconds.
2. Heart: 6 drops rose, 5 jasmine, stir in the lychee syrup for that juicy lift. Shake again.
3. Top last, so the citrus stays bright: 8 drops sweet orange (the Sicilian sparkle), 6 bergamot. Add the water, shake hard.
4. Rest it overnight in a dark cupboard, shake once in the morning, and spray. Patch-test on your wrist first.
Bright orange opening, rose-jasmine heart with a lychee wink, warm patchouli-vanilla drydown. Keeps about a month; shake before each use."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert "  " not in TEXT and TEXT == TEXT.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
