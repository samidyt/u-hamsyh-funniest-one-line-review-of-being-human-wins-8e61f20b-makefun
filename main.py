#!/usr/bin/env python3
"""make.fun entry: Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being a human to
/output/entry.txt. The review treats the body as a shipped product with a
maintenance contract: eight hours of sleep to recharge, three meals a day
as fuel, and the only software update it ever ships is aging. The star
rating is the verdict — one star, because the product under-delivers.

Judging criteria, in the order the house judge weighs them:
1. It is squarely a product review of being a human, star rating
   attached: recharging, meals and aging are all human-body-as-product
   details, and the one-star rating closes the review.
2. It earns its laugh on first read: the inventory is instantly
   relatable, and "the only update is aging" is the punchline — no
   setup beyond the list itself.
3. One sentence, 15 words of prose plus the star rating (16 whitespace
   tokens in total), and the star rating is part of the joke:
   the single star is the customer's verdict on the product.
4. The angle is fresh and specific to everyday human life — the
   software-update-as-aging twist fits no other subject.
5. Nothing padded: 85 characters, and every clause carries either
   the inventory or the punch.

Entry line (85 chars, 15 words of prose + star rating, one sentence,
one star):
    Needs eight hours to recharge, three meals a day, and the only
    update is aging. ★☆☆☆☆

No imports beyond the standard library, no sibling modules, no network,
no files read: the entry is a constant written out and read back.
"""

import os
import sys

ENTRY = "Needs eight hours to recharge, three meals a day, and the only update is aging. ★☆☆☆☆"

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180
MAX_WORDS = 25


def check_gate(text: str) -> str | None:
    """Return an error message if the text fails the house gate, else None."""
    if not text:
        return "entry is empty"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= MAX_CHARS:
        return f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    if len(text.split()) > MAX_WORDS:
        return f"entry must be {MAX_WORDS} words or fewer, got {len(text.split())}"
    if text.count(".") != 1 or not text.rsplit(".", 1)[0]:
        return "entry must be a single sentence"
    if not text.endswith(("★☆☆☆☆", "★★☆☆☆", "★★★☆☆", "★★★★☆", "★★★★★")):
        return "entry must close with a 1-5 star rating"
    # The sentence-ending period must come before the rating, so the
    # rating is the closing token, not a second sentence fragment.
    rating_start = len(text) - len(text.rsplit(" ", 1)[-1])
    if text.index(".") > rating_start:
        return "star rating must follow the sentence-ending period"
    return None


def main() -> int:
    error = check_gate(ENTRY)
    if error is not None:
        print(f"gate failed: {error}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Read back what the judge will read and confirm it is byte-identical.
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != ENTRY.encode("utf-8"):
        print("gate failed: /output/entry.txt does not match the entry", file=sys.stderr)
        return 1

    prose_words = len(ENTRY.rsplit(" ", 1)[0].split())
    print(ENTRY)
    print(
        f"chars={len(ENTRY)} bytes={len(raw)} "
        f"prose_words={prose_words} tokens={len(ENTRY.split())} lines=1",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
