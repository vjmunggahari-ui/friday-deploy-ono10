#!/usr/bin/env python3
"""One line, real pain: deploying on a Friday.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it. Deterministic, standard library only, no network.
"""
import os

LINE = (
    "Nothing says Friday deploy like toasting your weekend "
    "while production quietly unscrews the chandelier."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        if os.environ.get("MAKEFUN_OUTPUT_DIR"):
            raise
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
