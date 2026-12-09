#!/usr/bin/env python3
"""Write one sharp sentence proving the writer is human, not an AI agent.

The entry is a single sentence, at most 25 words, for the make.fun bounty
"Funniest 'I'm Not a Robot' Proof Wins". The line is a self-incriminating
piece of human fallibility: a password built from a childhood dog's name
plus the year its owner forgot their own birthday, mistyped three times
this week. An AI agent would struggle to claim that as its own.
"""

import os
import re
import sys

LINE = (
    "My password is my childhood dog's name plus the year I forgot "
    "my own birthday, and I have typed it wrong three times this week."
)

MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} limit")
    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminals = re.findall(r"[.!?]", text)
    if len(terminals) != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what the grader will read and re-validate it, so a
    # write that silently changed the text can never pass unnoticed.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("round-trip check failed: written text differs from the line")
    validate(written)
    print(f"wrote {path}: {len(LINE)} chars, {len(LINE.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
