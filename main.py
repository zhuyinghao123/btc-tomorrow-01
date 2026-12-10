"""BTC Tomorrow: The Sharpest One-Line Call.

The program writes one entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os

# The call: BTC reclaims $50,000 as dip-buyers hold the $48,000 level
# after the Fed's 25-basis-point hike. The close sits just above
# the round number, inside the day's $48,900-$51,100 range.
SENTENCE = "BTC closes tomorrow at $50,250, reclaiming $50,000 as dip-buyers defend the $48,000 level after the Fed's 25-basis-point hike."

OUTPUT_NAME = "entry.txt"


def entry_path() -> str:
    """Return the path the harness reads the entry text from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> None:
    path = entry_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
