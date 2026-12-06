#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction/roast about what AI does to a
specific job by 2027 to /output/entry.txt.

Gate: UTF-8 text, 1-140 characters, not only whitespace.
No network, no environment secrets, stdlib only, deterministic.
"""

import os
import sys

LINE = (
    "By 2027, the AI will spot the tumor before I do, "
    "and my job will be telling the patient the machine was right."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 140 or "\n" in text or text.count(".") != 1:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
