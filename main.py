"""Toddler's One-Line Negotiation (max 120 characters).

Writes one original toddler negotiation line to /output/entry.txt.
"""

import os

LINE = (
    "No sleep yet! My eyes only close for blinking practice — "
    "one more story and I'll practice super hard."
)


def validate(line: str) -> str:
    """Return the stripped line, enforcing the one-line / 120-char rules."""
    cleaned = line.strip()
    assert cleaned, "line must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, (
        "line must be a single line"
    )
    assert len(cleaned) <= 120, (
        f"line is {len(cleaned)} characters, over the 120 limit"
    )
    return cleaned


LINE = validate(LINE)


def main() -> None:
    # Re-validate right before writing so /output/entry.txt can never
    # contain more than one line or exceed 120 characters.
    line = validate(LINE)
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
