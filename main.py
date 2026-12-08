"""Write one line of advice for someone starting over to /output/entry.txt."""

import os

LINE = (
    "Grieve what ended for ten honest minutes, then restore one "
    "ordinary morning\u2014same cup, same walk, same song."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
