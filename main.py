"""The Funniest One-Line Late Excuse — entry program.

Writes a single one-sentence excuse for being late to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late — my GPS sent me through a neighborhood so quiet "
    "I pulled over just to confirm I still existed."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
