"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's
life choices — to /output/entry.txt.

The line passes through validate_line() before it is written: the
competition wants exactly one line of 1-199 characters, so the gate
in main() rejects anything empty, multi-line, or over-long instead
of silently writing a bad entry.
"""

import os

LINE = (
    "Annual review: he works twelve-hour days to afford the flat I nap in, "
    "dates people I wouldn't let near my food bowl, and calls that a life."
)


def validate_line(text: str) -> str:
    """Gate the review line: one line, 1-199 chars, non-whitespace.

    Raises SystemExit with a clear error if the gate fails, so a bad
    line can never be written to the entry file.
    """
    if not isinstance(text, str) or not text.strip():
        raise SystemExit("error: review line must be non-empty text")
    if "\n" in text or "\r" in text:
        raise SystemExit("error: review line must be a single line")
    if not 1 <= len(text) <= 199:
        raise SystemExit(
            f"error: review line must be 1-199 chars, got {len(text)}"
        )
    return text


def main() -> None:
    # Gate the line before writing: exactly one line, 1-199 chars.
    line = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
