#!/usr/bin/env python3
"""Backtest: did the earliest snapshot's maturity/license calls hold up?

Usage: python3 backtest.py old.json current.json health.json > backtest.json
Adverse events measured now (check date) for every entry tagged in the old snapshot:
  archived   - upstream archived (GitHub flag)
  stale90    - no default-branch commit in the last 90 days
  removed    - no longer a tagged entry in current README (dropped or moved to untagged sunset note)
  downgraded - maturity now lower than then (⭐>🧪>👀)
  relicensed - license tag changed between snapshots
"""
import datetime as dt
import json
import sys
from collections import Counter, defaultdict

RANK = {"⭐": 3, "🧪": 2, "👀": 1}
old, cur, health = (json.load(open(p)) for p in sys.argv[1:4])
now = dt.datetime.now(dt.timezone.utc)
cur_by_key = {}
for e in cur:
    cur_by_key[e["repo"] or e["url"]] = e
    cur_by_key.setdefault(e["name"].lower(), e)

rows, agg = [], defaultdict(Counter)
for e in old:
    key = e["repo"] or e["url"]
    c = cur_by_key.get(key) or cur_by_key.get(e["name"].lower())
    h = health.get(e["repo"] or "", {})
    if h.get("canonical") and not c:
        c = next((x for x in cur if x["repo"] and x["repo"].lower() == h["canonical"].lower()), None)
    ev = {}
    ev["archived"] = bool(h.get("archived"))
    hd = h.get("head_date")
    ev["stale90"] = bool(hd) and (now - dt.datetime.fromisoformat(hd.replace("Z", "+00:00"))).days > 90
    ev["removed"] = c is None
    ev["downgraded"] = bool(c) and RANK[c["maturity"]] < RANK[e["maturity"]]
    ev["upgraded"] = bool(c) and RANK[c["maturity"]] > RANK[e["maturity"]]
    ev["relicensed"] = bool(c) and c["license"] != e["license"]
    ev["adverse"] = ev["archived"] or ev["stale90"] or ev["removed"] or ev["downgraded"]
    rows.append({"name": e["name"], "repo": e["repo"], "then_maturity": e["maturity"],
                 "then_license": e["license"], "then_comply": e["comply"],
                 "now_maturity": c["maturity"] if c else None,
                 "now_license": c["license"] if c else None, **ev,
                 "head_date": hd, "gh_error": h.get("error")})
    for k, v in ev.items():
        agg[e["maturity"]][k] += int(v)
    agg[e["maturity"]]["n"] += 1

summary = {m: dict(agg[m]) for m in ("⭐", "🧪", "👀")}
json.dump({"summary": summary, "rows": rows}, sys.stdout, ensure_ascii=False, indent=1)
