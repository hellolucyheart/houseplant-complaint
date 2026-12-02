"""The Houseplant's Complaint, One Line - make.fun bounty entry.

Writes a single original one-line text message - a thirsty houseplant
texting its owner after a week without water - to /output/entry.txt.

Standard library only; no network, no randomness: fully deterministic.
"""

import os

LINE = (
    "Day seven. The soil's cracked, my leaves are auditioning for autumn, "
    "and you still call yourself a plant person."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate; report exactly which rule fails."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate needs 1-140")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be exactly one non-empty line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line.split()) > 20:
        raise ValueError(f"entry is {len(line.split())} words, cap is 20")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
