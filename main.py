#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - entry writer.

Writes the one-line pitch to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), creating the directory if needed.
"""
import os

ENTRY = (
    "Upgrade the pebble, sir: our hand-polished, 1-carat proposal ice "
    "melts her heart on the spot \u2014 and if she says no, it melts before "
    "anyone can ask what it was."
)


def main() -> None:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 199 characters, not only whitespace, one line.
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
