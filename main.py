"""Entry program: writes the one-line ramen recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Whisk 1 tbsp tahini, 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil and "
    "grated ginger into 1L simmering water for instant tonkotsu-style body; "
    "boil 120g fresh noodles 2 minutes in a separate pot, drain into warmed "
    "bowls, pour broth over, and top with a 6½-minute egg, spring onion and "
    "chili oil."
)


def main() -> None:
    """Write the single-line entry, refusing any accidental line break."""
    assert "\n" not in ENTRY, "entry must stay one line"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the recipe is exactly one line.
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
