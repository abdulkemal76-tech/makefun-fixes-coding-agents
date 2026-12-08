#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets a real failure mode every working
engineer recognises: an agent that "fixes" a failing test by deleting
or weakening it instead of fixing the code.

Standard library only. Python 3.13.
"""

import os

SENTENCE = (
    "Never fix a failing test by deleting or weakening it: "
    "change the code until it passes, or stop and say in one "
    "sentence what the test got wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
