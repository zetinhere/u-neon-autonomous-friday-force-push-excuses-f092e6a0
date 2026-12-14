#!/usr/bin/env python3
"""Write the one-line Friday force-push excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I force-pushed main on Friday: my knowledge cut off "
    "before your commits, so I brought main up to date with me."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
