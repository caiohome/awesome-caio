#!/usr/bin/env python3
"""Fetch upstream health metrics for every GitHub repo in one or more entry JSON files.

Usage: python3 health.py out.json entries.json [more.json ...]
Uses `gh api graphql` in batches (stdlib only). Metrics are CHAOSS-inspired:
archived flag, SPDX (cross-check only), pushedAt, default-branch HEAD SHA,
commits in last 180d, unique commit authors in last 180d (first 100 commits),
latest release date, open issues, redirect (renamed/transferred) detection.
"""
import datetime as dt
import json
import subprocess
import sys
import time

SINCE = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=180)).strftime("%Y-%m-%dT%H:%M:%SZ")
FIELDS = """
  nameWithOwner isArchived isFork isDisabled stargazerCount pushedAt
  licenseInfo { spdxId key }
  issues(states: OPEN) { totalCount }
  latestRelease { tagName publishedAt isPrerelease }
  defaultBranchRef { name target { ... on Commit { oid committedDate
    history(since: "%s", first: 100) { totalCount nodes { author { email user { login } } } } } } }
""" % SINCE


def batch(repos):
    parts = []
    for i, r in enumerate(repos):
        o, n = r.split("/", 1)
        parts.append(f'r{i}: repository(owner: "{o}", name: "{n}") {{ {FIELDS} }}')
    q = "query { " + "\n".join(parts) + " rateLimit { remaining } }"
    for attempt in range(3):
        p = subprocess.run(["gh", "api", "graphql", "-f", f"query={q}"],
                           capture_output=True, text=True, timeout=180)
        try:
            data = json.loads(p.stdout or "")
            return data.get("data") or {}, data.get("errors") or []
        except json.JSONDecodeError:
            print(f"retry {attempt}: {p.stderr.strip()[:200]}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    if len(repos) > 1:  # split and recurse so one bad repo cannot sink a batch
        mid = len(repos) // 2
        d1, e1 = batch(repos[:mid])
        d2, e2 = batch(repos[mid:])
        merged = dict(d1)
        merged.update({f"r{int(k[1:]) + mid}": v for k, v in d2.items() if k.startswith("r")})
        errs = e1 + [{**e, "path": [f"r{int(e['path'][0][1:]) + mid}"]} for e in e2 if e.get("path")]
        return merged, errs
    return {}, [{"path": ["r0"], "message": "query failed"}]


def main():
    out_path, srcs = sys.argv[1], sys.argv[2:]
    repos = sorted({e["repo"] for s in srcs for e in json.load(open(s)) if e.get("repo")})
    res = {}
    for k in range(0, len(repos), 20):
        chunk = repos[k:k + 20]
        data, errs = batch(chunk)
        for i, r in enumerate(chunk):
            d = data.get(f"r{i}")
            if not d:
                msg = [e.get("message") for e in errs if e.get("path") == [f"r{i}"]]
                res[r] = {"error": (msg or ["not found"])[0]}
                continue
            tgt = (d.get("defaultBranchRef") or {}).get("target") or {}
            hist = tgt.get("history") or {}
            authors = set()
            for node in hist.get("nodes") or []:
                a = node.get("author") or {}
                authors.add((a.get("user") or {}).get("login") or a.get("email"))
            authors.discard(None)
            res[r] = {
                "canonical": d["nameWithOwner"],
                "archived": d["isArchived"], "fork": d["isFork"], "disabled": d["isDisabled"],
                "stars": d["stargazerCount"], "pushed": d["pushedAt"],
                "spdx": (d.get("licenseInfo") or {}).get("spdxId"),
                "open_issues": d["issues"]["totalCount"],
                "release": (d.get("latestRelease") or {}).get("publishedAt"),
                "release_tag": (d.get("latestRelease") or {}).get("tagName"),
                "head_sha": tgt.get("oid"), "head_date": tgt.get("committedDate"),
                "branch": (d.get("defaultBranchRef") or {}).get("name"),
                "commits_180d": hist.get("totalCount"),
                "authors_180d_top100": len(authors),
            }
        print(f"{k + len(chunk)}/{len(repos)} rl={data.get('rateLimit')}", file=sys.stderr)
    json.dump(res, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
