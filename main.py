"""Weekend Mademoiselle: an inspired-by DIY perfume recipe.

Writes one short recipe to /output/entry.txt. The blend is built
base-first in the bottle, with lychee as the bridge between the
bright citrus top and the clean musky dry-down.
"""

import hashlib
import os

EXPECTED_SHA256 = "fb29aa3767580e05b62a888e4618b32a1256fda29fcf9869ff7267c2bc56fda3"
EXPECTED_BYTES = 770

RECIPE = """Weekend Mademoiselle — 10 ml inspired-by roller (not the original)
Need: a 10 ml roller bottle, small funnel, perfumer's alcohol (or 190-proof vodka), and these oils in drops.
1. Base first, so it anchors: 4 patchouli, 2 vetiver, 3 vanilla, 4 white-musk fragrance oil. Roll between your palms 30 seconds.
2. Heart: 5 May rose, 4 jasmine, 3 lychee fragrance oil — the lychee bridge keeps the flowers juicy, not powdery.
3. Top last, so it stays bright: 6 Sicilian (sweet) orange, 5 bergamot FCF.
4. Fill to the neck with alcohol, cap, shake 20 seconds. Rest 48 hours in a dark drawer, shaking daily; wear from day three.
Opens sparkling citrus, blooms rose-jasmine with lychee sparkle, settles into clean vanilla musk over earthy patchouli-vetiver. Patch-test first.
"""


def main() -> None:
    data = RECIPE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(RECIPE) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
