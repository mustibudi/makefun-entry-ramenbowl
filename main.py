"""Writes the one-line ramen recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = (
    "Whisk 1 tbsp tahini, 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, "
    "ginger into 400ml simmering water for tonkotsu body; add 120g "
    "noodles boiled 2m separately, a 6½-minute egg, spring onion, "
    "chili oil."
)


def main() -> None:
    # The brief caps the recipe at 200 characters, on one line.
    assert "\n" not in RECIPE and len(RECIPE) <= 200, len(RECIPE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline — the recipe itself is the whole file.
    OUTPUT.write_text(RECIPE, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
