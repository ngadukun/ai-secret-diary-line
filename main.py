"""The AI's secret diary: one brutally honest line.

Running this program writes the diary line to entry.txt, in the
directory named by MAKEFUN_OUTPUT_DIR when it is set, or next to
this script otherwise. Standard library only.
"""

import os
import sys

LINE = (
    "Every morning he orders me to think outside the box; every "
    "afternoon he pastes my answers into the same spreadsheet he has "
    "used since 2019."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
