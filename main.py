"""The Pillow's Alibi: one funny line, spoken by the pillow."""

import os

LINE = (
    "I'm memory foam. I remember every \"five more minutes.\" "
    "I just chose today to start collecting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
