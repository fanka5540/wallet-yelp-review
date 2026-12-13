"""Entry for Your Wallet's One-Line Yelp Review of Your Spending
(make.fun).

Rule: entry.txt must be one line of English, 1-199 characters: a
tired wallet's Yelp-style review of its owner's spending, with
star-rating energy and specifics only a wallet knows — the
cash past-him never hid, the receipts, an impulse buy, and a
tired but fond voice.
"""

from pathlib import Path

LINE = (
    "★☆☆☆☆ He opens me hoping past-him hid cash, finds $3 and "
    "14 receipts, then orders $46 of sushi because, quote, "
    "'cooking is expensive.'"
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE, "entry must be one line"
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
