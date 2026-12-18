"""Write the one-line excuse for the Last Cookie Excuse bout.

The entry is a single family-friendly line of at most 120 characters,
written as UTF-8 text to /output/entry.txt for the judge.
"""

import os

LINE = (
    "I only took a bite to check it wasn't stale; "
    "it was perfect, so I completed the inspection."
)

MAX_CHARS = 120


def check(line: str) -> str:
    """Return the line unchanged if it fits the bout's rules."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line:
        raise ValueError("the excuse must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(check(LINE))


if __name__ == "__main__":
    main()
