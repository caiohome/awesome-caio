#!/usr/bin/env python3
"""Population check for the recurring license-error class: nested LICENSE files.

For every tagged 🟢 GitHub entry, list non-root LICENSE/COPYING/EULA files outside
vendored/third-party/test paths, and flag those whose first lines do not look like a
standard permissive license. Usage: python3 nested_license.py entries.json health.json out.json
"""
import base64
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SKIP = re.compile(r"(^|/)(vendor|third[_-]?party|3rdparty|node_modules|external|deps|test|tests|"
                  r"testdata|fixtures|examples?|licenses?/|\.github)(/|$)", re.I)
NAME = re.compile(r"(^|/)(LICEN[CS]E|COPYING|EULA)([._-][^/]*)?$", re.I)
PERMISSIVE = re.compile(r"MIT License|Apache License|BSD|Permission is hereby granted|ISC License|"
                        r"Zero-Clause|Unlicense|CC0|Mozilla Public|zlib", re.I)


def gh(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=90)
    return json.loads(p.stdout) if p.returncode == 0 and p.stdout else None


def check(item):
    repo, sha = item
    tree = gh(f"repos/{repo}/git/trees/{sha}?recursive=1")
    if not tree:
        return repo, {"error": "tree fetch failed"}
    hits = [t["path"] for t in tree.get("tree", [])
            if t["type"] == "blob" and "/" in t["path"] and NAME.search(t["path"]) and not SKIP.search(t["path"])]
    flagged = []
    for path in hits[:15]:
        blob = gh(f"repos/{repo}/contents/{path}?ref={sha}")
        head = base64.b64decode(blob["content"]).decode("utf-8", "replace")[:1500] if blob and blob.get("content") else ""
        if not PERMISSIVE.search(head):
            flagged.append({"path": path, "head": " ".join(head.split())[:160]})
    return repo, {"truncated": tree.get("truncated", False), "nested": hits, "non_permissive": flagged}


def main():
    entries, health = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    items = sorted({(health[e["repo"]]["canonical"], health[e["repo"]]["head_sha"])
                    for e in entries if e["repo"] and e["license"] == "🟢" and health.get(e["repo"], {}).get("head_sha")})
    with ThreadPoolExecutor(6) as ex:
        res = dict(ex.map(check, items))
    json.dump(res, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
    flagged = {r: v for r, v in res.items() if v.get("non_permissive")}
    print(f"checked={len(res)} truncated={sum(v.get('truncated', False) for v in res.values())} "
          f"errors={sum('error' in v for v in res.values())} flagged={len(flagged)}")
    for r, v in flagged.items():
        for f in v["non_permissive"]:
            print(f"{r}\t{f['path']}\t{f['head']}")


if __name__ == "__main__":
    main()
