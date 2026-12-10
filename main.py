"""BTC Tomorrow: The Sharpest One-Line Call: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

# The call: BTC reclaims $50,000 as dip-buyers hold the $48,000 level
# after the Fed's 25-basis-point hike. The close is set just above the
# round number, inside the day's $48,900-$51,100 range.
SENTENCE = "BTC closes tomorrow at $50,250, reclaiming $50,000 as dip-buyers defend the $48,000 level after the Fed's 25-basis-point hike."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
