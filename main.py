#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

Pure stdlib, deterministic: the same rule is written on every run.
"""

import os

RULE = (
    "When a bug won't reproduce, freeze one variable at a time "
    "\u2014 same seed, clock, and input \u2014 and rerun until it fails "
    "the same way twice, then fix the first difference you find."
)


def main() -> None:
    # The gate requires 1-200 characters; fail loudly instead of
    # writing an entry that could never be judged.
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
