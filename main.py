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


def main() -> None:
    # Enforce the competition gate before writing: 1-140 characters,
    # exactly one non-empty line, at most 20 words.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-140")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be exactly one non-empty line")
    if len(LINE.split()) > 20:
        raise ValueError(f"entry is {len(LINE.split())} words, cap is 20")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
