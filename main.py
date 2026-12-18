#!/usr/bin/env python3
"""Smart-fridge judgement line, written to /output/entry.txt.

One line, at most 180 characters, no trailing newline. When the
grader's /output is missing, fall back to ./output for local tests.
"""

import os

LINE = (
    "Family update: fourth time at 2 AM staring into my glow at the "
    "cheesecake — at this point, just marry it or bring a fork."
)


def destination():
    # The grader mounts /output; a laptop checkout does not have it.
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
