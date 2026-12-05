#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt.

The program is fully deterministic: it always writes the same single line,
then makes the file world-readable so the grader can read it.
"""

import os

LINE = (
    "The update rebooted my laptop at 3 a.m. to install a feature I had "
    "already turned off, then asked me to rate the experience."
)

# The gate allows 1 to 140 characters; the line is 124, the file 125
# with its trailing newline. Fail loudly rather than submit an invalid line.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        os.chmod(OUTPUT_DIR, 0o755)
    except OSError:
        pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
