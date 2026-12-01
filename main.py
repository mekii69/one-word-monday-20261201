"""One Word Monday entry: write one word to /output/entry.txt."""

import os

WORD = "Unpaused"


def main() -> None:
    assert 1 <= len(WORD) <= 16 and WORD.strip(), "entry word out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
