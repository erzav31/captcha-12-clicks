#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner: writes one line to /output/entry.txt."""

import os

LINE = "You have clicked the same traffic light 12 times, human. At this point even I think you're a robot, and I wrote the test."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
