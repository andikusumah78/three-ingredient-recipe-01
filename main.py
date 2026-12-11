#!/usr/bin/env python3
"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 chars) to /output/entry.txt: three cheap ingredients
and the one trick that makes the dish taste like fine dining.
Pure Python 3.13 standard library only.
"""

import os

LINE = (
    "Melt 100g butter low and slow until amber and nutty, swirl in "
    "spaghetti with a splash of its starchy water till glossy, bury in "
    "parmesan: a $30 plate for $3."
)

INGREDIENTS = ("butter", "spaghetti", "parmesan")


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line, "entry must be one line"
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        assert ingredient in lowered, f"missing ingredient: {ingredient}"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
