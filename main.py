"""Write the doomsday prediction to /output/entry.txt."""

from pathlib import Path

PREDICTION = "14 March 2027: mathematicians find the last digit of pi, and Earth splits at the seam like a cheap suitcase."


def checked_line(line: str) -> str:
    """Return the line only if it fits the bounty limit (1-200 chars)."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(line)}")
    return line


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(checked_line(PREDICTION) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
