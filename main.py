"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes exactly one line (97 of 120 allowed characters) to
/output/entry.txt and prints it. No dependencies, no network,
no randomness: two runs are byte-identical.
"""

import os

LINE = (
    "THIS IS MOM. I FOUND THE CAPS. DINNER SUNDAY. BRING DESSERT. "
    "THE PHONE IS AT 4% LIKE YOUR FATHER."
)
MAX_CHARS = 120  # gate cap from competition.yaml
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """The single mom text, validated against the gate."""
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    return LINE


def main() -> None:
    text = entry_text()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # No trailing newline in the file: the gate counts characters,
    # and one clean line is the whole entry.
    print(text)


if __name__ == "__main__":
    main()
