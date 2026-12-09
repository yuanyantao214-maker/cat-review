#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, in the cat's own voice,
to /output/entry.txt (and prints it to stdout).
Deterministic: no randomness, no network, no LLM call, so the
sandbox grading sees the same line every run.
"""

import os

LINE = (
    "I watched you chase a promotion for three years. "
    "I chased a red dot for three seconds. I caught mine."
)


def main() -> None:
    assert len(LINE) <= 199, f"line is {len(LINE)} chars, limit is 199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
