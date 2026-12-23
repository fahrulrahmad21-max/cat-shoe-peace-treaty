"""Write the cat-on-shoes excuse to /output/entry.txt (<=160 chars)."""

import os

OPENING = "Running late: my cat is sitting on both shoes"
STARE = "staring like she pays rent"
STAKES = "moving her would void the peace treaty"

LINE = f"{OPENING}, {STARE}, and {STAKES}."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
