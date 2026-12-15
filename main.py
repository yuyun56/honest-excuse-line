#!/usr/bin/env python3
"""The Honest Excuse — make.fun entry.

Writes one single line (at most 280 characters) to /output/entry.txt:
the excuse for a missed deadline that is slightly too honest to be
safe — the estimate, the renaming, the meetings about the deadline,
and the avoided last 20 percent.
"""

import os

ENTRY = (
    "Honestly? I estimated two days, spent day one renaming the file "
    "'final_v2', day two in meetings about the deadline, and only "
    "opened the actual work this morning. It's 80% done — the last "
    "20% is the part I was avoiding."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-280 chars, exactly one line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
