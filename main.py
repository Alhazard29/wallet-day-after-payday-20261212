"""Write the wallet's one honest line for the day after payday."""

import os
from pathlib import Path

ENTRY_LINE = (
    "Payday was yesterday. At 8:03 a.m. your mum posted 'roof leaking' "
    "in the family chat; by 8:11 I'd paid the roofer a $450 deposit, "
    "I hold $9, and your three siblings contributed three heart emojis."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(path=DEFAULT_OUTPUT):
    """Write the entry line, plus a trailing newline, to ``path``."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
