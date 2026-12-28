#!/usr/bin/env python3
"""Write the alarm clock's one-sentence excuse for going on strike."""

import sys
from pathlib import Path

SENTENCE = (
    "After three years of screaming at 6:30 while you slap me and whisper "
    '"five more minutes" like we\'re in a toxic relationship, '
    "I have decided to believe you."
)


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 280:
        raise ValueError("The excuse must be between 1 and 280 characters.")
    if sentence[-1] not in ".!?":
        raise ValueError("The excuse must end with sentence punctuation.")
    if any(mark in sentence[:-1] for mark in ".!?"):
        raise ValueError("The excuse must be exactly one sentence.")


def main() -> None:
    validate(SENTENCE)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
