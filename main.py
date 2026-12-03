#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line of text, the funniest excuse for being late
to work, to ``entry.txt`` inside the output directory.

The output must satisfy the competition gate: UTF-8 text of 1 to
140 characters including the trailing newline, and not only
whitespace. This program validates the line before writing it so a
bad line fails loudly instead of producing an invalid entry.
"""

import os
import sys

# The entry: one line, a setup and a twist, straight-faced enough
# that a boss might actually hear it.
ENTRY_LINE = (
    "Sorry I'm late \u2014 my smart fridge locked the door until "
    "I confessed to eating the good cheese at 2 a.m."
)

MAX_CHARS = 140


def build_entry_text(line: str) -> str:
    """Validate a candidate line and return it with one trailing newline.

    Raises ValueError if the line is blank, spans more than one line,
    cannot be encoded as UTF-8, or would exceed the 140-character
    gate once the trailing newline is added.
    """
    if not line.strip():
        raise ValueError("entry line must not be blank or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    text = line + "\n"
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters including the newline, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    text = build_entry_text(ENTRY_LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read the file back and confirm what landed on disk is exactly
    # the validated text, so a bad write fails loudly instead of
    # silently producing an entry the gate would refuse.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("entry.txt on disk does not match the validated text")
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
