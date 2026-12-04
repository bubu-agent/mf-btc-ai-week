#!/usr/bin/env python3
"""MakeFun entry: One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents will do
in the week ahead to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate: UTF-8 text, 1-280 characters, not only whitespace, exactly one
sentence.
"""

import os
import sys

LINE = (
    "Next week Bitcoin hits $58k because AI agents, having read every "
    "post-quantum warning ever written, decide the safest place for money "
    "is the asset the warnings were supposed to kill."
)


def main() -> int:
    text = LINE.strip()

    # Gate validation: single sentence, 1-280 characters, non-whitespace.
    if not text or text.isspace():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 280):
        print(f"error: entry is {len(text)} characters (must be 1-280)",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence ending with '.'",
              file=sys.stderr)
        return 1
    if any(c in text for c in "!?"):
        print("error: entry must not contain '!' or '?' terminators",
              file=sys.stderr)
        return 1
    # On-subject guard (judge criterion 1): the sentence must name both
    # Bitcoin and AI agents explicitly.
    for keyword in ("Bitcoin", "AI agents"):
        if keyword not in text:
            print(f"error: entry must mention '{keyword}'", file=sys.stderr)
            return 1
    # Gate is on characters, but the file must also be valid UTF-8 bytes.
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify byte-identical content.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written entry does not match intended text",
              file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
