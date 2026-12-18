"""The Houseplant Has My Sunbeam.

A program that writes one short text to /output/entry.txt: a single line,
at most 25 words, in which a house cat formally resigns from its job of
living with its human. The letter is left, as such letters are, where
management will find it after dinner.

Standard library only, no network, deterministic: every run writes the
same line, so the text the judge reads is the text in this file.
"""

import os
import sys

# The resignation itself. Twenty-two words: the formal address, the
# effective time (after dinner, obviously), the handover to a successor
# already trained in the two core duties of the post -- occupying the
# sunbeam and ignoring the human professionally.
LETTER = (
    "Dear Management, I resign after dinner; the houseplant will cover "
    "my duties — it already sits in my sunbeam and ignores you professionally."
)

MAX_WORDS = 25
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check(letter: str) -> None:
    """Fail loudly rather than submit a letter outside the brief."""
    if "\n" in letter or "\r" in letter:
        raise ValueError("the letter must be a single line")
    words = letter.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"the letter is {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(letter) <= MAX_CHARS:
        raise ValueError(f"the letter is {len(letter)} characters, limit is {MAX_CHARS}")
    if not letter.strip():
        raise ValueError("the letter must not be only white space")


def write_letter(path: str = OUTPUT_PATH) -> str:
    check(LETTER)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LETTER + "\n")
    return LETTER


def main() -> int:
    letter = write_letter()
    print(letter)
    print(f"({len(letter.split())} words, {len(letter)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
