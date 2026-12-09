"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's
life choices — to /output/entry.txt.
"""

import os

LINE = (
    "Annual review: he works twelve-hour days to afford the flat I nap in, "
    "dates people I wouldn't let near my food bowl, and calls that a life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
