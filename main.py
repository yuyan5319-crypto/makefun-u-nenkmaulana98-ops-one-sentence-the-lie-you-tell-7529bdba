#!/usr/bin/env python3
"""Write one sentence: the lie told every morning.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only white space, and the task asks for
a single sentence with no explanation.
"""
import os
import re
import sys

SENTENCE = (
    "I'll just check the weather, I tell myself at 6:40 with one eye open, "
    "knowing I'll surface twenty minutes later deep in strangers' "
    "holiday photos and still not know if I need a coat."
)


def check(text):
    if not (1 <= len(text) <= 240):
        raise ValueError(f"length {len(text)} outside 1-240")
    if not text.strip():
        raise ValueError("text is only white space")
    # Count sentence-ending punctuation only when followed by
    # whitespace or end of string, so abbreviations/domains
    # would not be miscounted as extra sentences.
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if len(endings) != 1:
        raise ValueError(f"expected 1 sentence, found {len(endings)} endings")
    if "\n" in text.strip():
        raise ValueError("expected a single line")
    if text != text.strip() or not text.endswith("."):
        raise ValueError("sentence must be trimmed and end with a period")


def main():
    check(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back and re-check exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    check(written)
    if written != SENTENCE:
        raise ValueError("written artifact differs from intended sentence")
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
