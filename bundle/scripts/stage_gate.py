#!/usr/bin/env python3
"""Offline staging gate for the air-gap bundle (Python stdlib only).

Usage:
    python3 bundle/scripts/stage_gate.py                    # pre-staging skeleton checks
    python3 bundle/scripts/stage_gate.py --mode production --artifacts /staging/bundle-artifacts

Modes:
  skeleton   — verifies internal network/telemetry/placeholder-secret doctrine, warns on unpinned tags
  production — additionally requires every image pinned @sha256:<64 hex>, internal registry hosts,
               non-external MCP endpoints (or --allowed-hosts), and clean scope/secret hygiene
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA256_PIN = re.compile(r"@sha256:[0-9a-fA-F]{64}$")
SHA256_LINE = re.compile(r"^([0-9a-fA-F]{64})\s+\*?(.+?)\s*$")
SECRET_PATTERN = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16})")
PLACEHOLDER_ENV = re.compile(r"^\$\{[A-Z][A-Z0-9_]*\}$")


class Report:
    def __init__(self):
        self.fails = []
        self.warns = []
        self.oks = []

    def ok(self, msg):
        self.oks.append(msg)
        print(f"[OK]   {msg}")

    def warn(self, msg):
        self.warns.append(msg)
        print(f"[WARN] {msg}")

    def fail(self, msg):
        self.fails.append(msg)
        print(f"[FAIL] {msg}")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def image_refs(compose_text):
    refs = []
    for line in compose_text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            continue
        m = re.match(r"^image:\s*['\"]?([^\s'\"#]+)", s)
        if m:
            refs.append(m.group(1))
    return refs


def check_compose(path, mode, allow_external_registry, cosign=False, cosign_key=None):
    rep = Report()
    if not path.is_file():
        rep.fail(f"compose file missing: {path}")
        return rep, []
    text = path.read_text(encoding="utf-8")

    if re.search(r"^\s*internal:\s*true\s*(?:#.*)?$", text, re.M):
        rep.ok("compose network has internal: true (zero runtime egress backstop)")
    else:
        rep.fail("compose network is missing 'internal: true'")

    if re.search(r"ANONYMIZED_TELEMETRY:\s*['\"]?false", text, re.I) and re.search(r"DO_NOT_TRACK:\s*['\"]?1", text):
        rep.ok("telemetry-off variables present")
    else:
        rep.fail("telemetry-off variables missing (ANONYMIZED_TELEMETRY=false / DO_NOT_TRACK=1)")

    refs = image_refs(text)
    if not refs:
        rep.fail("no image references found in compose file")
    for img in refs:
        is_internal = img.startswith("registry.internal/") or allow_external_registry
        if is_internal:
            rep.ok(f"registry namespace allowed: {img}")
        elif mode == "production":
            rep.fail(f"image not mirrored to internal registry: {img}")
        else:
            rep.warn(f"image not under registry.internal/ (use --allow-external-registry to allow): {img}")

        if SHA256_PIN.search(img):
            rep.ok(f"immutable @sha256 pin present: {img}")
        elif mode == "production":
            rep.fail(f"image not pinned by @sha256 digest: {img}")
        else:
            rep.warn(f"unpinned image placeholder (pin before production): {img}")

    for line in text.splitlines():
        m = re.match(r"^\s*([A-Z0-9_]*(PASSWORD|TOKEN|SECRET|API_KEY)[A-Z0-9_]*):\s*(.+?)\s*$", line)
        if m and not m.group(1).startswith("ANONYMIZED"):
            val = m.group(3).split(" #", 1)[0].strip().strip("'\"")
            if PLACEHOLDER_ENV.match(val):
                rep.ok(f"secret reference uses env placeholder: {m.group(1)}")
            else:
                rep.fail(f"non-placeholder literal secret value for {m.group(1)} (use ${{VAR}})")

    if SECRET_PATTERN.search(text):
        rep.fail("compose file matches hardcoded credential pattern")

    if cosign:
        cosign_bin = shutil.which("cosign")
        if not cosign_bin:
            rep.fail("--cosign requested but cosign binary is not on PATH")
        else:
            for img in refs:
                if not SHA256_PIN.search(img):
                    rep.fail(f"cannot cosign-verify unpinned image: {img}")
                    continue
                cmd = [cosign_bin, "verify"] + (["--key", cosign_key] if cosign_key else []) + [img]
                try:
                    p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                    if p.returncode == 0:
                        rep.ok(f"cosign signature verified: {img}")
                    else:
                        rep.fail(f"cosign verification failed for {img}: {p.stderr.strip()[:160]}")
                except Exception as e:  # noqa: BLE001
                    rep.fail(f"cosign error for {img}: {e}")

    return rep, refs


def check_mcp(path, mode, allowed_hosts):
    rep = Report()
    if not path.is_file():
        rep.fail(f"MCP manifest missing: {path}")
        return rep
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        rep.fail(f"MCP manifest invalid JSON: {e}")
        return rep

    servers = data.get("mcpServers", {})
    if not isinstance(servers, dict) or not servers:
        rep.fail("MCP manifest has empty/missing mcpServers")
        return rep

    for name, cfg in servers.items():
        scopes = cfg.get("scopes")
        if isinstance(scopes, list) and scopes:
            rep.ok(f"{name}: least-privilege scopes declared ({', '.join(scopes)})")
        else:
            msg = f"{name}: missing non-empty scopes list"
            rep.fail(msg) if mode == "production" else rep.warn(msg)

        headers = cfg.get("headers", {}) or {}
        for hk, hv in headers.items():
            sv = str(hv)
            if SECRET_PATTERN.search(sv):
                rep.fail(f"{name}.{hk}: hardcoded token pattern")
            if "authorization" in hk.lower() and "${" not in sv:
                rep.fail(f"{name}.{hk}: Authorization header must use ${{VAR}} secret placeholder")

        url = cfg.get("url")
        if url:
            host = urllib.parse.urlparse(url).hostname or ""
            if host.endswith(".internal") or host in allowed_hosts:
                rep.ok(f"{name}: gateway endpoint host is internal ({host})")
            else:
                msg = f"{name}: endpoint host '{host}' is not .internal / in --allowed-hosts (must route through internal gateway)"
                rep.fail(msg) if mode == "production" else rep.warn(msg)

        cmd = cfg.get("command", "")
        args = [str(a) for a in cfg.get("args", [])]
        if "filesystem" in name.lower() or "filesystem" in str(cmd).lower():
            if "--read-only" in args:
                rep.ok(f"{name}: filesystem MCP enforces --read-only")
            else:
                rep.fail(f"{name}: filesystem MCP missing --read-only")

    return rep


def check_artifacts(directory, allow_pickle, allow_missing_license):
    rep = Report()
    root = directory.resolve()
    if not root.is_dir():
        rep.fail(f"artifacts directory missing: {root}")
        return rep

    manifest = next((root / n for n in ("SHA256SUMS", "SHA256SUMS.txt") if (root / n).is_file()), None)
    listed = set()
    if manifest is None:
        rep.fail("missing SHA256SUMS manifest in staged artifacts directory")
    else:
        for line in manifest.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            m = SHA256_LINE.match(line)
            if not m:
                rep.fail(f"malformed SHA256SUMS line: {line[:60]}")
                continue
            expected, rel = m.group(1).lower(), m.group(2)
            target = (root / rel).resolve()
            try:
                target.relative_to(root)
            except ValueError:
                rep.fail(f"SHA256SUMS path escapes root: {rel}")
                continue
            listed.add(rel)
            if not target.is_file():
                rep.fail(f"manifest file missing: {rel}")
            elif sha256_file(target) == expected:
                rep.ok(f"SHA-256 verified: {rel}")
            else:
                rep.fail(f"SHA-256 mismatch: {rel}")

    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = str(p.relative_to(root))
        if p.suffix.lower() in (".pkl", ".pickle"):
            if allow_pickle:
                rep.warn(f"pickle serialization present (allowed by flag — scan with ModelScan before use): {rel}")
            else:
                rep.fail(f"unsafe pickle checkpoint blocked (prefer safetensors): {rel}")
        if rel not in listed and p.name not in ("SHA256SUMS", "SHA256SUMS.txt") and not p.name.startswith("LICENSE"):
            rep.warn(f"unlisted file in artifacts directory (add to SHA256SUMS): {rel}")

    has_license = any(
        p.is_file() and p.name.startswith("LICENSE")
        for p in root.rglob("*")
    ) or (root / "LICENSES").is_dir()
    if has_license:
        rep.ok("LICENSE file(s) staged alongside artifacts")
    elif allow_missing_license:
        rep.warn("LICENSE files missing but allowed by --allow-missing-license")
    else:
        rep.fail("no LICENSE file staged — record each model/dataset's weight license before LAN transfer")

    return rep


def main():
    ap = argparse.ArgumentParser(description="Air-gap bundle offline staging gate")
    ap.add_argument("--mode", choices=("skeleton", "production"), default="skeleton")
    ap.add_argument("--compose", type=Path, default=ROOT / "stack" / "docker-compose.air-gap.yml")
    ap.add_argument("--mcp", type=Path, default=ROOT / "mcp" / "servers.json")
    ap.add_argument("--artifacts", type=Path, default=None, help="staged model/skill files with SHA256SUMS and LICENSE")
    ap.add_argument("--allow-external-registry", action="store_true")
    ap.add_argument("--allowed-hosts", default="", help="comma-separated additional allowed MCP endpoint hostnames")
    ap.add_argument("--allow-pickle", action="store_true")
    ap.add_argument("--allow-missing-license", action="store_true")
    ap.add_argument("--cosign", action="store_true", help="verify cosign signatures on pinned image digests")
    ap.add_argument("--cosign-key", default=None)
    args = ap.parse_args()

    allowed_hosts = {h.strip() for h in args.allowed_hosts.split(",") if h.strip()}
    print(f"=== Air-gap stage gate ({args.mode}) ===")
    reports = [
        check_compose(args.compose, args.mode, args.allow_external_registry, args.cosign, args.cosign_key)[0],
        check_mcp(args.mcp, args.mode, allowed_hosts),
    ]
    if args.artifacts is not None:
        reports.append(check_artifacts(args.artifacts, args.allow_pickle, args.allow_missing_license))

    all_rep = Report()
    for rep in reports:
        all_rep.fails.extend(rep.fails)
        all_rep.warns.extend(rep.warns)
        all_rep.oks.extend(rep.oks)
    print(f"\nSummary: {len(all_rep.oks)} OK, {len(all_rep.warns)} warnings, {len(all_rep.fails)} failures")
    if all_rep.fails:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
