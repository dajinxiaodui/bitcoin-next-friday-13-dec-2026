#!/usr/bin/env python3
"""One number, one reason: a Bitcoin call for Friday, December 18, 2026.

Reasoning, in my own words:
Spot traded around $47.6k-$48.0k on Dec 13 after a sharp Dec 10 washout
(from about $50.4k to $46.9k) and a roughly 10% weekly rebound -- a bounce
nobody positioned for. Two facts make the path asymmetric into Friday:
spot-ETF flows just flipped positive after a six-week outflow streak, so
the marginal buyer is back, while futures positioning stayed net short.
December 18 is a major options-expiry Friday; dealers hedging into expiry
against crowded shorts is exactly the setup where covering, not conviction,
sets the close. I price that squeeze modestly -- about 7% above spot,
through the psychological level the Dec 10 selloff lost, but well short of
December's earlier highs -- landing on $51,240 rather than a round number
because a squeeze close rarely pins exactly on the strike everyone watches.
"""
import os

ENTRY = (
    "BTC $51,240 Friday Dec 18: spot ETFs ended a six-week outflow streak "
    "into crowded net-short futures, so expiry hedging forces shorts to "
    "cover into the close."
)


def main() -> None:
    # Gate: 1-160 UTF-8 chars, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    assert ENTRY.count("$") == 1  # exactly one price number, per the brief
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
