#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters — make.fun entry.

Writes one Wi-Fi network name to /output/entry.txt.

The name: "WiFi Went To Get Milk" (20 characters).

The joke: a twist on the classic "dad went out for milk and never came
back" story — here it is the Wi-Fi itself that went to get milk. One
glance implies a whole story: a character (the Wi-Fi, standing in for
dad), a situation (it left the house), and something that happened (it
never came back). Fresh, tight, and readable out loud.
"""

import os

ENTRY = "WiFi Went To Get Milk"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the file must hold exactly the entry, 1-32 chars.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, f"entry mismatch: {written!r} != {ENTRY!r}"
    assert 1 <= len(written) <= 32, f"entry length {len(written)} out of range"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
