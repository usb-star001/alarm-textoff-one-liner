"""Entry for make.fun's "The 5 A.M. Alarm Clock Text-Off" bounty.

Writes one short funny line, the text an alarm clock would send its owner
at 5 A.M., to /output/entry.txt. Deterministic: every run writes exactly
the same UTF-8 bytes, within the 1-to-140-character gate, ending with a
period and no trailing newline.
"""

import os

LINE = "Last night you told me to ignore your 5:00 snoozes, so I combined all four and spent them on this text."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
