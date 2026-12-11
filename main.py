"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow to entry.txt.

Price checked live on CoinGecko, Fri 11 Dec 2026 07:17 AEDT:
BTC/USD $47,473, down 4.49% in 24h. The call below is written from
that actual price and movement: the sell-off is accelerating, so the
call is a continuation lower, not a bounce.
"""

import os

# One sentence, exact close for tomorrow (Fri 12 Dec 2026) + one catalyst.
# Revised: ties the call to the verified 4.5% 24h slide, so the catalyst
# (forced long liquidations through $47,000 support) is grounded in the
# actual move rather than generic sentiment.
ENTRY = (
    "BTC closes tomorrow at $46,200 as forced long liquidations cascade "
    "through the $47,000 support after today's 4.5% slide."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
