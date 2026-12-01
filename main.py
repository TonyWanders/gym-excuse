"""The Funniest Gym Excuse entry for make.fun.

Writes one funny line, the funniest excuse for skipping the gym
today, to the output target.
Deterministic: the same fixed text on every run. Writes only to the
output target, never into the repository directory. No network,
no clock, no randomness.
"""

import os
import sys

ENTRY = "I skipped the gym today because my alarm, my knees and my fridge held a meeting at 6am and voted 3-0 that today is a rest day."

DEFAULT_OUTPUT = "/output/entry.txt"

USAGE = "usage: main.py [OUTPUT_PATH]\nWrites the entry line to OUTPUT_PATH,\nor to $OUTPUT_PATH, or to /output/entry.txt by default.\n"


def write_entry(output_path: str) -> None:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def resolve_output_path(args) -> str:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if args:
        return args[0]
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def main(argv=None) -> None:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("-h", "--help"):
        sys.stdout.write(USAGE)
        return
    output_path = resolve_output_path(args)
    write_entry(output_path)


if __name__ == "__main__":
    main()
