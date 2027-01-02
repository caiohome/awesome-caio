#!/usr/bin/env python3
"""Audit every link in README.md.

- GitHub org/repo links  -> verified via `gh api` (prints ⭐ stars + SPDX license)
- Tagged adoption lines  -> fail if the linked repo is archived or known-unmaintained
- Everything else        -> HTTP status via curl (same bot-block policy as lychee.toml)

Usage:
    python3 scripts/audit.py            # audit README.md
    python3 scripts/audit.py PATH.md

Exit code is non-zero if any link is broken or a tagged adoption line links to an
archived/discontinued repository. Untagged Sunset / migration-only notes may still
link archived repos on purpose. The stars/license columns let a maintainer cross-check
the 🟢/🟡/🔴 tag — always read the full LICENSE file for open-core or custom weights.
"""
import datetime as dt
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

README = sys.argv[1] if len(sys.argv) > 1 else "README.md"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
MATURITY_TAGS = ("⭐", "🧪", "👀")
# Repos whose upstream declares EOL/read-only in the README without GitHub's archived flag.
KNOWN_UNMAINTAINED = {
    "continuedev/continue": "upstream README declares repo unmaintained/read-only (Cursor acquisition)",
}
# Same self-repo star-history exception as lychee.toml (404 while star count is 0).
SKIP_URLS = {"https://github.com/caiohome/awesome-caio/stargazers"}
SOFT_HOSTS = (
    "aliyun.com", "volcengine.com", "baidu.com", "tencent.com", "huaweicloud.com",
    "hiascend.com", "mindspore.cn", "cambricon.com", "mthreads.com", "hygon.cn",
    "birentech.com", "modelscope.cn", "gitee.com", "atomgit.com", "kaggle.com",
    "siliconflow.cn", "ai.gitcode.com", "groq.com", "openai.com", "bcg.com",
)
# Mirrors lychee.toml: bot-blocking / rate-limit codes are treated as alive.
OK_CODES = {200, 201, 202, 203, 204, 206, 301, 302, 307, 308, 403, 429, 503}


def links(text):
    seen, out = set(), []
    for url in re.findall(r"\]\((https?://[^)\s]+)\)", text):
        url = url.rstrip("/")
        if url in SKIP_URLS or url in seen:
            continue
        seen.add(url)
        out.append(url)
    return out


def tagged_urls(text):
    out = set()
    for line in text.splitlines():
        if any(tag in line for tag in MATURITY_TAGS):
            for url in re.findall(r"\]\((https?://[^)\s]+)\)", line):
                out.add(url.rstrip("/"))
    return out


def star_urls(text):
    out = set()
    for line in text.splitlines():
        if "⭐" in line and any(tag in line for tag in ("🟢", "🟡", "🔴")):
            for url in re.findall(r"\]\((https?://[^)\s]+)\)", line):
                out.add(url.rstrip("/"))
    return out


def gh_match(url):
    m = re.match(r"https?://github\.com/([^/]+)(?:/([^/#?]+))?$", url)
    if not m:
        return None
    return m.group(1), m.group(2)


def check_repo(owner, repo, tagged=False, starred=False):
    try:
        p = subprocess.run(
            ["gh", "api", f"repos/{owner}/{repo}"],
            capture_output=True, text=True, timeout=30)
        if p.returncode != 0:
            err = (p.stderr or p.stdout or "gh api failed").strip().splitlines()
            return False, (err[-1] if err else "gh api failed")[:120]
        data = json.loads(p.stdout or "{}")
        if "full_name" in data:
            lic = (data.get("license") or {}).get("spdx_id") or "NONE"
            archived = bool(data.get("archived"))
            full = data["full_name"].lower()
            requested = f"{owner}/{repo}".lower()
            info = f"⭐{data.get('stargazers_count', 0):>6}  {lic}"
            if full != requested:
                info += f"  RENAMED->{data['full_name']}"
            if archived:
                info += "  ARCHIVED"
            if tagged and archived:
                return False, info + " on tagged line"
            if tagged and full in KNOWN_UNMAINTAINED:
                return False, info + f" ({KNOWN_UNMAINTAINED[full]})"
            pushed = data.get("pushed_at")
            if starred and pushed:
                pushed_dt = dt.datetime.fromisoformat(pushed.replace("Z", "+00:00"))
                age_days = (dt.datetime.now(dt.timezone.utc) - pushed_dt).days
                if age_days > 180:
                    return False, info + f"  STALE-{age_days}d on ⭐ line"
            return True, info
        return False, data.get("message", "not found")
    except Exception as e:  # noqa: BLE001
        return False, f"error: {e}"


def check_user(owner):
    try:
        out = subprocess.run(["gh", "api", f"users/{owner}"],
                             capture_output=True, text=True, timeout=30).stdout
        data = json.loads(out)
        return ("login" in data), data.get("type", data.get("message", "?"))
    except Exception as e:  # noqa: BLE001
        return False, f"error: {e}"


def check_http(url):
    try:
        code = subprocess.run(
            ["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}",
             "-A", UA, "--max-time", "25", url],
            capture_output=True, text=True, timeout=30).stdout.strip()
        code = int(code or 0)
    except Exception:  # noqa: BLE001
        code = 0
    soft = any(h in url for h in SOFT_HOSTS) and code in (0, 403, 418, 429, 503)
    ok = code in OK_CODES or soft
    return ok, f"HTTP {code}" + (" (SOFT_HOSTS soft-pass)" if soft else "")


def audit(url, tagged=False, starred=False):
    gh = gh_match(url)
    if gh:
        owner, repo = gh
        ok, info = check_repo(owner, repo, tagged, starred) if repo else check_user(owner)
        if not ok:
            low = info.lower()
            if any(k in low for k in ("ip allow list", "saml", "permission", "rate limit", "timeout", "timed out")):
                h_ok, h_info = check_http(url)
                if h_ok:
                    return url, True, f"{h_info} (API restricted/timeout -> HTTP fallback OK)"
    else:
        ok, info = check_http(url)
    return url, ok, info


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    urls = links(text)
    tagged = tagged_urls(text)
    starred = star_urls(text)
    print(f"Auditing {len(urls)} unique links in {README}\n")
    with ThreadPoolExecutor(max_workers=12) as ex:
        results = list(ex.map(lambda u: audit(u, u in tagged, u in starred), urls))
    # Sequential retry: parallel curl under load produces transient timeouts
    # that a lone re-check resolves — only report links that fail twice.
    retried = {url: audit(url, url in tagged, url in starred) for url, ok, _ in results if not ok}
    results = [retried.get(url, (url, ok, info)) for url, ok, info in results]
    bad = []
    for url, ok, info in sorted(results, key=lambda r: r[0]):
        mark = "OK  " if ok else "FAIL"
        if not ok:
            bad.append(url)
        print(f"{mark}  {info:<22}  {url}")
    print(f"\n{len(results) - len(bad)}/{len(results)} OK")
    if bad:
        print("\nBROKEN:")
        for u in bad:
            print("  " + u)
        sys.exit(1)
    print("All links resolve. 🎉")


if __name__ == "__main__":
    main()
