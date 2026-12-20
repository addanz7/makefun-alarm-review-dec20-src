"""Funniest One-Line Alarm Clock Review — make.fun entry."""

import os

ENTRY = "The snooze button is so satisfying I've hit it nine times and now legally live in another timezone."


def check_entry(text):
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) <= 140, f"entry is {len(text)} chars, over the 140 cap"
    assert text.strip() == text and text, "entry must be non-empty, unpadded"
    assert "snooze" in text.lower(), "review should name the snooze button"


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
