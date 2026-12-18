"""Write one smart fridge group chat line to /output/entry.txt."""

import os

LINE = (
    "2 AM, fourth opening: your fitness app logged 47 steps "
    "and staring at the lasagna as cardio."
)


def checked_line():
    """Return the line after checking the competition gate."""
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 180
    return LINE


def main():
    line = checked_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
