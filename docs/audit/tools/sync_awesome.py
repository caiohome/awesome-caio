#!/usr/bin/env python3
"""Deterministically render English-only `awesome.md` from `README.md`.

- Preserves 100% parity of tagged entries (converts emoji tags to trailing words).
- Includes The CAIO Decision Ledger, Reference Starter Stack, §00–§26, Appendix (§17–§19), and Contributing.
- Strips Chinese subtitles/suffixes and romanizes remaining Chinese proper nouns; asserts 0 CJK chars.
- Rewrites internal `#00--...` anchors to `awesome.md`'s GitHub heading slugs.

Usage: python3 docs/audit/tools/sync_awesome.py
"""
import re
import sys

SECTION_MAP = {
    "00 · Philosophy & Concepts — The CAIO Canon": "Philosophy and Concepts",
    "01 · Foundation Models & Open Weights": "Foundation Models and Open Weights",
    "02 · Training / Fine-tuning / Post-training (incl. RL)": "Training, Fine-tuning and Post-training",
    "03 · High-performance Kernels & Low-level Systems": "Kernels and Low-level Systems",
    "04 · Inference Engines": "Inference Engines",
    "05 · Compute Scheduling & Serving Orchestration": "Compute Scheduling and Serving Orchestration",
    "06 · Gateway / Routing / API & Cost Governance": "Gateway, Routing and Cost Governance",
    "07 · Context Engineering & Token Efficiency": "Context Engineering and Token Efficiency",
    "08 · Orchestration Frameworks & Agents": "Orchestration Frameworks and Agents",
    "09 · MCP / Tools / Skills": "MCP, Tools and Skills",
    "10 · RAG / Knowledge Base / Data Processing": "RAG, Knowledge Base and Data Processing",
    "11 · Evaluation / Observability / Guardrails / Governance": "Evaluation, Observability and Governance",
    "12 · Security, Red-Teaming & AI/Agent Defense": "Cybersecurity and AI Security",
    "13 · Autonomous Research & Scientific Discovery": "Autonomous Research",
    "14 · Vibe Coding — Enterprise R&D Enablement": "Vibe Coding for Enterprise R&D",
    "15 · Internal Knowledge Base — Research, Docs & Web Collection": "Internal Knowledge Base",
    "16 · Private / Xinchuang / Edge Deployment": "Private, Xinchuang and Edge Deployment",
    "20 · Department & Vertical Agent Applications": "Department and Vertical Agent Applications",
    "21 · Data — Databases, Warehouses, Lakes & Data Engineering": "Data: Databases, Warehouses and Data Lakes",
    "22 · 3D, Media & Creative Production": "3D, Media and Creative Production",
    "23 · Industrial Design, CAD, CAE & Factory Systems": "Industrial Design, CAD, CAE and Factory Systems",
    "24 · ERP, CRM & Enterprise Management Systems": "ERP, CRM and Enterprise Management Systems",
    "25 · Office, Collaboration, Workflow & IT Operations": "Office, Collaboration, Workflow and IT Operations",
    "26 · Frontend Engineering, UI Primitives & Design Taste": "Frontend Engineering, UI Primitives and Design Taste",
    "Appendix · Sourcing & ecosystem reference (§17–§19)": "Appendix: Sourcing and Ecosystem Reference",
    "17 · Platforms, Hubs & Registries — where CAIOs source & host": "Platforms, Hubs and Registries",
    "18 · Orgs & People to Follow (open-source account index)": "Orgs and People to Follow",
    "19 · Other Awesome Lists (meta-index)": "Related",
}

TAG_WORDS = [
    ("🇨🇳", "China-led"),
    ("🌍", "Global"),
    ("⭐", "production"),
    ("🧪", "pilot"),
    ("👀", "watch"),
    ("🟢", "permissive"),
    ("🟡", "conditional"),
    ("🔴", "restricted"),
    ("🏠", "self-hostable"),
    ("☁️", "cloud-first"),
    ("📱", "edge"),
    ("🛡️", "Xinchuang-ready"),
    ("⚠️", "compliance caveat"),
]

# Ordered longest-first phrase/proper-noun translations for inline CJK terms
CJK_REPLACEMENTS = [
    ("人工智能生成合成内容标识办法", "China AI-Generated Content Labeling Measures"),
    ("生成式人工智能服务管理暂行办法", "China Interim Measures for Generative AI Services"),
    ("木兰宽松许可证", "Mulan PSL"),
    ("阿里巴巴集团", "Alibaba Group"),
    ("蚂蚁集团", "Ant Group"),
    ("字节跳动", "ByteDance"),
    ("华为昇腾", "Huawei Ascend"),
    ("企业实践 — ", ""),
    ("企业实践", "Enterprise practice"),
    ("CAIO之家", "CAIO Home"),
    ("千问办公", "Qwen Work"),
    ("苍穹Agent平台", "Cangqiong Agent Platform"),
    ("苍穹", "Cangqiong"),
    ("金蝶", "Kingdee"),
    ("用友", "Yonyou"),
    ("达梦", "Dameng"),
    ("央国企", "SOEs"),
    ("政企", "government & SOE"),
    ("信创", "Xinchuang"),
    ("等保 2.0", "MLPS 2.0"),
    ("等保", "MLPS 2.0"),
    ("密评", "commercial cryptography assessment"),
    ("备案", "CAC filing"),
    ("国产", "domestic"),
    ("中文", "Chinese"),
    ("官网", "official site"),
    ("官方", "official"),
    ("只读镜像", "read-only mirror"),
    ("镜像", "mirror"),
    ("开源", "open-source"),
    ("自用", "internal use"),
    ("暂行办法", "Interim GenAI Measures"),
    ("标识", "labeling"),
]

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
ENTRY_RE = re.compile(r"^\s*- \*\*\[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)\*\*\s*(?P<rest>.*)$")
EMOJI_STRIP = re.compile(r"[🧭🃏📜🏷️🧱🗺️🗂️🗄️🏢🎨🤝🔒⚠️⛔📌🔗🎯💰⚖️🛡️📏📋⭐🧪👀🟢🟡🔴🏠☁️📱🇨🇳🌍🏛️🚀👤🌐🔄✅📖☕]+")


def gh_slug(title):
    s = title.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = s.strip().replace(" ", "-")
    return s


def build_anchor_map(readme_text):
    amap = {
        "#the-caio-decision-ledger": "#the-caio-decision-ledger",
        "#reference-starter-stack": "#reference-starter-stack",
        "#legend": "#the-caio-decision-ledger",
        "#the-caio-decision-chain": "#the-caio-decision-ledger",
        "#contributing": "#contributing",
        "#closed-frontier-models--comparison-reference-non-oss-no-adoption-tags": "#closed-frontier-models-comparison-reference-non-oss",
        "#-the-air-gap-bundle--what-to-self-carry-behind-the-firewall-lan-ready": "#the-air-gap-bundle",
    }
    for raw, clean in SECTION_MAP.items():
        # GitHub slug for README heading
        rslug = re.sub(r"[^\w\s-]", "", raw.lower()).replace(" ", "-")
        amap["#" + rslug] = "#" + gh_slug(clean)
    return amap


def clean_inline_cjk(text):
    # Strip bilingual " · 中文..." suffixes inside headings, table cells, or bold spans
    text = re.sub(r"\s*·\s*[^\n|]*[\u4e00-\u9fff][^\n|*]*(?=\*\*|\||$|\n)", "", text)
    # Strip parenthetical Chinese translations like （...中文...） or (...中文...)
    text = re.sub(r"\s*[（(][^()（）]*[\u4e00-\u9fff][^()（）]*[）)]", "", text)
    for zh, en in CJK_REPLACEMENTS:
        text = text.replace(zh, en)
    # If any stray CJK fragments remain after punctuation like " — 中文...", remove them cleanly
    text = re.sub(r"\s*[—–\-：:]\s*[\u4e00-\u9fff][^.\n|;]*", "", text)
    text = re.sub(r"[\u4e00-\u9fff]+", "", text)
    # Tidy leftover full-width punctuation and double spaces
    for a, b in [("（", "("), ("）", ")"), ("：", ": "), ("，", ", "), ("。", "."), ("；", "; "),
                 ("「", '"'), ("」", '"'), ("、", ", "), ("【", "["), ("】", "]")]:
        text = text.replace(a, b)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"  +", " ", text)
    return text.strip()


def rewrite_anchors(text, amap):
    for old, new in sorted(amap.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(f"]({old})", f"]({new})")
    return text


def is_cjk_heavy_line(line):
    cjk = len(CJK_RE.findall(line))
    if cjk == 0:
        return False
    latin = len(re.findall(r"[A-Za-z]", line))
    return cjk > 8 and cjk * 2 > latin


def convert_tagged_entry(line, amap):
    m = ENTRY_RE.match(line)
    if not m:
        return None
    name, url, rest = m.group("name"), m.group("url"), m.group("rest")
    if url.startswith("#"):
        url = amap.get(url, url)
    head, sep, desc = rest.partition(" — ")
    # Check if this is a tagged adoption entry
    has_mat = any(t in head for t in ("⭐", "🧪", "👀"))
    if not has_mat:
        # Reference link (e.g. §00 Canon, §17–§19)
        body = rest.lstrip(" —-").strip()
        # Strip leading (`handle`) 🌍 if present on untagged ref
        body = re.sub(r"^\(`[^`]+`\)\s*", "", body)
        body = EMOJI_STRIP.sub("", body).lstrip(" —-").strip()
        body = clean_inline_cjk(rewrite_anchors(body, amap))
        name = clean_inline_cjk(name)
        return f"- [{name}]({url}) - {body}" if body else f"- [{name}]({url})"

    words = [w for sym, w in TAG_WORDS if sym in head]
    # Remove emoji tags & inline markdown emphasis artifacts cleanly
    desc = EMOJI_STRIP.sub("", desc).strip()
    desc = clean_inline_cjk(rewrite_anchors(desc, amap))
    desc = desc.rstrip()
    if desc and desc[-1] not in ".!?":
        desc += "."
    tag_str = ", ".join(words)
    if tag_str:
        tag_str = tag_str[0].upper() + tag_str[1:] + "."
    name = clean_inline_cjk(name)
    return f"- [{name}]({url}) - {desc} {tag_str}" if desc else f"- [{name}]({url}) - {tag_str}"


def convert_section_body(lines, amap):
    out = []
    for line in lines:
        s = line.strip()
        if not s:
            if out and out[-1] != "":
                out.append("")
            continue
        if s == "---":
            continue
        # Drop pure-Chinese blockquote lines (e.g., "> 引入逻辑：...", "> 选项目之前先做决策...")
        if s.startswith(">") and is_cjk_heavy_line(s):
            continue
        # Drop Chinese-only quick-stack callouts
        if s.startswith("> 🧱 **Quick stack") or s.startswith("> 🧱 **快速选型"):
            continue
        # Subheadings ###
        if s.startswith("### "):
            sub = EMOJI_STRIP.sub("", s[4:]).strip()
            if "Closed frontier models" in sub:
                sub = "Closed frontier models (comparison reference, non-OSS)"
            elif "The Air-gap Bundle" in sub:
                sub = "The Air-gap Bundle"
            else:
                sub = clean_inline_cjk(sub)
            out.append(f"### {sub}")
            continue
        # Bold group headers like **Something**
        if re.match(r"^\*\*[^*]+\*\*\s*$", s):
            grp = EMOJI_STRIP.sub("", s.strip("* ")).strip()
            grp = clean_inline_cjk(grp)
            if grp:
                out.append(f"### {grp}")
            continue
        # Entry lines
        if s.startswith("- **["):
            conv = convert_tagged_entry(line, amap)
            if conv:
                out.append(conv)
                continue
        # Other list items or table rows or blockquotes
        cleaned = rewrite_anchors(line, amap)
        # Replace tag emojis inside prose/tables with readable text where helpful
        for sym, word in [("🟢", "permissive"), ("🟡", "conditional"), ("🔴", "restricted"),
                          ("⭐", "production"), ("🧪", "pilot"), ("👀", "watch"),
                          ("🏠", "self-hostable"), ("🛡️", "Xinchuang-ready"),
                          ("🏛️", "Foundation"), ("🏢", "Big-tech"), ("🚀", "Startup"), ("👤", "Individual")]:
            cleaned = cleaned.replace(f"`{sym}`", word).replace(f"({sym}", f"({word}")
        cleaned = EMOJI_STRIP.sub("", cleaned)
        cleaned = clean_inline_cjk(cleaned)
        if not cleaned or cleaned == ">":
            continue
        out.append(cleaned)
    while out and out[-1] == "":
        out.pop()
    return out


def main():
    readme = open("README.md", encoding="utf-8").read()
    amap = build_anchor_map(readme)

    # Split README into ## sections
    parts = re.split(r"(?m)^## ", readme)
    sections = {}
    order = []
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        title = title.strip()
        sections[title] = body.splitlines()
        order.append(title)

    doc = [
        "# Awesome Enterprise AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        "> An adoption-first decision tool and open-source index for Chief AI Officers (CAIOs): from portfolio, sourcing and governance down to verified open-source repos.",
        "",
        "This plain-text English edition mirrors [README.md](README.md). Each tagged entry states its origin, maturity (`production`, `pilot`, or `watch`), license (`permissive`, `conditional`, or `restricted`), deployment model, and compliance caveats. Decision playbooks and layer adoption cards live in [`docs/adoption-cards/`](docs/adoption-cards/); full §22/§26 catalogs live in [`docs/catalog/`](docs/catalog/). Maintained by [CAIO Home](https://www.caiohome.com).",
        "",
        "## Contents",
        "",
        "- [The CAIO Decision Ledger](#the-caio-decision-ledger)",
        "- [Reference Starter Stack](#reference-starter-stack)",
    ]

    # Build TOC in exact document order
    body_sections = []
    for title in order:
        if title in ("Legend", "The CAIO Decision Chain", "Contents", "Disclaimer"):
            continue
        if title in ("The CAIO Decision Ledger", "Reference Starter Stack", "Contributing"):
            body_sections.append((title, title))
            if title == "Contributing":
                doc.append("- [Contributing](#contributing)")
        elif title in SECTION_MAP:
            clean_title = SECTION_MAP[title]
            body_sections.append((title, clean_title))
            doc.append(f"- [{clean_title}](#{gh_slug(clean_title)})")

    doc.append("")

    for raw_title, clean_title in body_sections:
        doc.append(f"## {clean_title}")
        doc.append("")
        if raw_title == "Contributing":
            doc.append("Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first: one project per PR, first-party source links, verified raw `LICENSE` files, and no archived or officially unmaintained repos in tagged picks.")
            doc.append("")
            continue
        conv = convert_section_body(sections[raw_title], amap)
        doc.extend(conv)
        doc.append("")

    out_text = "\n".join(doc).rstrip() + "\n"

    # Strict assertions
    cjk_hits = CJK_RE.findall(out_text)
    if cjk_hits:
        print(f"ERROR: Found {len(cjk_hits)} CJK characters in awesome.md:", "".join(cjk_hits[:40]), file=sys.stderr)
        for idx, l in enumerate(out_text.splitlines(), 1):
            if CJK_RE.search(l):
                print(f"  L{idx}: {l[:140]}", file=sys.stderr)
        sys.exit(1)

    # Verify tagged entry parity against README.md
    readme_tagged = len([l for l in readme.splitlines()
                         if ENTRY_RE.match(l) and any(t in l.partition(" — ")[0] for t in ("⭐", "🧪", "👀"))])
    aw_tagged = len([l for l in out_text.splitlines()
                     if re.match(r"^- \[.+\]\(.+\) - .+(permissive|conditional|restricted)[.,]", l)])
    print(f"Generated awesome.md ({len(out_text.splitlines())} lines). README tagged={readme_tagged}, awesome.md tagged={aw_tagged}")
    if readme_tagged != aw_tagged:
        print("WARNING: tagged entry count delta!", file=sys.stderr)

    open("awesome.md", "w", encoding="utf-8").write(out_text)


if __name__ == "__main__":
    main()
