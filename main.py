"""The Dog Had Questions — Santa's late-delivery excuse.

Writes a single line of excuse text to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to the current directory).
"""

import os

EXCUSE = (
    "Sorry I'm late — your chimney was the only one on the street "
    "with a 'beware of dog' sign, and the dog had questions."
)


def main() -> None:
    # The grader reads entry.txt from $MAKEFUN_OUTPUT_DIR; write the
    # excuse there and nowhere else, as exactly one line of text.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
