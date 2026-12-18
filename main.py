import os

ENTRY = """Vanilla-Bean Coffee Room Scent (makes 100 ml)
Ingredients: 40 g coarsely ground dark-roast coffee; 1 vanilla bean (about 3 g), split and scraped; 3 g cocoa nibs; 4 g dried orange peel; 2 g cinnamon bark; 1 g fine sea salt; 100 ml water at 80 C.
1. Put everything except the water in a heatproof jar. Pour the water over, cover, and steep 20 minutes without boiling.
2. Strain into a small ceramic dish, pressing the grounds once only, then set the dish where air moves gently.
3. Refresh daily with 30 ml hot water; replace the mixture after 3 days. Room scent only: never apply to skin or heat over a flame.
Scent: warm espresso rounded by vanilla pod and cocoa, lifted by orange peel and cinnamon—dessert in a quiet hotel lounge, never cloying."""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
