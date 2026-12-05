#!/usr/bin/env python3
"""List tags already used in the vault (most used first) so new session notes reuse them.
Protected notes are never read. Usage: vault_tags.py VAULT [--key protected] [--skip Private/ ...] [--top 40]"""
import argparse, re, collections, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from _common import notes, frontmatter

def tags_of(text):
    fm = frontmatter(text)
    out = []
    m = re.search(r"(?m)^tags\s*:\s*\[(.*?)\]", fm)
    if m:
        out += [t.strip().strip("'\"") for t in m.group(1).split(",")]
    m = re.search(r"(?ms)^tags\s*:\s*\n((?:\s*-\s*.+\n?)+)", fm)
    if m:
        out += [l.strip()[1:].strip().strip("'\"") for l in m.group(1).splitlines() if l.strip().startswith("-")]
    return [t.lstrip("#") for t in out if t]

def main():
    a = argparse.ArgumentParser()
    a.add_argument("vault"); a.add_argument("--key", default="protected")
    a.add_argument("--skip", nargs="*", default=[]); a.add_argument("--top", type=int, default=40)
    a = a.parse_args()
    c = collections.Counter()
    for _, text in notes(a.vault, "", a.key, a.skip):
        c.update(tags_of(text))
    for t, n in c.most_common(a.top):
        print(f"{n}\t{t}")

if __name__ == "__main__":
    main()
