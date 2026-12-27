"""Write the fridge's one-line complaint to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "You bought kale to become a better person, buried it under pizza, "
    "and now open me every night like I'm hiding the version of you "
    "who meal-preps."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
