"""Writes the one-line ramen recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = (
    "Whisk 2 tbsp white miso, 1 tbsp soy and 1 tsp ginger into 450ml "
    "hot chicken stock; add 120g curly noodles boiled 3 min separately, "
    "a 6½-minute egg, scallion and 80g corn charred in 15g brown butter."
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
