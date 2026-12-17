"""Houseplant's one-line complaint for make.fun.

Writes a single funny text-message line to /output/entry.txt and prints it.
"""

import os

LINE = "Day 7 without water: I've updated my will - the fern gets the good window, you get the guilt."


def validate(text: str) -> str:
    assert isinstance(text, str) and text.strip(), "line must be non-empty"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert 1 <= len(text) <= 160, f"line must be 1-160 chars, got {len(text)}"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "  " not in text, "no double spaces in a text message"
    return text


def main() -> None:
    text = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Tolerate an unwritable /output (e.g. local runs); printing still works.
        pass
    print(text)


if __name__ == "__main__":
    main()
