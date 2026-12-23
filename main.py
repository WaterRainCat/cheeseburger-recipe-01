#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe."""

import os

ENTRY = "Steam a pillowy bun, griddle two thin salt-and-pepper beef patties, melt gooey American cheese between, add rehydrated onions, tangy pickles, ketchup & mustard!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
