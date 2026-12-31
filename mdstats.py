#!/usr/bin/env python3
"""Print word, line and heading counts for a Markdown file."""
import re
import sys


def stats(text):
    headings = re.findall(r"^#{1,6} ", text, flags=re.MULTILINE)
    return {
        "lines": text.count("\n") + (0 if text.endswith("\n") or not text else 1),
        "words": len(re.findall(r"\S+", text)),
        "headings": len(headings),
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: mdstats.py FILE.md")
    with open(sys.argv[1], encoding="utf-8") as f:
        for key, value in stats(f.read()).items():
            print(f"{key}: {value}")
