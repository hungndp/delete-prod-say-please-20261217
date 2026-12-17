#!/usr/bin/env python3
"""Delete Prod, Say Please — make.fun micro entry.

Writes one polite one-line apology note to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

# Cross-grade r1->r2: address the named victim directly and drop the
# redundant "by hand" so "best penmanship" is the final punchline object,
# with no coda after it. 152 characters, inside the 1-200 gate.
LINE = (
    "Dear Priya, I am so very sorry — I deleted all 1,204,318 "
    "production rows; please let me make amends by retyping your "
    "312 invoices in my best penmanship."
)


def main() -> int:
    # Deterministic, stdlib only, no network or randomness: the same
    # bytes are written on every run. An empty env var falls back too.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)

    # Gate readback: UTF-8 text, 1-200 characters, one line, not blank.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, f"gate: {len(written)} chars"
    assert "\n" not in written and written.strip(), "gate: must be one line"
    return 0


if __name__ == "__main__":
    sys.exit(main())
