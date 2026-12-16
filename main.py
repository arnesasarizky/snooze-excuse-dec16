#!/usr/bin/env python3
"""One excuse for hitting snooze one more time."""
import os

ENTRY = (
    "The alarm and I renegotiated: nine more minutes, "
    "and in exchange I stop calling it a liar."
)


def write_entry(text: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
