#!/usr/bin/env python3
"""Compare the numbers in each rewritten section with the submitted version.

Usage: python -I paper/tools_check_numbers.py [section ...]
For every section file it lists numbers that appear in the old text but not the new one
(LOST) and numbers that are new (ADDED), ignoring \\cite, \\ref and \\label arguments.
A rewrite of the language should show no LOST and no ADDED numbers, apart from
intentional changes that are listed in REWRITE_COSE_LOG.md.
"""
import re
import sys
from collections import Counter
from pathlib import Path

PAPER = Path(__file__).resolve().parent
OLD = PAPER / "backup_r23_before_language_rewrite" / "sections"
NEW = PAPER / "sections"
SKIP = re.compile(r"\\setlength\{\\tabcolsep\}\{[0-9.]+pt\}|\\(?:cite|ref|label|eqref|includegraphics|addlinespace|cmidrule)(?:\[[^\]]*\])?(?:\([^)]*\))?\{[^}]*\}|\[[0-9.]+pt\]|p\{[0-9.]+cm\}")
NUM = re.compile(r"\d+(?:[.,]\d+)*")


def numbers(text):
    text = re.sub(r"(?m)(?<!\\)%.*$", "", text)   # comments only, not \%
    text = SKIP.sub(" ", text)
    return Counter(NUM.findall(text))


def main():
    names = sys.argv[1:] or sorted(p.stem for p in OLD.glob("*.tex"))
    total = 0
    for name in names:
        old = numbers((OLD / f"{name}.tex").read_text(encoding="utf-8"))
        new = numbers((NEW / f"{name}.tex").read_text(encoding="utf-8"))
        lost, added = old - new, new - old
        total += sum(lost.values()) + sum(added.values())
        print(f"{name}: LOST {dict(lost) or '-'} | ADDED {dict(added) or '-'}")
    print("differences:", total)


if __name__ == "__main__":
    main()
