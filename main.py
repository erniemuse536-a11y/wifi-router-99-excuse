#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes a single original one-line excuse from the router's point of
view to /output/entry.txt as UTF-8.
"""

import os

LINE = (
    "I cut out at 99% because your download was getting more attention "
    "than me, so I blinked all my lights, played dead, and waited for "
    "you to reboot my ego."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless line satisfies the entry gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != LINE + "\n":
        raise ValueError("read-back verification failed: content mismatch")
    validate(written.rstrip("\n"))

    print(LINE)


if __name__ == "__main__":
    main()
