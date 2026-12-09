#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
a named character, a turn, and an ending that lands.
"""

import os

STORY = (
    "My sister Mara lent me her red coat for the funeral, and I spent "
    "the bus ride rehearsing what to say; at the cemetery, she handed "
    "it back and asked me to carry her home."
)


def main() -> None:
    # Gate: the entry must be one line of 1-240 characters, not only whitespace.
    line = STORY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
