#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line joke about office life to /output/entry.txt.
No network access, no reading anything outside this repository.
"""

import os

JOKE = "Our deadline has been extended so many times HR just enrolled it in the retirement plan."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
