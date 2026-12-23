"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os
import sys

LINE = (
    "I kept your left sock as a security deposit: that's the third "
    "screwdriver you've left in your jeans pocket this month, and I "
    "refuse to work uninsured."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 160


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
