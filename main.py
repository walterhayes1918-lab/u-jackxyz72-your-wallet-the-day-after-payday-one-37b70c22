#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line (146 of at most 200 characters) in the wallet's own
voice the day after payday, naming what emptied it, to entry.txt inside
MAKEFUN_OUTPUT_DIR (or the current directory when unset).
Deterministic: repeated runs produce byte-identical output, so the
submitted line can be verified byte for byte before judging.
"""

import os

LINE = (
    "You didn't spend me, you speedran me: rent at dawn, shoes by lunch, "
    "delivery by nine — I'm not a wallet anymore, "
    "I'm a receipt holder with trauma."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
