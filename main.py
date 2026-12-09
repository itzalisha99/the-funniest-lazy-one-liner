#!/usr/bin/env python3
"""The Funniest Lazy One-Liner -- make.fun bounty entry.

Writes a single lazy one-liner (no longer than 200 characters) to
/output/entry.txt and prints exactly that line to stdout.
The line is fixed text, so the output is byte-identical on every run.
"""

import os

LINE = (
    "I put my phone charger across the room so I'd have to get up "
    "to use it \u2014 now I just don't use my phone."
)


def verify(path):
    """Read the written file back and prove it meets the gate.

    The gate accepts UTF-8 text of 1 to 200 characters that is not only
    white space, so a failed check here must fail loudly instead of
    letting a bad entry reach the judge.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    if text != LINE:
        raise ValueError("entry.txt does not match the line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d characters, must be 1-200" % len(text))
    if text.strip() == "":
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    verify(path)
    print(LINE)


if __name__ == "__main__":
    main()
