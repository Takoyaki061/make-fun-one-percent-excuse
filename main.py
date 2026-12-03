"""The One Percent Excuse — a laptop's last words at 1% battery.

Writes exactly one line to /output/entry.txt: the excuse the laptop gives
as it dies at one percent battery. Deterministic: the same line every run.
"""

import os

LINE = "I could run another hour on spite alone, but spite isn't a power source\u2014I checked."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
