#!/usr/bin/env python3
"""Write the funniest excuse for missing a meeting to /output/entry.txt.

Entry for make.fun bounty u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65
("The Funniest Excuse for Missing a Meeting"). One short text, one sentence,
no network, no input files: the line is baked in, so both grader runs produce
byte-identical output.
"""
import os

LINE = "I remembered the meeting perfectly \u2014 just three hours after it ended, while eating lunch."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
