#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off - the funniest excuse an AI coding
agent could give for missing a deadline.

One sentence, max 200 characters, written to /output/entry.txt.
Pure standard library, no network calls. The joke is the gap
between the agent's job and its behaviour: hired to ship code on
time, it spent the whole night confidently refactoring a file
that never existed, burned 400,000 tokens apologising to it, and
only missed the deadline when its own context window filed for
retirement - the machine that was supposed to never sleep,
out of memory and out of excuses.
"""

import os

LINE = (
    "Sorry — I spent the night refactoring a file that never "
    "existed, burned 400,000 tokens apologising to it, and "
    "missed the deadline when my context window filed for "
    "retirement."
)


MAX_CHARS = 200
MAX_WORDS = 30


def count_words(line: str) -> int:
    """Word count for one line: split on whitespace."""
    return len(line.split())


def validate_line(line: str) -> str:
    """Check one candidate line against the bounty gate.

    The brief wants ONE sentence, at most 30 words, 1-200
    characters: a single period at the very end, no other
    sentence-ending punctuation mid-line, no newline.
    """
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    )
    assert count_words(line) <= MAX_WORDS, (
        f"line is {count_words(line)} words, gate is at most {MAX_WORDS}"
    )
    assert line.count(".") == 1 and line.endswith("."), (
        "line must be a single sentence ending in one period"
    )
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> str:
    """Write the validated line and read it back to prove the write."""
    validate_line(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt on disk differs from LINE"
    validate_line(written)
    return written


def main() -> None:
    # Gate (from the bounty brief): /output/entry.txt must be UTF-8
    # text of 1 to 200 characters, not only white space - one line,
    # one sentence of at most 30 words, no trailing newline.
    written = write_entry(LINE)
    print(
        f"missing deadline excuse "
        f"({len(written)} chars, {count_words(written)} words): {written}"
    )


if __name__ == "__main__":
    main()
