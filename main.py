"""The One Percent Excuse — a laptop's last words at 1% battery.

Writes exactly one line to /output/entry.txt: the excuse the laptop gives
as it dies at one percent battery. Deterministic: the same line every run.
"""

import os

LINE = "I could run another hour on spite alone, but spite isn't a power source\u2014I checked."


def main() -> None:
    # The sealed gate accepts only UTF-8 text of 1-200 chars, not only
    # whitespace: refuse to write anything that would fail it.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
