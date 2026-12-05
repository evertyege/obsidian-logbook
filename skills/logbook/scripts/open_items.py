#!/usr/bin/env python3
"""Collect unchecked '- [ ]' items from session notes, grouped by note (oldest first).
Use it to build a weekly or per-project rollup. Protected notes are skipped.
Usage: open_items.py VAULT [--folder Sessions] [--since YYYY-MM-DD] [--up "Project"]"""
import argparse, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from _common import notes, frontmatter

def main():
    a = argparse.ArgumentParser()
    a.add_argument("vault"); a.add_argument("--folder", default="Sessions")
    a.add_argument("--since", default=""); a.add_argument("--up", default="")
    a.add_argument("--key", default="protected"); a.add_argument("--skip", nargs="*", default=[])
    a = a.parse_args()
    rows = []
    for rel, text in notes(a.vault, a.folder, a.key, a.skip):
        fm = frontmatter(text)
        d = re.search(r"(?m)^created\s*:\s*(\d{4}-\d{2}-\d{2})", fm)
        date = d.group(1) if d else ""
        if a.since and date < a.since:
            continue
        if a.up and f"[[{a.up}]]" not in fm:
            continue
        items = re.findall(r"(?m)^\s*-\s\[ \]\s+(\S.*)$", text)
        if items:
            rows.append((date, rel, items))
    for date, rel, items in sorted(rows):
        print(f"## [[{os.path.splitext(os.path.basename(rel))[0]}]] ({date})")
        for i in items:
            print(f"- [ ] {i}")

if __name__ == "__main__":
    main()
