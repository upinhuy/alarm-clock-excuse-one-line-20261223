#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you.

The line is the alarm clock speaking in its own voice, guilty for
hitting snooze on itself because its owner looked too peaceful to wake.
"""

import os

LINE = (
    "I rang at six, you looked so peaceful I felt guilty, "
    "so I hit snooze on myself \u2014 and dreamed I was a church bell."
)


def main():
    # The gate allows 1 to 160 characters, one line, no links.
    assert 1 <= len(LINE) <= 160, "line must fit the 1-160 character gate"
    assert "\n" not in LINE and "http" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
