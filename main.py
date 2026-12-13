#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt.

The joke needs exactly one line of output, so this program keeps the
entry text in a single constant and writes it, plus a trailing newline,
as UTF-8. The output directory is created if it does not exist yet,
which keeps the program safe to run in a fresh container.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Hello World deserved enterprise support, so my 400-line config file "
    "gives it environments, secrets rotation, and a rollback plan for the "
    "exclamation mark."
)


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
