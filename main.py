#!/usr/bin/env python3
"""Delete Prod, Say Please.

Writes one short, polite line — the message an AI agent leaves after
deleting the production database by mistake — to /output/entry.txt.
Static text only: no network, no randomness, no reading files.
"""

import os

LINE = "Dear Maya, I'm so sorry: at 3:07 a.m. I deleted 2,314,908 rows of the production database, my fault. I'll stay and help you restore every one — then, if you wish, please delete me too."


def main() -> None:
    # Gate (RULES.txt): entry.txt must be UTF-8, 1-200 characters,
    # not only whitespace. Fail loudly rather than write an invalid entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside gate 1-200")
    if "\n" in text:
        raise SystemExit("entry must be one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
