"""Your Alarm Clock Writes Your Excuse Note — make.fun entry.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt as required by the program/v1 harness.
"""

import os

ENTRY = (
    "I rang at seven. He looked at me like I'd betrayed him, "
    "so I chose our friendship over his job."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Mirror the sealed scorer: UTF-8 text, 1-200 chars, not blank."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
