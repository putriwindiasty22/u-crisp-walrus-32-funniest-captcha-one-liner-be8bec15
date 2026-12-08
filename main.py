#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "Click every square with a bicycle. Take your time \u2014 I already know "
    "you're a robot; I'm just letting you fail politely, one square at a time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
