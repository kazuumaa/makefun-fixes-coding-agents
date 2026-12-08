#!/usr/bin/env python3
"""Write one system-prompt line that fixes a real coding-agent failure mode.

The failure mode: a coding agent invents an API call that does not exist,
then builds on it. The fix closes the loop by making the agent open the
installed library and quote the exact signature before claiming the
function exists, so the claim is checkable instead of taken on trust.
"""

import os
import sys

# One concrete detail (quote the exact signature) + one twist (open the
# installed library first, instead of trusting memory). Short enough to
# paste into a system prompt or CLAUDE.md unchanged.
SENTENCE = (
    "Before you claim a function exists, open the installed library "
    "and quote the exact signature you found there."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    # The sentence must be a single line, within the gate, and nothing
    # but the sentence: no trailing newline, no extra whitespace.
    text = SENTENCE.strip()
    if "\n" in text or "\r" in text:
        print("error: sentence must be a single line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "error: sentence is %d characters, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: sentence must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the file on disk must be exactly the sentence we
    # validated, byte for byte, or the entry is not what we think it is.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("error: wrote %r, read back %r" % (text, written), file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
