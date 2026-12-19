"""Grandma's Funniest One-Liner — make.fun entry.

Writes grandma's one-line text to /output/entry.txt (at most 120 characters).
"""
import os

ENTRY = (
    "Honey, I beat Grandpa at cards — he says the Wi-Fi cheated, "
    "so he's unplugging the router for a rematch."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
