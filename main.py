#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one original one-line joke about Wi-Fi passwords to
/output/entry.txt. Fully deterministic: no randomness, no clock, no
network, no model call.
"""

import os
import sys

JOKE = "I mistyped the Wi-Fi password once. The router now treats me as a guest in my own home."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = JOKE.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry length {len(text)} out of range 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars (1 line) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
