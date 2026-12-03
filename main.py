"""Bitcoin price forecast entry for the make.fun bounty
"Bitcoin Prediction Price Tomorrow".

Writes the forecast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only; no network access, no randomness.
"""

import os
import sys

ENTRY = (
    "Bitcoin closes 6 December at $54,600. After the sharp flush, "
    "buyers stepped in near $53,000 and the bounce stalled under "
    "$56,000 resistance, so the close lands mid-range \u2014 a slow "
    "grind up, not a breakout."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY

    # Gate checks: 1-280 characters, single block of text, no
    # leading/trailing whitespace, not whitespace-only.
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single block of text", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
