#!/usr/bin/env python3
"""Stratified random sample of tagged entries (proportional by section, min 1, fixed seed).

Usage: python3 sample.py entries.json N SEED > sample.json
"""
import json
import random
import sys
from collections import defaultdict

entries = json.load(open(sys.argv[1]))
n, seed = int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
by = defaultdict(list)
for e in entries:
    by[e["sec_no"]].append(e)
total = len(entries)
quota = {s: max(1, round(n * len(v) / total)) for s, v in by.items()}
picked = []
for s in sorted(by):
    picked += rng.sample(by[s], min(quota[s], len(by[s])))
json.dump(sorted(picked, key=lambda e: e["line"]), sys.stdout, ensure_ascii=False, indent=1)
