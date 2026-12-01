#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes a single sharp roast of technology/AI to entry.txt.

Deterministic, standard library only, no network access, no input read.
The output directory comes from MAKEFUN_OUTPUT_DIR, falling back to
/output when the variable is not set.
"""

import os

ROAST = (
    "My chatbot apologised for its wrong answer, then confidently "
    "invented a brand-new wrong answer to apologise for."
)


def main():
    text = ROAST.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("roast must be 1 to 160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and a newline would be part of the entry, not the joke.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
