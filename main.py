"""Write the doomsday prediction to the bounty's output file."""

from pathlib import Path


ENTRY = (
    "14 March 2027: mathematicians find the last digit of pi, "
    "and Earth splits at the seam like a cheap suitcase."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
