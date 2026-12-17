"""One formal line: the house cat resigns and joins the neighbors."""

import os

PARTS = [
    "Please accept my resignation:",
    "after years of 6 a.m. yowling,",
    "ignored affection,",
    "and a litter box,",
    "I have accepted a position",
    "with the neighbors.",
]


def build_line():
    line = " ".join(PARTS)
    words = line.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("the resignation letter exceeds twenty-five words")
    if not 1 <= len(line) <= 200:
        raise ValueError("the resignation letter exceeds two hundred characters")
    return line


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
