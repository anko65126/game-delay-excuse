"""Produces the studio-delay excuse entry."""

import os

EXCUSE = (
    "We are moving launch by 14 months because our hero can now open doors "
    "with 2 hands, and QA found 1 door in chapter 9 that still opens like "
    "he is apologizing to it."
)


def main() -> None:
    if len(EXCUSE) > 200:
        raise ValueError("excuse exceeds the 200-character limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
