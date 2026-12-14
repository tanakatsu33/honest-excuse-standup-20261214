#!/usr/bin/env python3
"""The Honest Excuse: write the one-line excuse to /output/entry.txt."""

import os

LINE = "I said 'nearly done' in Monday's standup because I wanted you to have a good morning. By Thursday I was maintaining your happiness full-time."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
