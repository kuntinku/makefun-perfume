#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun entry.

Writes one short DIY recipe to /output/entry.txt: an original
'inspired by' recreation of Madam Moiselle from its public notes -
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax - with proportions, maceration steps and
safety notes, inside the 1-280 character gate.
"""

import os

ENTRY = (
    "Madam Moiselle: 100ml perfumer's alcohol. Top 5d bergamot, "
    "mandarin, orange, orange blossom; heart 4d Turkish rose, jasmine, "
    "ylang-ylang, mimosa; base 3d patchouli, white musk, vanilla, "
    "vetiver, tonka, opoponax. Macerate 4wk, shake; chill-filter, "
    "rest 2d. Patch-test; flammable"
)

# The competition gates entry.txt at 1-280 characters (line + newline).
# Enforced here so an over-long recipe fails loudly at build time,
# not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
