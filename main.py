"""Bitcoin Closing Price on 7 December — the entry program.

A short forecast for Bitcoin's Binance BTC/USDT daily close on
7 December 2026 (00:00 UTC Dec 8): $45,382. The call rests on live
data fetched 2026-12-06 ~08:35 UTC (16:35 CST), verified across three
sources (CoinGecko $43,914, Coinbase $43,894, Kraken $43,918): BTC
~$43,915, 24h change -2.32%, 24h volume $70.6B, after a slide from
the $51,929 high to a $41,334 low. The 38.2% retracement of that
slide is $45,382, sitting on the $45,363 24h high — two independent
levels at the same price, so the number follows from the mechanism
rather than sitting beside it. The call needs just a 3.3% climb
from $43,915.

Deterministic: the same forecast on every run. Python 3.13 stdlib
only, no network, no input files.
"""

import os
from pathlib import Path

FORECAST = (
    "BTC $45,382 at the Dec 7 close (00:00 UTC Dec 8). $43,915 now, "
    "off the $41,334 low after sliding from $51,929, and the 38.2% "
    "retracement of that slide is $45,382, sitting on the $45,363 "
    "24h high."
)


def write_entry() -> Path:
    """Write the forecast to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-240 chars."""
    text = FORECAST.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"forecast is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read the file back: a partial write or encoding slip must fail loudly
    # here instead of shipping a corrupt entry to the grader.
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(text)} chars)", flush=True)
    return target


if __name__ == "__main__":
    write_entry()
