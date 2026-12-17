#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Thank you for contacting us. My human is on vacation, so 'us' is now "
    "just me: a cat with no thumbs, no password, and strong opinions about your tone."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
