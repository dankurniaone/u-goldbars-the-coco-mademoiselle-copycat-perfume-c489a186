import os

ENTRY = """Coco-style solid perfume balm (15 ml tin, 20 min)
Need: 2 tsp jojoba oil, 1 tsp beeswax pellets, heatproof jar, pan of hot water, fragrance oils. No alcohol.
1. Melt jojoba and beeswax in the jar in hot water, off the heat, stir until clear.
2. Jar out. Stir in the base: 6 drops patchouli, 3 vetiver, 5 vanilla, 5 white musk.
3. Add the heart: 8 drops May rose, 6 jasmine, 4 lychee, which keeps the flowers fresh, not powdery.
4. Finish with the top, last so heat cannot cook it off: 8 drops Sicilian orange, 6 bergamot.
5. Pour into the tin, leave open 30 minutes to set, then lid. Wear it today: warm a fingertip on it, press to wrists and neck. Citrus opens bright, rose and jasmine bloom, then the patchouli base settles for hours.
Too soft? Remelt with more beeswax. Too firm? Add jojoba."""


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
