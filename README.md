# Kitchen Perfumery

One short, simple DIY perfume recipe inspired by La Vie Est Belle, built
only from its public notes (blackcurrant, pear, iris, jasmine, orange
blossom, praline, vanilla, patchouli, tonka bean). An original
inspired-by blend — not the proprietary formula.

`main.py` writes the recipe (796 characters, within the 800-character
gate) to `/output/entry.txt`:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The recipe makes a 30.0g spray: 6.0g skin-safe fragrance oils
(top 1.0g / heart 2.1g / base 2.9g, smallest amount 0.3g so a 0.1g
kitchen scale can weigh it) + 24.0g perfumer's alcohol, with tare-after-
each mixing steps, a 14-day maceration rest, and a closing patch-test
note. See `CANDIDATES.md` for the 15 angles considered and the
criterion-sliced gate that picked this one.
