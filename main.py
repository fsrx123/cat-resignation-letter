"""Write the cat's formal one-line resignation letter to entry.txt."""

from pathlib import Path


LETTER = (
    "I hereby resign: since the automatic feeder arrived, "
    "my 6 a.m. screaming has been made redundant, and I refuse retraining "
    "as a lap cat."
)


def main() -> None:
    """Write only the letter, as a single line, to entry.txt."""
    Path("entry.txt").write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
