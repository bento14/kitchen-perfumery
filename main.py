"""Kitchen Perfumery: an original inspired-by recipe.

Writes one short DIY perfume recipe (<=800 chars) to /output/entry.txt.
Built only from La Vie Est Belle's public notes; not its formula.
"""
import os

ENTRY = """Kitchen Perfume Inspired by La Vie Est Belle (public notes, not its formula)
Bright pear-blackcurrant, powdery iris, warm praline-vanilla. 30.0g spray; skin-safe fragrance oils, 0.1g scale.
Top: blackcurrant 0.4g, pear 0.6g.
Heart: iris 0.9g, jasmine 0.6g, orange blossom 0.6g.
Base: praline 1.2g, vanilla 0.9g, patchouli 0.3g, tonka bean 0.5g.
Perfumer's alcohol 24.0g. (Oils 6.0g + alcohol 24.0g = 30.0g.)
1. Tare a clean, dry glass cup on the scale. Add oils in order, taring after each; stir 30 seconds.
2. Add alcohol, stir 30 seconds, funnel into a 50ml amber spray bottle; cap, label, date.
3. Rest 14 days in a dark cupboard, shaking 5 seconds daily for 7 days. Paper-test; if sharp, rest 7 more days.
Patch-test first: dab inside your elbow, wait 24 hours, wear only if skin stays calm.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
