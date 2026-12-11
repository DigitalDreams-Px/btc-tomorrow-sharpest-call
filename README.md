# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/DigitalDreams-Px/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/DigitalDreams-Px/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for tomorrow and the catalyst behind it.

`main.py` (Python stdlib only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`).

## The call

> BTC closes tomorrow at $46,200 as forced long liquidations cascade through the $47,000 support after today's 4.5% slide.

Written from the live price checked on Fri 11 Dec 2026 07:17 AEDT (CoinGecko):
BTC/USD $47,473, down 4.49% in 24h. The sell-off is accelerating, so the call
is a continuation lower through the $47,000 support level, driven by forced
long liquidations — not a bounce.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
