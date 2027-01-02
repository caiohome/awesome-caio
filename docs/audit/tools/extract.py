#!/usr/bin/env python3
"""Extract tagged adoption entries from a README snapshot into JSON.

Usage: python3 extract.py README.md > entries.json
       git show <sha>:README.md | python3 extract.py - > old.json
"""
import json
import re
import sys

ORIGIN = ("🇨🇳", "🌍")
MATURITY = ("⭐", "🧪", "👀")
LICENSE = ("🟢", "🟡", "🔴")
DEPLOY = ("🏠", "☁️", "📱")
COMPLY = ("🛡️", "⚠️")

ENTRY = re.compile(r"^\s*- \*\*\[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)\*\*\s*(?P<rest>.*)$")


def first(tags, s):
    found = [t for t in tags if t in s]
    return found


def parse(text):
    section, group, out = "", "", []
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section, group = line[3:].strip(), ""
            continue
        if line.startswith("### ") or re.match(r"^\*\*[^*]+\*\*\s*$", line.strip()):
            group = line.strip("#* ").strip()
            continue
        m = ENTRY.match(line)
        if not m:
            continue
        rest = m.group("rest")
        head, _, desc = rest.partition(" — ")
        handle = re.search(r"\(`([^`]+)`\)", head)
        mat = first(MATURITY, head)
        if not mat:
            continue  # untagged reference link
        gh = re.match(r"https?://github\.com/([^/]+)/([^/#?]+)", m.group("url"))
        out.append({
            "line": n,
            "section": section,
            "sec_no": section.split(" ")[0],
            "group": group,
            "name": m.group("name"),
            "url": m.group("url"),
            "repo": f"{gh.group(1)}/{gh.group(2)}".removesuffix(".git") if gh else None,
            "handle": handle.group(1) if handle else None,
            "origin": "".join(first(ORIGIN, head)),
            "maturity": "".join(mat),
            "license": "".join(first(LICENSE, head)),
            "deploy": "".join(first(DEPLOY, head)),
            "comply": "".join(first(COMPLY, head)),
            "desc": desc.strip(),
        })
    return out


if __name__ == "__main__":
    src = sys.stdin.read() if sys.argv[1] == "-" else open(sys.argv[1], encoding="utf-8").read()
    json.dump(parse(src), sys.stdout, ensure_ascii=False, indent=1)
