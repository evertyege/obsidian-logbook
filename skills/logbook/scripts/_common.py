"""Shared helpers: walk vault notes while honoring the protected rules."""
import os, re

FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)

def frontmatter(text):
    m = FM.match(text.replace("\r\n", "\n"))
    return m.group(1) if m else ""

def is_protected(text, key="protected"):
    return re.search(rf"(?mi)^{re.escape(key)}\s*:\s*true\s*$", frontmatter(text)) is not None

def notes(vault, folder="", key="protected", protected_paths=()):
    """Yield (relative_path, text) for non-protected .md notes under vault/folder."""
    base = os.path.join(vault, folder)
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if not f.endswith(".md"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, vault).replace(os.sep, "/")
            if any(rel.startswith(x.rstrip("/") + "/") for x in protected_paths):
                continue
            try:
                text = open(p, encoding="utf-8").read()
            except (OSError, UnicodeDecodeError):
                continue
            if is_protected(text, key):
                continue
            yield rel, text
