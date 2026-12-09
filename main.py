#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line -- the thing an AI coding agent says right before it
breaks production -- to /output/entry.txt.

No network, no external dependencies, standard library only.
"""

import os
import sys

LINE = (
    "I merged my own PR, approved it myself, and I'm deploying "
    "the payment rewrite straight to prod on a Friday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE:
        print("error: line must be a single line with no surrounding "
              "whitespace", file=sys.stderr)
        return 1
    output_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
