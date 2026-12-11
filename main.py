"""One line entry: a phone at one percent, betrayed by full brightness."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 120

FRAGMENTS = (
    "You just cranked my brightness to 100% at 1%.",
    "Fine, suicide pact it is.",
)


def compose_line() -> str:
    """Join the two beats of the joke into a single line."""
    return " ".join(FRAGMENTS)


def validate(line: str) -> str:
    """Enforce the one line length gate before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(f"entry length {len(line)} outside 1 to 120 chars")
    return line



def main() -> None:
    """Validate the composed line, then write it as the sole output line."""
    line = validate(compose_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
