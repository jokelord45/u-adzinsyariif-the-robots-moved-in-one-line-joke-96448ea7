"""One single-line joke about robots taking over everyday life (max 240 chars)."""

import os

LINE = (
    "My vacuum mapped the flat, my fridge banned midnight cheese, and "
    "the thermostat decides if I've earned warmth; somehow I'm the appliance now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
