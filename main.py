import os

TEXT = """Morning Citrus Rose, an inspired-by blend, not a copy. 30g batch, 15% oils.
Need: 0.01g scale, glass jar, spray bottle, coffee filter. Use fragrance oils/accords; tare the jar.
Base: patchouli 0.60g, vetiver 0.30g, vanilla 0.45g, white musk 0.30g.
Heart: May rose 0.60g, jasmine 0.45g, lychee accord 0.30g.
Top: Sicilian orange 0.90g, FCF bergamot 0.60g. Oils total 4.50g.
1) Stir base+heart in jar, rest 48h to soften patchouli before citrus.
2) Add top oils, then 25.50g perfumer's alcohol or 96% ethanol. Stir 1 min.
3) Seal and keep dark 14 days. Shake gently daily in week 1.
4) If cloudy, chill overnight, then coffee-filter into the spray bottle.
Smells citrus-bright, then rosy, then warm and musky. Patch-test first; check supplier IFRA limits, avoid eyes, sun, flame."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
