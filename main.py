"""Write one line of advice for someone starting over to /output/entry.txt.

The line gives what ended a bounded moment of grief, then restores one
ordinary morning: continuity, not a rebuilt life, is the first step.
"""

import os

LINE = (
    "Grieve what ended for ten honest minutes, then restore one "
    "ordinary morning\u2014same cup, same walk, same song."
)


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must be 1 to 120 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
