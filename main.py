"""Your Pillow Texts You at Midnight -- a make.fun bounty entry.

Writes one single line to entry.txt in the output directory
(1-140 characters, the bounty gate). Identical bytes are written
on every run.

The pillow texts like only a pillow could: it has absorbed the
drool, heard the dream, and knows the midnight exam panic is
years out of date. One specific complaint, one clean last beat,
and the closing period snaps the punchline shut like a text sent.
"""

import os

TEXT = (
    "Please stop drooling apologies into me; I heard the dream, "
    "I know about the exam, and you graduated years ago."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
