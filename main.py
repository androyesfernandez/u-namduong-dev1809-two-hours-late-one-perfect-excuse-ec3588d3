"""Froze My Own Alarm.

A two-hours-late excuse in a single line: the phone went into the
freezer to stop the scrolling, the alarm froze with it, and the only
honest repair is speed plus coffee. This program writes that exact
line to the entry output file.
"""

import os

# The winning excuse. Keep it exact: 24 words, one breath, no padding.
LINE = (
    "sorry sorry \u2014 put my phone in the freezer to stop scrolling "
    "and froze my own alarm. awake now, there in 10, coffee's on me"
)


def check_line(line):
    """Self-check: the excuse must stay within the contest limits.

    One line only: an embedded newline would silently turn the entry
    into two lines, so reject it here before anything is written.
    """
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    words = len(line.split())
    chars = len(line)
    assert 1 <= words <= 25, f"word count out of range: {words}"
    assert 1 <= chars <= 180, f"char count out of range: {chars}"
    return words, chars


def write_entry(line):
    """Write the line plus a newline, preferring /output/entry.txt.

    If /output is not writable (for example when testing locally),
    fall back to ./output/entry.txt relative to the working directory.
    Returns the path that was written.
    """
    for target in ("/output/entry.txt", os.path.join(".", "output", "entry.txt")):
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    words, chars = check_line(LINE)
    path = write_entry(LINE)
    print(LINE)
    print(f"wrote {path}: {words} words, {chars} chars")


if __name__ == "__main__":
    main()
