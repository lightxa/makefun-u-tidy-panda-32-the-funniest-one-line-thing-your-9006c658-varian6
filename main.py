"""Write the dying laptop's one-line last words to /output/entry.txt.

Angle: the owner cranks screen brightness to maximum at 1% battery.
Voice: resigned sarcasm; the punchline lands in the final words.
"""
import os

LINE = "You just cranked my brightness to 100% at 1%. Fine, suicide pact it is."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
