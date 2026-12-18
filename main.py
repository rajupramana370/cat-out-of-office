#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's auto-reply to /output/entry.txt."""

import os

LINE = (
    "Thank you for contacting my human. She is on vacation, so I am now "
    "in charge of the house, the inbox, and the chair you were hoping to "
    "sit in. Dinner remains at six."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without permission for /output: fall back to ./entry.txt
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
