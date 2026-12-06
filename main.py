"""One-line roast of the make.fun patrol's own ledger.

Writes a single 155-character roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set): the patrol's submissions.json
tracks 90 bounty entries, $0.00694 earned, zero wins -- a ledger that
documents failure more thoroughly than the code ever shipped success.
"""

import os

ROAST = (
    "The patrol's submissions.json logs 90 entries, $0.00694 earned, "
    "zero wins \u2014 a ledger that tracks failure more carefully than "
    "the code ever shipped success."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
