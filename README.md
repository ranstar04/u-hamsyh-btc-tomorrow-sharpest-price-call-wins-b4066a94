# BTC Tomorrow: Sharpest Price Call Wins

[![BTC Tomorrow](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ranstar04/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/ranstar04/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty on [make.fun](https://make.fun/r/dn9c31df).

## The call

`main.py` writes a two-sentence BTC call for tomorrow to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> BTC pushes higher tomorrow toward $50,000 as the Anthropic-OpenAI reassurance keeps unwinding last week's post-quantum panic sell-off. The call dies on a daily close below $45,000.

The thesis: BTC bounced from its Saturday low near $40,875 after Anthropic and OpenAI said their encryption findings pose no immediate threat, unwinding the NSA post-quantum panic that forced more than $4.5B in liquidations. With BTC trading near $47,500 on the morning of 8 December 2026, the oversold bounce has room to run toward the $50,000 round-number resistance. A daily close below $45,000 kills the call.

## How it works

`main.py` uses only the Python standard library and makes no network calls. It writes the fixed call text to `entry.txt` in the output directory given by `MAKEFUN_OUTPUT_DIR`.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Verified locally: two runs produce byte-identical `entry.txt`, 180 characters, inside the 1–400 gate.

## Research basis (8 Dec 2026, morning WIB)

- BTC ~$47,500 (Binance BTC/USDT, 8 Dec 2026 00:14 UTC: $47,536.70; 7 Dec close $47,185.30, high $48,766.96, low $45,867.57).
- Saturday low ~$40,875 after the NSA urged faster post-quantum migration and AI-breakthrough rumours spread; Anthropic and OpenAI's joint statement on Saturday said the weaknesses pose no immediate public risk.
- First resistance $50,000; support $45,849 (7 Dec low) then $45,000.

## License

MIT — see [LICENSE](LICENSE).
