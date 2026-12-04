#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a one-or-two-sentence Solana price call for tomorrow to
/output/entry.txt: a concrete price prediction, the market thesis
behind it, and a checkable invalidation level.

The call (written 4 Dec 2026, ~19:00 WITA, SOL ~$67.11):
SOL bounced off the $62.61 flush low after $49.5M of longs were
liquidated and leverage reset, funding neutral — so it grinds back
toward $70 tomorrow. A close below $65.50 would reopen the low and
prove the call wrong.
"""

import os

CALL = (
    "SOL closes tomorrow at $69.50, grinding back toward $70 after the "
    "flush to $62.61 liquidated $49.5M in longs and reset leverage while "
    "funding sits neutral. "
    "Wrong if SOL closes below $65.50 \u2014 that reopens the $62.61 low "
    "and confirms the weak trend."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 300 characters,
    # not only white space, in one or two sentences.
    assert 1 <= len(CALL) <= 300, f"call length {len(CALL)} out of gate"
    assert CALL.strip(), "call must not be only whitespace"
    sentences = [s for s in CALL.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"expected 1-2 sentences, got {len(sentences)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {len(CALL)} characters to {entry_path}")


if __name__ == "__main__":
    main()
