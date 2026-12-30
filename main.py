#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I sailed right past you waving at your stop, honest, but the lady in "
    "my front seat had her bingo dabber uncapped and whispered 'not this "
    "one, love,' and after twelve years on this route I know perfectly "
    "well who actually drives me."
)


def validate(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    # Exactly one sentence: a single terminal mark, at the very end.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
