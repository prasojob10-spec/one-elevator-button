"""One line in the voice of an elevator button already lit.

When run, it writes one line (143 characters) to /output/entry.txt
and prints the same line: the button, pressed a second time,
answers back.
"""

import os

LINE = "I was already glowing. Your second press didn't summon the elevator, it just announced to nine strangers that you panic in vertical situations."


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
