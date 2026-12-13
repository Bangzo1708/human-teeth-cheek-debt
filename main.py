#!/usr/bin/env python3
"""One-line product review of being human.

Three candidate variants, each built on a different everyday angle:

1. Cheek-biting teeth (paired receipts: decades of flawless chewing
   versus one sudden betrayal of the owner's own cheek):
   "Teeth chew flawlessly for decades, then bite my cheek
   like it owed them money: ★★☆☆☆"
   (tightened after drafting: "food" and "own" added no laugh)

2. Blushing face (the face leaks the emotion the mouth is denying):
   "Face turns red announcing embarrassment while mouth is still
   insisting I'm completely fine: ★★☆☆☆"

3. Growling stomach (silent at lunch, loud in the quietest room):
   "Stomach stays silent at lunch, then growls through the quietest
   meeting like a faulty alarm: ★★☆☆☆"

Chosen: variant 1. It is squarely a product review of the human
body, the contrast lands on first read, the cheek-bite is a specific
betrayal almost every reader has personally suffered, and the
two-star verdict follows naturally from equipment that attacks its
owner. Variant 2 is relatable but the blush joke is more familiar;
variant 3 is solid but the faulty-alarm simile is a well-worn frame.
"""

import os
import re
import sys

REVIEW = (
    "Teeth chew flawlessly for decades, then bite my cheek "
    "like it owed them money: ★★☆☆☆"
)

RATING_RE = re.compile(r"[★☆]{5}$")


def validate(text: str) -> None:
    """Fail hard if the review breaks any rule of the brief."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"length {len(text)} outside 1-180 characters")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"{len(words)} words exceeds the 25-word limit")
    if not RATING_RE.search(text):
        raise ValueError("review must close with a five-symbol star rating")
    body = text[: -5].rstrip(" :")
    if body.count(".") or body.count("!") or body.count("?"):
        raise ValueError("review must be a single sentence")
    if text != text.strip() or "\n" in text:
        raise ValueError("review must be one clean line")


def main() -> int:
    validate(REVIEW)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
