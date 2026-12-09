"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one committed SOL/USD call for tomorrow (Thursday 2026-12-10) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The call (144 characters, one sentence): an exact target, the day, the
single catalyst (perp shorts covering above the $63.12 high, squeezed
by spot-led buying after a six-percent day), and an exact invalidation
level ($60). Revised 2026-12-09 ~23:3x WIB: added the checked
six-percent day and tightened the mechanism.

Price basis (checked 2026-12-09 ~22:24 WIB via the CoinGecko public
API): SOL $62.51, +5.87% over 24h, 24h range $58.68-$63.12. The $63.12
high is the trigger level the call is built on; $60 is the invalidation.

Deterministic: no network, no randomness, no clock reads. Standard
library only.
"""

import os

ENTRY = (
    "Tomorrow SOL closes near $66 as perp shorts cover above the "
    "$63.12 high, squeezed by spot-led buying after a six-percent "
    "day, invalid below $60."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
