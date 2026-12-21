#!/usr/bin/env python3
"""Write one funny line: the cat's excuse for knocking it over."""
import os

LINE = (
    "I didn't knock it off, I conducted a surprise gravity audit: "
    "your mug failed, your coaster is a liar, and I expect a treat for my findings."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
