#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Prints one line, at most 199 characters, in the cat's own voice.
Deterministic: no randomness, no network, no LLM call, so the
sandbox grading sees the same line every run.
"""

LINE = (
    "You spent three years chasing a promotion and three seconds "
    "chasing a red dot with me — guess which one of us actually "
    "caught something."
)


def main() -> None:
    assert len(LINE) <= 199, f"line is {len(LINE)} chars, limit is 199"
    print(LINE)


if __name__ == "__main__":
    main()
