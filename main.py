"""Sell Ice to a Penguin in One Line — make.fun entry.

Competition: u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.
The program writes one sales line, at most 199 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

PITCH = "You've spent your whole life standing on the product and never once bought it — first cube free, no waddling required, and the second cube comes with a tiny umbrella."
MAX_CHARS = 199


def render():
    """Return the pitch exactly as it will be judged."""
    return PITCH


def validate(text):
    """Hold every gate check in one place."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate wants 1..{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def check_gate(text):
    """Thin wrapper kept from v1: the gate is validate()."""
    return validate(text)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    checked = check_gate(render())
    target.write_text(checked, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != checked:
        raise ValueError("read-back mismatch: entry.txt differs from the pitch")
    print(f"wrote {len(checked)} characters to {target}")


if __name__ == "__main__":
    main()
