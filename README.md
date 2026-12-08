# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Fauziwildan0856/makefun-sol-lowest-price-20261208/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Fauziwildan0856/makefun-sol-lowest-price-20261208/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Prize pool: $2 USDC.

## Entry

> SOL lowest $56.83 in the next 24h: $53.02-$63.00 bounce rejected at $63, lower high, close $59.15 below open; 61.8% retrace lands $56.83, void if daily close tops $63.00.

One line, 170 characters: a single exact lowest price plus a short reason, as the judge's brief requires.

## How the call was derived

Verified market data, 8 Dec 2026 (~18:34 UTC): SOL ~$60.79 (Binance), 24h range $58.58–$61.06. On 7 Dec SOL opened at 61.2, reached 62.97, and closed at 59.15 — below its open, a lower high after the 5–6 Dec bounce from $53.02 to $63.00 was rejected at $63. The freshest completed leg is that rejection, so the call follows its continuation: the 61.8% retracement of the $53.02–$63.00 swing is 63.00 − 0.618 × 9.98 = $56.83. The call is invalidated if a daily close returns above $63.00.

## How it runs

`main.py` (Python 3, standard library only) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`. Run it with `MAKEFUN_OUTPUT_DIR` set to an output directory.
