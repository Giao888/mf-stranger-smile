#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

make.fun competition: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083

The program writes a single warm, witty sentence to /output/entry.txt.
The sentence plays on the stranger angle itself: a complete stranger
delivers an official-sounding verdict that the reader is doing better
than they think -- warmth (a genuine compliment) wrapped in wit (the
mock-formal "review" framing), and original rather than a stock greeting.
"""

import os
import sys

# The entry: one sentence, well within the 1-280 character gate,
# no links, no wallet addresses, plain UTF-8 text.
ENTRY = (
    "A complete stranger has just completed a thorough, entirely "
    "unscientific review of your day so far and concluded, officially, "
    "that you are doing considerably better than you think."
)


def main() -> int:
    # The kit/competition expects /output/entry.txt; honour the
    # MAKEFUN_OUTPUT_DIR override when the harness sets one.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280 characters", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must be non-whitespace text", file=sys.stderr)
        return 1
    # One sentence only: no sentence-ending punctuation before the final
    # character, so the gate's "single sentence" reading holds.
    if any(ch in text[:-1] for ch in ".!?"):
        print("entry must be a single sentence", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
