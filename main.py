#!/usr/bin/env python3
"""Toast-first, vanilla-last room scent: write ENTRY to ENTRY_OUT (default /output/entry.txt)."""
import os
from pathlib import Path

ENTRY = """Toast First, Vanilla Last: A Balanced Coffee-Vanilla Room Scent

Most simmer pots boil vanilla from the start and turn sweet and flat.
Reverse it: dry-toast the coffee first, add vanilla off the heat, and
it stays bright, not cloying.

INGREDIENTS
- 750 ml water, plus more to top up
- 3 tablespoons (18 g) whole coffee beans, lightly cracked (rolling pin)
- 1/2 vanilla pod, split lengthways, seeds scraped out
- 1 tablespoon (12 g) dark brown sugar
- 1 small cinnamon stick (about 3 g)
- 2 strips orange peel, each about 5 cm, pith trimmed
- 1/8 teaspoon fine salt

METHOD
1. Dry-toast beans and cinnamon in a small saucepan over medium-low
   heat, shaking for 90 seconds, until glossy and freshly roasted.
   Do not let them smoke.
2. Pour in the water at once to stop the toasting. Add sugar, peel,
   and salt; the salt stops the sweetness reading as candy.
3. Hold at the barest simmer, uncovered, for 20 minutes. Top up with
   hot water if the level drops by a third.
4. Off the heat, stir in vanilla seeds and pod half, cover, steep
   10 minutes. Late vanilla is the trick: its best aroma boils away.
5. Uncover on the lowest heat, warm never boiling, as long as you
   like. Add a splash of water every 30 minutes; remake after 2 hours.

THE AROMA
Toasted coffee and warm spice first, like a cafe door opening; then
clean vanilla on top, with a faint orange lift. Nothing shouts:
coffee gives depth, vanilla polish, citrus keeps it awake.

Room scent only: do not drink, do not apply to skin, use no flammable
solvents, and never leave a simmering pan unattended.
"""


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
