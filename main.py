"""Write the SOL lowest-price prediction to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a single fixed line: one exact predicted lowest SOL price in
USD for the next 24 hours plus a short reason, derived from the verified
market data of 8 Dec 2026 (~18:34 UTC):

  * SOL ~$60.79 (Binance), 24h range $58.58-$61.06.
  * 7 Dec: open 61.2, high 62.97, low 58.94, close 59.15.
  * 6 Dec: low 56.49, high 63.00, close 61.2.
  * 5 Dec: low 53.02, close 56.63.

Derivation: the 5-6 Dec leg bounced $53.02 -> $63.00, was rejected at $63,
and faded with a lower high (7 Dec close 59.15 below its open). The 61.8%
retracement of that $53.02-$63.00 swing is 63.00 - 0.618 * 9.98 = $56.83,
which is the predicted lowest price. The call is void if a daily close
returns above $63.00.
"""

import os

ENTRY = (
    "SOL lowest $56.83 in the next 24h: $53.02-$63.00 bounce rejected at "
    "$63, lower high, close $59.15 below open; 61.8% retrace lands $56.83, "
    "void if daily close tops $63.00."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-180 UTF-8 characters.
    if not (1 <= len(ENTRY) <= 180):
        raise ValueError(
            "entry is %d characters, outside the 1-180 gate" % len(ENTRY)
        )
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
