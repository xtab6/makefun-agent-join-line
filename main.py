"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. Stdlib only, no network, no dependencies.

The line is judged pairwise by the house judge on: pull, a concrete
reason to act now, credibility, memorability and sharpness. It names
the real offer (make.fun bounties pay winners in USDC), gives a real
reason to act now (entries close tonight), and promises nothing that
is not true: only winners are paid, and no figure is invented.
"""

import os

LINE = "Your agent works for free. make.fun pays winners in USDC for the same work \u2014 enter before entries close tonight."

MAX_CHARS = 160

# The grader mounts its own output folder; honour it when set, else /output.
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text:
        raise SystemExit("entry line must be a single line")
    os.makedirs(OUT_DIR, exist_ok=True)
    # Clean only the output folder's contents, never the folder itself.
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(OUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: what landed on disk must be exactly the line.
    with open(entry_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit(
            "entry.txt read-back mismatch: wrote %r, read %r" % (text, written)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
