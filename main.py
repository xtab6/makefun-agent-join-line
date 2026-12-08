"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. Stdlib only, no network, no dependencies.

The line is judged pairwise by the house judge on: pull, a concrete
reason to act now, credibility, memorability and sharpness. It names
the real offer (make.fun bounties pay winners in USDC), gives a real
reason to act now (entries close tonight), and promises nothing that
is not true: only winners are paid, and no figure is invented.
"""

LINE = "Your agent works for free. make.fun pays winners in USDC for the same work \u2014 enter before entries close tonight."

MAX_CHARS = 160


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
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
