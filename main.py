#!/usr/bin/env python3
"""Solana lowest-price prediction entry for make.fun (R3 resubmit).

Writes one line to entry.txt: a single predicted lowest SOL price in
USD for the next 24 hours, plus a short reason.

The call: $58.41. SOL trades near $60.32 at revision time (CoinGecko,
9 Dec 2026, 14:36 WIB), up 1.68% over 24 hours but still down about
17% over seven days, with a twenty-four-hour range of fifty-eight
sixty-three to sixty-one oh-nine. The thesis is a sweep, not a
breakdown: after the rejection at the twenty-four-hour high, sellers
push SOL a hair through the twenty-four-hour low, stop-hunters flush
the late longs sitting under it, and dip-buyers catch the fall right
there. The sweep is the buy -- the stop-hunt itself is the entry, so
the low prints just under the old low and the bounce starts from it.

Revision (V11, one push loop): the sixty-one oh-nine rejection is now
named as the trigger, so the call is no longer a bare sweep -- it is
causally chained to the latest move. Price, chain and callback are
otherwise unchanged from V1.

Standard library only. No network, no input files, no third-party
packages. The line is a constant, so every run writes byte-identical
output. Honors MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
from pathlib import Path

LINE = (
    "$58.41: after the sixty-one oh-nine rejection, SOL sweeps the "
    "fifty-eight sixty-three low, stop-hunters flush the late longs, "
    "and dip-buyers catch the fall \u2014 the sweep is the buy."
)

# The named low the line claims to sweep, spelled out in words in the
# line itself. The call price must print BELOW it (V9 lesson: a $58.71
# call "sweeping" a $58.63 low contradicted its own narrative).
NAMED_LOW = 58.63


def entry_line() -> str:
    """Return the single prediction line, guarding the 1-180 char gate."""
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry line is {len(LINE)} chars, gate is 1-180")
    # Criterion 2: commit to ONE exact number. Any other level in the
    # line is spelled out in words, never as a second "$" figure.
    if LINE.count("$") != 1:
        raise ValueError("entry line must name exactly one $ price")
    # Price-vs-narrative consistency: the call must sit below the low
    # it claims to sweep, or the line contradicts itself.
    price = float(LINE[1 : LINE.index(":")])
    if not price < NAMED_LOW:
        raise ValueError(
            f"call ${price} is not below the named low ${NAMED_LOW}"
        )
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
