#!/usr/bin/env python3
"""Flag likely secrets in a draft note before it is written to the vault.
Usage: scan_secrets.py FILE   (exit 1 if anything is flagged). Stdlib only."""
import re, sys

PATTERNS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "AWS access key": r"\bAKIA[0-9A-Z]{16}\b",
    "GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{30,}\b",
    "Anthropic/OpenAI-style key": r"\bsk-[A-Za-z0-9_\-]{20,}\b",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b",
    "JWT": r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b",
    "credential assignment": r"(?i)\b(password|passwd|secret|api[_-]?key|token|wifi|wi-fi)\b\s*[:=]\s*\S{6,}",
    "card number": r"\b(?:\d[ -]?){13,16}\b",
    "IBAN": r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}\b",
}

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: scan_secrets.py FILE")
    text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for name, pat in PATTERNS.items():
            if re.search(pat, line):
                hits.append(f"line {i}: possible {name}")
    print("\n".join(hits) if hits else "clean")
    sys.exit(1 if hits else 0)

if __name__ == "__main__":
    main()
