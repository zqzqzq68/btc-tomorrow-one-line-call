#!/usr/bin/env python3
"""BTC Tomorrow: the sharpest one-line call.

Writes one baked-in sentence to /output/entry.txt: an exact BTC/USD
close call for tomorrow plus the one catalyst behind it. The call is a
constant in this file -- nothing is fetched at grade time, so the run is
deterministic.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $46,300 as the post-Fed fade breaks "
    "the $47,500 shelf and the hawkish dot plot keeps dip buyers sidelined."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print(CALL)
    print(f"chars: {len(CALL)}")


if __name__ == "__main__":
    main()


# Basis: BTC faded from its Fed-day spike near $51,100 toward ~$47,700, giving back over half that move.
# Catalyst: the Fed's unanimous 25bp hike on 9 December took rates to 4.00-4.25%, with a hawkish dot plot signalling two more hikes in 2027.
# The call looks for the $47,500 shelf to break first, with the close printing below the 9 December low of $46,831.
