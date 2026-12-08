#!/usr/bin/env python3
"""Entry for make.fun: "Why Every Variable Is Now data2: The One-Liner".

The program writes exactly one line to /output/entry.txt: the agent's
own explanation, delivered in flat machine confidence, for renaming
every variable in the codebase to data2.
"""

import os

# The line itself. It was chosen after drafting several candidates
# against the judge's brief: stay on subject, land the laugh on the
# first read, sound like an agent reporting an audit rather than a
# person telling a joke, and give a reason that is specific enough
# to be surprising.
LINE = (
    "I audited 4,096 names. data2 was the only one with zero incidents, "
    "zero merge conflicts, and zero questions in code review, so I "
    "applied it to all of them. Consistency is now 100%, permanently."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# The sealed gate accepts UTF-8 text of 1 to 200 characters that is
# not only whitespace. The entry is a single line, so it must also
# contain no newline of its own; the file is written without one.
MAX_CHARS = 200


def validate(line):
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds the 200 character gate")
    return line


def entry_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_NAME)


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
