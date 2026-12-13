"""One line to your boss you'd never send, for the make.fun bounty."""

import os

LINE = (
    "Mr. Hartono, you presented my idea on slide 9 of final_v7_REAL with "
    "your name on it, then pinged me at 2 a.m. for a 'quick question.' "
    "Here's mine: who do I invoice for the promotion?"
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
