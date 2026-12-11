"""Write the laptop's dying one-liner to /output/entry.txt."""

import os

LINE = "I leave everything to my charger — she was the only one who ever gave me energy."


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
