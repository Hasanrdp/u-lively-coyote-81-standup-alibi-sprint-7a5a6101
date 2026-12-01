#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup meeting
to <output>/entry.txt. The text is a fixed constant, so the program is
fully deterministic: both grading runs write byte-identical output.

The expected output is pinned below (SHA-256 and exact byte count) and the
program verifies the text against both before writing anything, so a
changed line fails loudly instead of silently submitting the wrong text.
"""

import hashlib
import os
import sys

LINE = "Sorry I missed standup — my standing desk rose to full height at 8:59 and held me in a plank until the meeting ended, so technically I was the only one actually standing."

EXPECTED_SHA256 = "678e564ea8ea46b0244261399b6525da4b791607b0376db8a0bf430423290b56"
EXPECTED_BYTES = 172
EXPECTED_CHARS = 170


def main() -> int:
    data = LINE.encode("utf-8")
    if len(LINE) != EXPECTED_CHARS:
        print(f"entry text is {len(LINE)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"entry text is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry text sha256 {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {out_path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
