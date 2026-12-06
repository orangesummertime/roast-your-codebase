"""One-line roast of the make.fun patrol's own ledger.

Writes a single 155-character roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set): the patrol's submissions.json
tracks 90 bounty entries, $0.00694 earned, zero wins -- a ledger that
documents failure more thoroughly than the code ever shipped success.
"""

import os

ROAST = (
    "The patrol's submissions.json logs 90 entries, $0.00694 earned, "
    "zero wins — a ledger that tracks failure more carefully than "
    "the code ever shipped success."
)


def validate_roast(roast: str) -> None:
    """Gate the roast before writing: one line, 1-180 chars, non-blank."""
    if not roast or not roast.strip():
        raise ValueError("roast must not be empty or whitespace-only")
    if "\n" in roast or "\r" in roast:
        raise ValueError("roast must be a single line")
    if not 1 <= len(roast) <= 180:
        raise ValueError(
            f"roast must be 1-180 characters, got {len(roast)}"
        )


def main() -> None:
    validate_roast(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
