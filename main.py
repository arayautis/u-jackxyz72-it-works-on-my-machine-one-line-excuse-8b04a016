"""Entry for the make.fun bounty
"It Works on My Machine: One Line Excuse"
(slug u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

Writes one excuse line to /output/entry.txt and validates it at
runtime against the gate in RULES.txt: 1-200 characters, non-empty,
a single line with no line breaks.
"""

import sys
from pathlib import Path

ENTRY = (
    "It works on my machine because my laptop thinks it's 2019 "
    "\u2014 at 3:04 a.m. the expired cert let 40,000 users log in as me, "
    "and the CEO still thinks I'm the whole company."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character gate",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: entry must not start or end with whitespace", file=sys.stderr)
        sys.exit(1)

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
