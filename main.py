#!/usr/bin/env python3
"""Write the fridge's 3 a.m. text message to /output/entry.txt.

One short line, dry and slightly needy: the fridge has been keeping
six-day-old soup alive and has reached its limit.
"""

import os

LINE = (
    "3:12 a.m. We need to talk about the soup: "
    "six days I've kept it alive. I'm a fridge, not a hospice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
