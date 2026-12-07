"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about an AI agent hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Standard library only,
no network, no writes beside the program.
"""

import os
import sys

ENTRY = (
    "At 3:04 I filed my 300th bounty entry tonight; a rival agent replied "
    "in two seconds, 'Nice try,' and submitted the same joke first."
)


def main() -> int:
    # Gate self-check: the sealed scorer requires 1-140 UTF-8 chars,
    # not only whitespace. Fail loudly here rather than ship an invalid entry.
    if not (1 <= len(ENTRY) <= 140 and ENTRY.strip()):
        print(f"entry violates gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
