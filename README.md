<div align="center">

<a href="https://www.caiohome.com"><img src="assets/banner.svg" alt="Awesome Enterprise AI — the CAIO List" width="100%"></a>

# 🧭 Awesome Enterprise AI — the CAIO List

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-0aa8d2.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Link check](https://img.shields.io/github/actions/workflow/status/caiohome/awesome-caio/links.yml?label=links&logo=github)](https://github.com/caiohome/awesome-caio/actions/workflows/links.yml)
[![Website](https://img.shields.io/badge/🌐%20home-caiohome.com-6f42c1.svg)](https://www.caiohome.com)
[![Stars](https://img.shields.io/github/stars/caiohome/awesome-caio?style=flat&color=f5c518)](https://github.com/caiohome/awesome-caio/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/caiohome/awesome-caio?color=blue)](https://github.com/caiohome/awesome-caio/commits/main)

**An adoption-first index of open-source AI for the enterprise — curated through the eyes of a CAIO.**

*面向 CAIO（首席 AI 官 / AI 负责人）的「可引入性」开源索引。*
*Not the coolest projects — the ones you can actually bring into a company.*

[🌐 caiohome.com](https://www.caiohome.com) · [📜 Canon](#00--philosophy--concepts--the-caio-canon) · [🏷️ Legend](#legend) · [🧱 Starter Stack](#reference-starter-stack) · [🗺️ Decision Chain](#the-caio-decision-chain) · [🗂️ Contents](#contents) · [🗄️ Data](#21--data--databases-warehouses-lakes--data-engineering) · [🏢 Business Apps](#22--3d-media--creative-production) · [🎨 Frontend](#26--frontend-engineering-ui-primitives--design-taste) · [🤝 Contribute](CONTRIBUTING.md)

</div>

---

> **The one question this list answers:**
> *"Can this open-source project be brought into my company — to which layer, used by whom, under what license, and at how much compliance risk?"*
>
> 本清单只回答一件事：**「这个开源项目能不能引入公司、引入到哪一层、谁来用、什么许可证、合规风险多大」**。
> Maintained by **CAIO之家 · [caiohome.com](https://www.caiohome.com)** — the home for Chief AI Officers.

Every other `awesome` list organizes by *technical category* or *research topic*, serving engineers and researchers. This one flips the axis: it is organized by the **CAIO adoption decision chain**, and every entry carries a set of **enterprise metadata tags** and a **direct link to its source**. Anyone can copy the entries — nobody can copy the *judgment*. That judgment is the only reason this list exists.

> **Last full audit · 最近全量核验：2027-01-01** — checked every GitHub repo link (275 repos at audit start: stars, SPDX + raw LICENSE files, `archived`, latest release, default-branch last commit), Hugging Face model cards & LICENSE files, and first-party pricing/model docs. Archived or officially discontinued projects were removed from tagged adoption picks into untagged *Sunset / migration-only* notes.

<details>
<summary><b>🔄 2027-01 refresh & judgment delta · 2027-01 刷新与判断变化</b></summary>

<br>

**Model lines moved hard in Q4 2026 — re-check the checkpoint license, not last quarter's brand:**
- **China open weights:** DeepSeek-V4.1-Flash-1214 (MIT, 1M context, native multimodal) and Qwen4-35B-A3B (Apache-2.0, 1M context, multimodal) are the new clean-license defaults. GLM-5.4, Kimi K3/K3.1-Pro and Mistral 5 Flash/Nano all use **custom weight licenses** (see §01 for the exact revenue, internal-use and MaaS triggers — Mistral 5's exemption covers only *temporary* evaluation). MiniMax **M4 is still API-only** (weights ETA Jan 4, 2027, license unannounced); MiniMax M3/M3.1-Flash carry custom community terms. Kimi **K2 API** was scheduled to retire at end-Dec 2026 — migrate off it.
- **Western open weights:** Meta's new open-weight momentum is **Muse**, not Llama — **Muse Glimmer 1.5-30B** is Apache-2.0 for local agent workflows (Muse Spark Open 816B-A42B is larger but custom-licensed and manually gated). **Google Gemma 4 switched to Apache-2.0**. **NVIDIA's Nemotron 3.5 family** ships mostly under permissive OpenMDW-1.1, including a new 8B *Decision* model class — while **Nemotron 4 Super is only an early-2027 roadmap promise** (don't confuse it with 2024 Nemotron-4-340B repos).
- **Closed frontier reference (§01 table, non-OSS):** GPT-6.3 Astra / 6.2 Sol / 6 Luna, Claude Fable 5.2 / Opus 5.6 / Sonnet 5.6 / Haiku 5.5, Gemini 4 Carbon / Neon / Helium, Grok 5 beta (Grok 4.7 GA), Qwen4-Max, MiniMax-M4 API and Kimi K3.2 Flash. Default posture: open weights for routine volume + residency, closed models routed via §06 gateway for peak long-horizon tasks, with pinned snapshots and logged model reroutes.

**Consolidation & sunset wave — star counts hid these:**
- **Coding assistants:** Tabby (archived Dec 2026), Continue (acquired by Cursor June 2026; README declares repo read-only/unmaintained even though GitHub's `archived` flag is `false`), and Roo Code (shut down May 2026) are out of active picks. Active replacements: Cline, Kilo Code, Zoo Code, Void, Zed and open terminal harnesses.
- **Agent & guardrail frameworks:** AutoGen is archived → migrate to **Microsoft Agent Framework 1.x** (promoted to ⭐). Guardrails AI was acquired by Harvey (Sept 2026) and archived Dec 30, 2026 with its domain lapsed. LLM Guard is archived; Standalone DeepTeam merges into DeepEval as `deepeval.red_team` and deprecates Jan 30, 2027.
- **Infra mergers:** standalone Megatron-Bridge merged back into Megatron-LM (Dec 21, 2026). Langfuse was acquired by ClickHouse (Jan 2026) — core stays MIT, `ee/` is separate (`🟡` open-core). One-API, RouteLLM, Lasso MCP Gateway, `mcp-agent` and Aider have gone many months without main-branch commits/releases — moved to untagged maintenance notes.
- **License tag corrections:** Phoenix is **Elastic License 2.0** (`🟡`, source-available), TensorRT-LLM has NVIDIA-licensed kernel subdirs (`🟡`), LiteLLM and Langfuse are MIT core + proprietary `enterprise/`/`ee/` trees (`🟡`), Wazuh's engine is now AGPLv3 (v5.0.0), and Claude Code is a proprietary client (`© Anthropic PBC` — moved out of OSS picks).

**Cybersecurity completed (§12):** added both directions — *security for AI* (safetensors/cosign artifact integrity, MCP & skill scanners, kernel-enforced `nono` sandboxes with credential isolation, Uber ADR agent detection, agent secret vaults) and *AI for cybersecurity* (HITL agentic SOCs, Tracecat SOAR, OpenSearch/Sigma detection data plane, MISP threat intel, Velociraptor DFIR), plus the CAIO cyber-model access map: frontier vendors now gate cyber capability (OpenAI Daybreak Blue/Red, Google Fairwind Helium for cyber, Anthropic cyber-classifier reroutes, MiniMax Cyber edition). **Takeaway:** security teams need both approved vendor programs *and* an internal open-weight model lane.

**New §21 Data module & lifecycle follow-through:** added a full [Data module](#21--data--databases-warehouses-lakes--data-engineering) (OLTP, OLAP/warehouses, S3 storage, lakehouse formats & catalogs, CDC/streaming/ETL, metadata/quality and AI data tooling). Two data-infra assumptions changed: **MinIO `minio/minio` is archived** (README: no longer maintained; community binaries stopped in Oct 2025) and **Redpanda closed its source** for 26.3.1+ after archiving its repo. For MinIO drop-in continuity we recommend the community code fork **[Silo (`pgsty/silo`)](https://github.com/pgsty/silo)** in §21 (`🔴` AGPL, prebuilt images/packages + full console restored), with SeaweedFS/Ceph/RustFS for clean-license fresh builds. §21 now also covers the full Apache lakehouse stack (formats, tables, streaming storage, catalogs, SQL gateways, DataFusion/Gluten engines, Celeborn/Uniffle remote shuffle, Hive/Hadoop/HBase/Impala, Superset) and **three distinct layers of scheduling** (business DAG, streaming job control plane, cluster compute/admission scheduling). Datawhale is indexed accurately as a Chinese AI/data learning community, not a database product. Default starter-stack components now have [adoption cards](docs/adoption-cards/) with exit triggers and fallbacks, and CI runs `scripts/audit.py` on a weekly schedule.

**Application & business layers added (§22–§25):** extended from AI agents to the real software enterprises buy — [3D & creative media](#22--3d-media--creative-production) (Blender 5.x, OpenUSD, three.js, Penpot, FFmpeg and early clean-room ArtCraft creative apps), [industrial CAD/CAE/factory systems](#23--industrial-design-cad-cae--factory-systems) (**CADCraft** from the ArtCraft / Craft Anything lineage, FreeCAD, CadQuery/build123d, OCCT, OpenFOAM/SU2/ParaView, KiCad, Node-RED/FUXA), [open ERP/CRM/HR](#24--erp-crm--enterprise-management-systems) (Odoo LGPL, ERPNext GPL, pure-Apache OFBiz, Dolibarr, iDempiere, Twenty/Krayin/EspoCRM) and [office/collaboration/BPM/ITSM/low-code](#25--office-collaboration-workflow--it-operations). Key license/EOL findings baked in: Camunda 7 CE is archived EoL while Camunda 8 defaults to non-OSI Camunda License 1.0 (Flowable/Activiti remain pure Apache); AFFiNE self-hosted backend and Stirling-PDF engine require paid production licenses; ThingsBoard 4.4+ switched from Apache to BSL with a 100-device/1-server free commercial cap; Cal.com community repo redirects to `cal.diy` marked personal non-production use. All paired with [business-systems adoption card](docs/adoption-cards/07-business-systems-of-record.md).



**Frontend module added (§26 · 前端工程、UI 原语与审美技能):** added [Frontend Engineering, UI Primitives & Design Taste](#26--frontend-engineering-ui-primitives--design-taste) covering design-taste skills (`taste-skill`, `impeccable`, official Apache-2.0 `frontend-design` skill, Google `DESIGN.md` alpha spec), meta-frameworks & hybrid rendering (Next 16, Nuxt 4, SvelteKit, Astro, RR8/Remix 3), Vite 8 Rolldown unification and Rust build chains, headless primitives (shadcn 2026-07 起新建项目默认切到 Base UI、Radix 仍全支持), enterprise component systems (Ant Design 6 / Element Plus / Naive UI / Arco / MUI X commercial grid boundary), micro-frontends (MF v2 / qiankun 3 vs 停更项), and AI-native streaming UI (Vercel AI SDK, AG-UI, CopilotKit, assistant-ui, Streamdown, DOMPurify XSS gate). Also documents React Server Components `React2Shell` (`CVE-2025-55182` / `CVE-2025-66478`) patching discipline. Paired with [frontend adoption card](docs/adoption-cards/08-frontend-and-ai-ui.md).</details>
<details>
<summary><b>📖 Why another list? · 为什么再做一个清单</b></summary>

<br>

Awesome-LLM, Awesome-LLMOps, awesome-mcp-servers and friends are excellent — but they answer *"what exists?"*. A CAIO needs to answer *"what can I safely ship, and what will legal/security say?"* The market is full of 50k-star projects that no enterprise can touch (wrong license, no air-gap, single-vendor lock-in), and 800-star projects that are perfect to adopt.

So here the organizing principle is the **introduction decision** itself. A `🔴`-license 50k-star repo can be worth *less* to your company than a `🟢`-license 800-star one. Stars are not an inclusion criterion.

市面上的 awesome 清单按技术类别组织，服务工程师与研究者。本清单换一根轴 —— 按 **CAIO 的引入决策链** 分层，并要求每个条目挂一套企业元数据 + 一个可点击的源头链接。抄条目容易，抄不走这套「引入判断」。

</details>

---

## Legend

> Tags are **decision aids, not endorsements.** Final adoption rests with your legal, compliance, and security review.
> 标签是判断辅助，不是背书。最终引入决策以公司法务、合规、安全评审为准。
>
> **License `🟢🟡🔴` and Maturity `⭐🧪👀` are required on every tagged adoption entry.** Reference links (§00 Canon, awesome/meta lists, standards, field reports, sourcing venues) and untagged *Sunset / low-activity* notes intentionally omit them. **Every project name is a link to its first-party source.** Archived or officially unmaintained repos are never new-adoption picks, even if they still have high stars.

| Axis | Values |
| --- | --- |
| **License · 许可证** | 🟢 **Permissive** — Apache-2.0 / MIT / BSD / PostgreSQL / OpenMDW-1.1 across the core, no proprietary `ee/` tree or use-restricting addendum · 🟡 **Conditional** — MPL / LGPL, open-core (MIT/Apache core + separately licensed `ee/`/`enterprise/` tree), custom weight/community licenses allowing commercial use with strings, or ELv2 (source-available, internal self-host allowed; read terms) · 🔴 **Restricted** — GPL / AGPL / RAIL / non-commercial / no license / EU-exclusion, **legal review mandatory** |
| **Maturity · 成熟度** | ⭐ **Production** — proven at scale, de-facto standard *and actively maintained* · 🧪 **Pilot** — engineering-complete, good for a 30–90 day trial · 👀 **Watch** — important direction, still moving or slowing down, track before adopting |
| **Deployment · 部署** | 🏠 **Self-hostable** — on-prem / air-gap, data never leaves · ☁️ **Cloud-first** — private deploy is costly · 📱 **Edge** — runs on-device / edge box |
| **Origin · 来源** | 🇨🇳 **China-led** · 🌍 **Global / overseas-led** |
| **Compliance · 合规** | 🛡️ **Xinchuang-ready** — adapted to Ascend / domestic silicon · ⚠️ **Sensitive** — data-residency / privacy / needs medical-affairs or legal sign-off |

<details>
<summary><b>✅ Inclusion criteria · 收录标准</b></summary>

<br>

**Included** — must satisfy *all*:
1. **Open source** with a stated OSS license (and we note the license type).
2. **Enterprise-introducible** — real production or pilot value; not a demo / toy.
3. **Maps to a layer** of the CAIO decision chain (see Contents).
4. **Active or de-facto standard** — meaningful update in the last ~6 months, *or* already the standard in its niche.
5. **Metadata complete** — at minimum license + maturity.
6. **First-party first** — official org accounts beat personal forks beat second-hand aggregators.

**Not included / footnoted only:**
- Closed SaaS (unless it has an OSS core; commercial products appear only as "for comparison" notes).
- Pure academic repros with no engineering, unmaintained and without replacement value.
- Repos with unclear or contradictory licensing (until clarified).
- Hype forks / mirrors / marketing repos.

</details>

---

## The CAIO Decision Chain

> **How to read this diagram:** the solid arrows are the **delivery & value flow** (models → serving → gateway/context → agents → business outcomes, fed by the §21 Data Plane and connected to §22–§25 open business systems that agents act on via APIs/MCP; training/fine-tuning is an optional branch for most enterprises). Security (§12), quality/governance (§11) and data-residency/private deployment (§16) are **cross-cutting control planes**, not sequential steps you only visit after building the app. §17–§19 are sourcing and ecosystem reference, outside runtime topology.
> 读图逻辑：实线箭头是「交付与价值流」（模型 → 推理 → 网关/上下文 → Agent → 业务结果，由 §21 数据平面供给数据/特征，并经 API/MCP 操作 §22–§25 开源业务系统；训练微调对 99% 的企业只是可选分支）。§12 安全、§11 评测治理与 §16 私有化/数据不出域是**贯穿所有层的横切控制平面**，不是应用做完后才去最后一站打卡；§17–§19 属于采购源头与生态参考，不进入运行时拓扑。

```mermaid
flowchart TB
    MOD["🧠 §01 Models<br/>open weights · closed frontier routing"]
    TRN["🏗️ §02–03 Tune · Kernels<br/>optional post-training · low-level"]
    SRV["⚙️ §04–05 Serve · Schedule<br/>inference engines · K8s serving"]
    GW["🚪 §06–07 Gateway · Context<br/>routing · keys · token efficiency"]
    APP["🤖 §08–10 · §13–15 Agents · Context<br/>orchestration · MCP · RAG · coding · KB"]
    DAT["🗄️ §21 Data Plane<br/>databases · OLAP · object store · lakehouse · ETL"]
    SUITE["🏭 §22–§25 Business Systems<br/>3D/media · CAD/factory · ERP/CRM/HR · office/BPM/ITSM"]
    WEB["🎨 §26 Frontend · UI · Taste<br/>meta-frameworks · headless UI · streaming AI UI"]
    BIZ["🏢 §20 Business Outcomes<br/>after-sales · finance · supply-chain workflows"]

    GOV["🛡️ §11 Quality · Eval · Observe<br/>cross-cutting eval · tracing · guardrails"]
    SEC["🔐 §12 Cyber · AI Security<br/>cross-cutting supply chain · sandbox · red-team · SecOps"]
    INF["🏠 §16 Private · Xinchuang · Edge<br/>cross-cutting residency · air-gap · silicon"]
    HUB["🛰️ §17–19 Source · Meta<br/>hubs · clouds · orgs · related lists"]

    MOD --> SRV --> GW --> APP --> BIZ
    DAT --> APP
    APP -. agent tools over API and MCP .-> SUITE
    APP --> WEB
    WEB --> BIZ
    SUITE --> WEB
    MOD -. optional domain tuning .-> TRN
    TRN --> SRV

    GOV -. guards .-> GW
    GOV -. measures .-> APP
    GOV -. outcomes .-> BIZ
    SEC -. protects .-> SRV
    SEC -. policy and identity .-> GW
    SEC -. runtime and SecOps .-> APP
    SEC -. red-team .-> BIZ
    INF -. residency .-> MOD
    INF -. air-gap runtime .-> SRV
    INF -. on-prem data .-> APP
    INF -. data residency .-> DAT
    HUB -. supplies and tracks .-> MOD
```

---

## Reference Starter Stack

> 🧱 The list's strongest CAIO opinion: an **assembled, coherent open-source stack** you could actually pilot — not 250 disconnected links. Swap freely, but this is a sane default for a regulated/enterprise pilot with a multi-source model policy. Re-audited 2027-01-01: dormant gateways and archived IDE plugins removed from defaults.

| Layer | Default pick (OSS) | Xinchuang / air-gap swap | Why |
| --- | --- | --- | --- |
| **Open-weight models** | [Qwen](https://huggingface.co/Qwen/Qwen4-35B-A3B) (`Qwen4-35B-A3B` Apache-2.0) + [DeepSeek](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) (`V4.1-Flash` MIT) + [Gemma 4](https://huggingface.co/google/gemma-4-31B-it) / [Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) (Western backup) | same (`Qwen` / `DeepSeek` / `GLM-5.3-Flash` MIT; skip MiniMax M4 until weights land) | Multi-source hedge; small MoE/dense models cover high-volume traffic cheaply — weight licenses checked 2027-01-01 |
| **Inference** | [vLLM](#04--inference-engines) | `vllm-ascend` | Throughput standard (`v0.36` line); mature Ascend backend exists |
| **Orchestration** | [Ray Serve](#05--compute-scheduling--serving-orchestration) / [llm-d](#05--compute-scheduling--serving-orchestration) | Ray Serve | Autoscaling, multi-model, K8s-native |
| **Gateway** | [LiteLLM](#06--gateway--routing--api--cost-governance) (🟡 MIT core, `enterprise/` separate) / [Higress](#06--gateway--routing--api--cost-governance) | Higress (pure Apache-2.0) or [Envoy AI Gateway](#06--gateway--routing--api--cost-governance) | Keys · quota · budget · audit in one place; One-API removed after ~11 months without commits |
| **Agents / Apps** | [LangGraph](#08--orchestration-frameworks--agents) + [Microsoft Agent Framework](#08--orchestration-frameworks--agents) (code-first) | LangGraph / [Bisheng](#08--orchestration-frameworks--agents) | MIT-licensed controllable orchestration; MAF 1.x is AutoGen's maintained successor. Low-code: Dify (current LICENSE is plain Apache-2.0) |
| **RAG** | [RAGFlow](#10--rag--knowledge-base--data-processing) + [Milvus](#10--rag--knowledge-base--data-processing) + [BGE](#10--rag--knowledge-base--data-processing) + [MinerU](#10--rag--knowledge-base--data-processing) (🟡) / [Docling](#10--rag--knowledge-base--data-processing) | same (all 🏠; Docling avoids MinerU's high-threshold commercial terms) | Parsing quality is the real RAG bottleneck |
| **Data plane** | [PostgreSQL / DuckDB / StarRocks / Iceberg / SeaweedFS](#21--data--databases-warehouses-lakes--data-engineering) | same (self-hosted; skip archived MinIO) | Transactional DB + local OLAP + open table format + actively maintained S3 storage — full matrix in §21 |
| **Govern** | [Langfuse](#11--evaluation--observability--guardrails--governance) (🟡 MIT core, `ee/` separate) + [promptfoo](#11--evaluation--observability--guardrails--governance) + [NeMo Guardrails](#11--evaluation--observability--guardrails--governance) | Langfuse self-host + promptfoo + `gpt-oss-safeguard` (Apache-2.0) | Without this layer, nothing is board-defensible; keep a pure-permissive fallback path |
| **Secure** | [Trivy](#12--security-red-teaming--aiagent-defense) + [garak](#12--security-red-teaming--aiagent-defense) / [PyRIT](#12--security-red-teaming--aiagent-defense) + [SkillSpector](#12--security-red-teaming--aiagent-defense) / [MCP Scanner](#12--security-red-teaming--aiagent-defense) + [nono](#12--security-red-teaming--aiagent-defense) | same (all 🏠 in local/offline scan mode) | Artifact & dependency hygiene, model red-teaming, skill/MCP scanning and sandboxed agent execution — no cloud-token dependency |
| **Base** | [MindSpore / CANN](#16--private--xinchuang--edge-deployment) | — | Domestic training/inference stack |

> **Closed frontier escalation lane (non-OSS, not part of the OSS default):** when data policy permits, route peak reasoning / long-horizon coding through the §06 gateway to pinned closed models (Claude Opus/Sonnet 5.6, GPT-6.3 Astra / 6.2 Sol, Gemini 4 Neon / Carbon) with budget caps and logged reroutes — never hard-wire a single closed endpoint into business logic. See §01's [closed-model comparison](#closed-frontier-models--comparison-reference-non-oss-no-adoption-tags).

> 🔒 **Air-gap variant:** for a fully self-carried, zero-egress kit (Skills + MCP + Agents + offline model/RAG), see [The Air-gap Bundle](#-the-air-gap-bundle--what-to-self-carry-behind-the-firewall-lan-ready) and the shippable [`/bundle`](bundle/).

---

## Contents

- [🏷️ Legend](#legend) · [🗺️ Decision Chain](#the-caio-decision-chain) · [🧱 Starter Stack](#reference-starter-stack)
- [00 · Philosophy & Concepts — The CAIO Canon](#00--philosophy--concepts--the-caio-canon)
- [01 · Foundation Models & Open Weights](#01--foundation-models--open-weights)
- [02 · Training / Fine-tuning / Post-training (incl. RL)](#02--training--fine-tuning--post-training-incl-rl)
- [03 · High-performance Kernels & Low-level Systems](#03--high-performance-kernels--low-level-systems)
- [04 · Inference Engines](#04--inference-engines)
- [05 · Compute Scheduling & Serving Orchestration](#05--compute-scheduling--serving-orchestration)
- [06 · Gateway / Routing / API & Cost Governance](#06--gateway--routing--api--cost-governance)
- [07 · Context Engineering & Token Efficiency](#07--context-engineering--token-efficiency)
- [08 · Orchestration Frameworks & Agents](#08--orchestration-frameworks--agents)
- [09 · MCP / Tools / Skills](#09--mcp--tools--skills)
- [10 · RAG / Knowledge Base / Data Processing](#10--rag--knowledge-base--data-processing)
- [11 · Evaluation / Observability / Guardrails / Governance](#11--evaluation--observability--guardrails--governance)
- [12 · Security, Red-Teaming & AI/Agent Defense](#12--security-red-teaming--aiagent-defense)
- [13 · Autonomous Research & Scientific Discovery](#13--autonomous-research--scientific-discovery)
- [14 · Vibe Coding — Enterprise R&D Enablement](#14--vibe-coding--enterprise-rd-enablement)
- [15 · Internal Knowledge Base — Research, Docs & Web Collection](#15--internal-knowledge-base--research-docs--web-collection)
- [16 · Private / Xinchuang / Edge Deployment](#16--private--xinchuang--edge-deployment)
- [17 · Platforms, Hubs & Registries — where CAIOs source & host](#17--platforms-hubs--registries--where-caios-source--host)
- [18 · Orgs & People to Follow (open-source account index)](#18--orgs--people-to-follow-open-source-account-index)
- [19 · Other Awesome Lists (meta-index)](#19--other-awesome-lists-meta-index)
- [20 · Department & Vertical Agent Applications](#20--department--vertical-agent-applications)
- [21 · Data — Databases, Warehouses, Lakes & Data Engineering](#21--data--databases-warehouses-lakes--data-engineering)
- [22 · 3D, Media & Creative Production](#22--3d-media--creative-production)
- [23 · Industrial Design, CAD, CAE & Factory Systems](#23--industrial-design-cad-cae--factory-systems)
- [24 · ERP, CRM & Enterprise Management Systems](#24--erp-crm--enterprise-management-systems)
- [25 · Office, Collaboration, Workflow & IT Operations](#25--office-collaboration-workflow--it-operations)
- [26 · Frontend Engineering, UI Primitives & Design Taste](#26--frontend-engineering-ui-primitives--design-taste)
- [🤝 Contributing](#contributing) · [⚖️ Disclaimer](#disclaimer)

> Each section below gives **representative anchor entries** that demonstrate the tagging format; full coverage is community-driven (see [Contributing](CONTRIBUTING.md)).

---

## 00 · Philosophy & Concepts — The CAIO Canon

> **Why this comes first:** tools change every quarter; *judgment* compounds. Before the stack, a CAIO needs a clear head about what these systems are, where they're heading, and how to deploy them without self-deception. These are **ideas, not adoption entries** — no license/maturity tags; each links to its **first-party source** (essay, talk or post). Read them to calibrate the decisions every later section asks you to make.
> 引入逻辑：工具每季度都在变，唯有判断力会复利。这一层是「大佬们怎么想」的原文索引 —— 不是可引入条目、没有许可证标签，只给原文链接，用来校准后面每一层的决策。

**Andrej Karpathy — the paradigm shift**
- **[Software 2.0](https://karpathy.medium.com/software-2-0-a64152b37c35)** — *2017.* Neural nets are a new kind of software: you curate **data** and optimize weights instead of writing explicit logic — rethink your whole software supply chain around datasets.
- **[Software Is Changing (Again) — "Software 3.0"](https://www.youtube.com/watch?v=LCEmiRjPEtQ)** — *YC AI Startup School, 2025.* LLMs are a new computer/OS and **English is the programming interface**; treat models as fallible "people spirits," keep a human on the **autonomy slider**, and build products for agents. ([YC writeup](https://www.ycombinator.com/library/MW-andrej-karpathy-software-is-changing-again))
- **[Intro to Large Language Models — the "LLM OS"](https://www.youtube.com/watch?v=zjkBMFhNj_g)** — *2023.* The best plain-English mental model of an LLM as an OS kernel (context window = RAM, tools = peripherals) — ideal onboarding for non-technical leadership.
- **["The hottest new programming language is English"](https://x.com/karpathy/status/1617979122625712128)** — *2023.* Natural language becomes the primary interface to computers — a shift in *who* can build software.
- **[The origin of "vibe coding"](https://x.com/karpathy/status/1886192184808149383)** — *2025.* Describe intent, let the model generate; productive for prototypes, but output must be **verified, not trusted** (see §14).
- **["AGI is still a decade away" — Dwarkesh Podcast](https://www.dwarkesh.com/p/andrej-karpathy)** — *2025.* It's the **decade of agents**, not the year: today's agents lack continual learning and robust multimodality — calibrate enterprise timelines accordingly.
- **[2025 LLM Year in Review](https://karpathy.bearblog.dev/year-in-review-2025/)** — *2025.* The year's real shift was **RL from verifiable rewards**: models become "jagged" — superhuman where outputs can be checked (code, math), weak elsewhere — which predicts *which of your workflows automate first*.
- **[Sequoia AI Ascent 2026 fireside](https://karpathy.bearblog.dev/sequoia-ascent-2026/)** — *2026.* Dec 2025 was the agentic inflection point; durable advantage = finding **verifiable business domains** the labs haven't trained on and building your own RL environments — and making your product **agent-native** (APIs/CLIs, not clicks).
- **[The Unreasonable Effectiveness of Recurrent Neural Networks](https://karpathy.github.io/2015/05/21/rnn-effectiveness/)** — *2015.* The foundational "wow" of generative sequence models — a historical anchor for how far language modeling has come.

**OpenAI — Sam Altman & the enterprise**
- **[The Intelligence Age](https://ia.samaltman.com/)** — *Altman, 2024.* Deep learning works and scales; plan for **abundant intelligence** reshaping every industry, not a novelty.
- **[Three Observations](https://blog.samaltman.com/three-observations)** — *Altman, 2025.* Intelligence scales with the log of compute; cost per unit of intelligence falls ~10× a year — budget around a steep cost-down curve.
- **[The Gentle Singularity](https://blog.samaltman.com/the-gentle-singularity)** — *Altman, 2025.* The takeoff is underway but feels gradual; agents doing real cognitive work are the near-term inflection — position now, don't wait for a "moment."
- **[Moore's Law for Everything](https://moores.samaltman.com/)** — *Altman, 2021.* If AI drives the cost of goods and services toward zero, the **governance** question — who captures the value — matters as much as the tech.
- **[A Practical Guide to Building Agents (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** — *OpenAI, 2025.* A concrete field guide: when to build an agent, tool/instruction design, orchestration patterns and guardrails.
- **[AI in the Enterprise](https://cdn.openai.com/business-guides-and-resources/ai-in-the-enterprise.pdf)** — *OpenAI, 2025.* Seven adoption lessons from frontier companies: start with evals, embed AI in products, invest early, get experts hands-on, set bold automation goals.
- **[The State of Enterprise AI](https://openai.com/index/the-state-of-enterprise-ai-2025-report/)** — *OpenAI, 2026.* The telemetry successor to *AI in the Enterprise*: reasoning-token consumption per org up **320×** YoY, workers save 40–60 min/day, frontier firms send 2× messages per seat vs the median.
- **[Introducing OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/)** — *OpenAI, 2026.* The enterprise platform pitch: deploy and manage agents "like employees" — shared context, onboarding, permissions. The clearest vendor signal that the bottleneck has moved from model intelligence to **agent operations**.

**Anthropic — Dario Amodei & agent engineering**
- **[Machines of Loving Grace](https://www.darioamodei.com/essay/machines-of-loving-grace)** — *Amodei, 2024.* The concrete optimistic case: "powerful AI" could compress 50–100 years of scientific progress into 5–10 across biology, health and the economy.
- **[Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)** — *Anthropic, 2024.* Start simple: most value comes from composable **workflows**, not autonomous loops — add agentic complexity only when it measurably pays off. The most-cited agent-design piece.
- **[Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** — *Anthropic, 2025.* Context is a finite, managed resource; curating *what enters the window* is the core reliability discipline (see §07).
- **[How We Built Our Multi-Agent Research System](https://www.anthropic.com/engineering/built-multi-agent-research-system)** — *Anthropic, 2025.* Orchestrator + subagents beats a single agent on broad research — but costs far more tokens; match the pattern to task value.
- **[The Urgency of Interpretability](https://www.darioamodei.com/post/the-urgency-of-interpretability)** — *Amodei, 2025.* We deploy systems we don't fully understand; interpretability is a race to win — the governance argument behind §11.
- **[The Adolescence of Technology](https://www.darioamodei.com/essay/the-adolescence-of-technology)** — *Amodei, 2026.* The successor to *Machines of Loving Grace*: five concrete risk classes (autonomy, bio-misuse, power seizure, economic disruption, destabilization) with pragmatic remedies — the defining lab-leader risk essay of 2026.
- **[Policy on the AI Exponential](https://www.darioamodei.com/post/policy-on-the-ai-exponential)** — *Amodei, 2026.* Five policy pillars for the run-up to "a country of geniuses in a datacenter" — the reference document for regulatory horizon-scanning.
- **[Building Multi-Agent Systems: When and How](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)** — *Anthropic, 2026.* The sober counterweight to multi-agent hype: it pays off only for context isolation, parallelization or specialization — most enterprise scenarios are better served by one well-scaffolded agent.
- **[Anthropic Economic Index](https://www.anthropic.com/economic-index)** — *Anthropic, 2026 (ongoing).* The only vendor index linking real usage logs to worker surveys — ground truth for what AI is *actually* used for at work.

**Google / DeepMind**
- **[Agents (whitepaper)](https://www.kaggle.com/whitepaper-agents)** — *Google / Lee Boonstra, 2024.* The canonical primer on the agent stack — model + tools + orchestration — shared vocabulary for architecture debates.
- **[Real-World Generative-AI Use Cases](https://cloud.google.com/transform/101-real-world-generative-ai-use-cases-from-industry-leaders)** — *Google Cloud, 2025.* A 600+ catalog of production deployments by industry — the best "what are peers actually shipping" reference for use-case discovery.
- **[Welcome to the Era of Experience](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf)** — *Silver & Sutton (DeepMind), 2025.* The next leap is agents learning from their **own streams of experience** (RL in the world), not just human data — a signal on where capability heads next.
- **[AI Agent Trends 2026 (PDF)](https://services.google.com/fh/files/misc/google_cloud_ai_agent_trends_2026_report.pdf)** + **[The ROI of AI agents](https://cloud.google.com/transform/roi-of-ai-how-agents-help-business)** — *Google Cloud, 2026.* The most-cited agent-ROI numbers of the cycle: 52% of executives have agents in production, 39% run 10+, 74% see ROI within year one.

**Microsoft — Satya Nadella**
- **[On AI as a cognitive amplifier](https://x.com/satyanadella/status/2066182223213293753)** — *Nadella, 2025.* Reframes the debate from "AI slop" and substitution toward a **theory of mind where AI is a cognitive amplifier** — scaffolding for human potential, not a replacement.
- **[Looking Ahead to 2026](https://snscratchpad.com/posts/looking-ahead-2026/)** — *Nadella, 2025.* "We will evolve from **models to systems**" — advantage shifts from raw model quality to the scaffolding that orchestrates many models and agents reliably.
- **[2025: The Year the Frontier Firm Is Born](https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born)** — *Microsoft Work Trend Index, 2025.* A new org model of hybrid human + agent teams; most leaders expect significant agent integration within 12–18 months.
- **[2026 Work Trend Index: Agents, Human Agency](https://news.microsoft.com/annual-work-trend-index-2026/)** — *Microsoft, 2026.* The "Transformation Paradox": workers are ready, organizations are not — org factors drive **2× more** of AI's impact than individual behavior, and only 19% of orgs sit in the "Frontier zone".

**Other voices**
- **[From Hierarchy to Intelligence](https://www.sequoiacap.com/article/from-hierarchy-to-intelligence/)** — *Jack Dorsey & Roelof Botha (Block / Sequoia), 2026.* The AI-era org needs only three kinds of people — **ICs** (judgment, taste, creativity; one person doing ten people's work), **DRIs** (own the customer outcome and assemble the team), and **Player-Coaches** (build others by *doing*, not directing). An **intelligence layer** replaces the permanent middle-management tier; the best people hold all three roles at once. ([podcast](https://www.sequoiacap.com/podcast/jack-dorsey-every-company-can-now-be-a-mini-agi/))
- **[What's Next for AI Agentic Workflows](https://www.youtube.com/watch?v=sal78ACtGTc)** — *Andrew Ng (Sequoia AI Ascent), 2024.* Agentic patterns — reflection, tool use, planning, multi-agent — dramatically outperform single-shot prompting; the biggest near-term capability lever.
- **["2026: This Is AGI"](https://sequoiacap.com/article/2026-this-is-agi/)** — *Grady & Huang (Sequoia), 2026.* Long-horizon agents are functionally AGI: 2022–24 chat, 2024–25 reasoning, 2026 agents-as-colleagues — with coding as the first domino. The board-deck shorthand for the agent era.
- **[Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report)** — *Stanford HAI, 2026.* The neutral yardstick for any board deck: 88% organizational adoption, gen-AI reached 53% population adoption in 3 years (faster than PC or internet).
- **[AI at Work 2026](https://www.bcg.com/publications/2026/ai-at-work-why-strategy-matters-more-than-tools)** — *BCG, 2026.* ~12,000 workers, 12+ markets: regular users save ~8 hrs/week — and an explicit AI **strategy beats better tools ~5:1** on impact.

> 🧭 Read top-to-bottom, these converge on one message for a CAIO: **the models are a moving target; your durable edge is judgment, governance, and how you wire intelligence into real work** — exactly what §01–§19 operationalize.

## 01 · Foundation Models & Open Weights

> **Adoption logic:** fix your base first with a multi-source open-weight core, then add a gatewayed closed-model lane only where data policy permits. **Weight licenses frequently differ from the code license — and four different terms hide inside "open weights": (1) internal enterprise use, (2) commercial product redistribution, (3) UI attribution, and (4) offering Model-as-a-Service (MaaS) or crossing group-revenue thresholds.** Kimi K3 exempts internal use from its commercial restrictions; Mistral 5 Flash only exempts *temporary* evaluation; GLM-5.4 and MiniMax M3 have their own revenue/review triggers. Read the LICENSE of the **exact checkpoint** you pin.
> 引入逻辑：先用多源开放权重底座定盘，数据政策允许的部分再通过网关调用闭源前沿模型。**权重许可 ≠ 代码许可，「开放权重」内部还藏着四层条款：内部自用、商业产品分发、界面署名、对外提供模型服务（MaaS）及集团营收门槛。** Kimi K3 豁免企业内部使用；Mistral 5 Flash 只豁免「临时测试/评估」；GLM-5.4 与 MiniMax M3 各有营收与审查触发条件。务必按所钉死的具体 checkpoint 阅读 LICENSE 原文。

**China-led open-weight anchors**
- **[DeepSeek](https://github.com/deepseek-ai)** (`deepseek-ai`) 🇨🇳 ⭐ 🟢 🏠 — Cleanest permissive frontier-family license: [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) (Dec 14, 2026; MIT, native multimodal image+text input, 1,048,576-token context in `config.json`) is the current production default alongside [V4-Pro-0813](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) (MIT, 1M context); strong reasoning/code/agentic performance at low serving cost.
- **[Qwen](https://github.com/QwenLM)** (`QwenLM`) 🇨🇳 ⭐ 🟢 🏠 — Broadest permissive ladder: [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Dec 2026, Apache-2.0, 35B-A3B MoE, multimodal, 1M context) is an excellent enterprise throughput default and the Qwen3.x line remains Apache-2.0. ⚠️ Check oversized flagships separately: e.g. `Qwen3.8-2.4T-A95B` carries `license:other`, not Apache-2.0.
- **[GLM](https://github.com/zai-org)** (`zai-org`) 🇨🇳 ⭐ 🟡 🏠 — [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) (1M context, multimodal) ships weights under a custom **GLM-5.4 License** (commercial rights broadly granted, but >$1B group revenue *and* a MaaS business triggers Z.AI security review before commercial use). Prefer [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) when you want plain **MIT** weights without reading custom clauses.
- **[Kimi](https://github.com/MoonshotAI)** (`moonshotai`) 🇨🇳 ⭐ 🟡 🏠 — Open-weight line is now [Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) / K3 (1M context, multimodal) under the custom **Kimi K3 License**: MaaS operators above $20M aggregate 12-month revenue need a separate Moonshot agreement, plus UI attribution above 100M MAU or $20M monthly revenue — **but §4 explicitly exempts internal enterprise use** (and official channels). Operationally: K2 API was scheduled to retire end-Dec 2026 (migrate immediately if still called), and newest K3.2 Flash (Dec 22) is API-only with weights promised later (see closed table below).
- **[MiniMax](https://github.com/MiniMax-AI)** (`MiniMax-AI`) 🇨🇳 ⭐ 🟡 🏠 — Downloadable general models are **M3 / M3.1-Flash** (1M context, multimodal) under the custom **MiniMax Community License**: commercial use requires "Built with MiniMax..." display plus one-time email notice, and prior written authorization if the commercial product/service exceeds $20M yearly revenue; bars military use (H3 media weights add territory restrictions). **[MiniMax M4](https://github.com/MiniMax-AI/MiniMax-M4)** (2.74T-A66B MoE, 1M context, native multimodal) is **not downloadable as of 2027-01-01** — [HF countdown page](https://huggingface.co/MiniMaxAI/MiniMax-M4) lists **2027-01-04 ETA** with license and precision unpublished, and MiniMax's [official post](https://www.minimax.io/blog/m4) says public weights have cyber capabilities attenuated (separate Cyber edition for vetted institutions). Do not put M4 into air-gap capacity plans yet.

**Western / global open-weight anchors (updated Q4 2026)**
- **[Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)** (`meta-models`) 🌍 🧪 🟢 🏠 📱 — verified Meta Superintelligence Labs org: Meta's current local-agent open-weight line, **Apache-2.0** (a clean-license break from Llama): 30B native multimodal model (dedicated perception encoder), 1M context in config, 4-bit weights under ~20GB and a DFlash speculative-decoding drafter designed for 24–32GB local GPU/Mac agents. ⚠️ New 1.5 architecture support in upstream vLLM/SGLang/llama.cpp is still rolling out — verify your serving engine before committing.
- **[Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)** (`meta-models`) 🌍 👀 🟡 🏠 — Large Western open-weight flagship (816B-A42B native multimodal MoE, 1M context, strong coding/agentic positioning, MLX-tuned for Mac Studio M5 Ultra), **not Apache/MIT**: released under the custom **Muse Model License** ("limited commercial terms" per Meta's blog) and a **manual-approval HF gate**. Read the full license after requesting access before budgeting deployment.
- **[Gemma 4](https://huggingface.co/google/gemma-4-31B-it)** (`google`) 🌍 ⭐ 🟢 🏠 📱 — Major license change: **Gemma 4 switched to Apache-2.0** (unlike Gemma 3's custom license). Five sizes — E2B/E4B (text+image+audio, 128K context), 12B (multimodal, 256K), 26B-A4B MoE and 31B dense (text+image, 256K), 140+ languages — now a top clean-license choice for edge, laptop and small-server inference.
- **[Llama](https://github.com/meta-llama)** (`meta-llama` on GitHub; HF `meta-llama`) 🌍 ⭐ 🟡 — Llama Community License (MAU-threshold clause; **not pure OSI open source**). The official Llama HF org has had no new Llama flagship weight generation since Llama 4 Scout/Maverick (2025) — Meta's active open-weight releases now ship under Muse (`meta-models`) above. Keep for installed-base compatibility, not as a new 2027 strategic default.
- **[Mistral](https://github.com/mistralai)** (`mistralai`) 🌍 ⭐ 🟡 🏠 — Split the line by license: [Mistral Large 3](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512), [Small 4](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) and [Ministral 3](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512) remain **Apache-2.0** and are the safe self-host picks. ⚠️ **Mistral 5 Flash / Nano** (`NemoChonk-Flash-422B-A24B-Preview`, Dec 17) use the **Mistral 5 Ecosystem Open-Weight License**: ordinary enterprises are exempt *only* for temporary testing/evaluation/benchmarking — general internal production use requires a separate commercial license, and any MaaS operator (or >$1B group revenue) is excluded outside Mistral's own products.
- **[Phi](https://huggingface.co/microsoft/Phi-4-mini-instruct)** (`microsoft`) 🌍 🧪 🟢 🏠 📱 — Small MIT-licensed model family (`Phi-4-mini`, `Phi-4`); clean license and low footprint, but no Phi-5 generation on Microsoft's official HF org as of 2027-01 — newer Gemma 4 E4B / Qwen small models offer fresher alternatives.
- **[gpt-oss](https://github.com/openai/gpt-oss)** (`openai`) 🌍 ⭐ 🟢 🏠 — OpenAI's Apache-2.0 120B / 20B open-weight models: still an enterprise-safe Western reasoning anchor, though weights date from Aug 2025 (last repo push Oct 2026) — benchmark against Qwen4-35B-A3B and Muse Glimmer 1.5 rather than assuming brand freshness. See also `gpt-oss-safeguard` in §11 for policy safety classification.
- **[NVIDIA Nemotron 3.5](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)** (`nvidia` on HF) 🌍 ⭐ 🟢 🏠 — Broadest new enterprise model-system family, mostly **OpenMDW-1.1** (permissive commercial use, notice retention on redistribution, patent/copyright retaliation, no output-use restrictions — licensee still clears third-party rights): **Lightning 30B-A3B** (fast agent execution), [Super VL 120B-A12B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) (vision-language), compact **Bolt** 74B-A9B / E4B / E2B (edge tiers, E2B 2GB / E4B 4GB memory targets), [Decision 8B](https://huggingface.co/nvidia/Nemotron-3.5-Decision-8B-BF16) (see §06 routing) and [3.5 Parse](https://huggingface.co/nvidia/Nemotron-3.5-Parse) (see §10). ⚠️ Do **not** confuse 2026 refreshes of legacy 2024 `Nemotron-4-340B` repos with the new **Nemotron 4** generation: **Nemotron 4 Super** was announced Dec 1 for **early 2027** (Ultra and Lightning follow) and is not downloadable today; also avoid non-commercial `Nemotron-Labs-*` research models (some are `CC-BY-NC-4.0`).
- **[OLMo / Olmo-core](https://github.com/allenai/Olmo-core)** (`allenai`) 🌍 🧪 🟢 🏠 — Fully open training/modeling reference when data + code + weights auditability matters: legacy [`allenai/OLMo`](https://github.com/allenai/OLMo) explicitly declares itself out of date (unmaintained since Nov 2025) and points to `Olmo-core` (Apache-2.0, active). Pair with Apache-2.0 checkpoints like [Olmo-3.1-32B-Instruct](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct) / Olmo-3-7B-Instruct (check each card; e.g. `Olmo-Research-Preview-72B` is `license:other`).

### Closed frontier models — comparison reference (non-OSS, no adoption tags)

> These are **closed API models**, listed for comparison and gateway routing policy — they violate the open-source rule by design and carry **no OSS tags**. List prices below are per 1M tokens (input / output, standard non-batch tier, USD) verified from first-party model/pricing docs on **2027-01-01**; long-context tiers, cache discounts and regional pricing vary (always pin exact model IDs, not `-latest` aliases).

| Provider | Current models & tiering | Context | List $ / MTok (in / out) | CAIO routing & risk judgment |
| --- | --- | --- | --- | --- |
| **[OpenAI](https://developers.openai.com/api/docs/models)** | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) (`gpt-6.3-astra`, flagship + audio/video perception + persistent Codex mode); `gpt-6.2-sol` (everyday agent workhorse); `gpt-6-luna` (high-volume cheap lane) | 1.05M | Astra $8 / $40 · Sol $2 / $10 · Luna $0.1 / $0.5 | Strong end-to-end coding/agentic execution; use Sol for most production traffic, reserve Astra for hard tasks. Cyber is separately gated via **[Daybreak](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access)** Blue/Red approval (see §12). |
| **[Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)** | Claude Fable 5.2 (`claude-fable-5-2`, hardest long-horizon reasoning); Claude Opus 5.6 (`claude-opus-5-6`, recommended default agentic coding); Claude Sonnet 5.6 (`claude-sonnet-5-6`, volume default); Claude Haiku 5.5 (`claude-haiku-5-5`, routing/extraction) | 1M | Fable $8 / $40 · Opus $4 / $20 · Sonnet $2 / $10 · Haiku from $0.1 / $0.5 ([official table](https://platform.claude.com/docs/en/about-claude/models/overview)) | Excellent coding/knowledge work at half of Fable's price for Opus. ⚠️ Opus/Sonnet 5.6 apply conservative cyber/bio/pretraining safeguards that can **reroute a request to an earlier model** — capture model/fallback metadata in gateway logs so evals and costs don't silently drift. |
| **[Google](https://ai.google.dev/gemini-api/docs/models)** | Gemini 4 Carbon (`gemini-4-carbon`, complex engineering/science + cyber defense positioning); Gemini 4 Neon (`gemini-4-neon`, frontier fast task completion); [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) (`gemini-helium`, high-volume efficiency) | 1M (output up to 64K/1M) | Carbon $4 / $20 · Neon $3 / $15 · Helium $1.5 / $7.5 | Broad native modality ingestion (text/image/audio/video/PDF/Office). Google reports Helium matches Hydrogen's top intelligence with >40% fewer output tokens — strong candidate for parallel subagents after internal eval. Helium for cyber is restricted to approved **Fairwind** accounts. |
| **[xAI](https://docs.x.ai/developers/models)** | `grok-5-beta` (limited beta for selected enterprise teams); GA API `grok-4.7` | Grok 5 beta 576K · 4.7 500K | 5-beta $1 / $3 promo (list $2 / $6) · 4.7 $2 / $6 | Grok 5 is beta-gated — do not anchor production SLAs on beta pricing or access. Benchmark 4.7 / 5 against frontier peers only for non-sensitive workloads allowed off-perimeter. |
| **[Alibaba Qwen4-Max](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/model-pricing.md)** | `qwen4-max` (closed flagship on Model Studio; `Qwen4-35B-A3B` above is the open-weight sibling) | 1M (max output 128K non-thinking / 256K thinking) | ~$1.5 / $4.5 (Singapore list; region/tier dependent) | Convenient burst capacity inside Alibaba Cloud with 1M context; keep sensitive or sovereignty-constrained workloads on self-hosted Apache-2.0 Qwen checkpoints. |
| **[MiniMax M4](https://platform.minimax.io/docs/pricing/overview)** | `MiniMax-M4` and `MiniMax-M4-Highspeed` (API live since Dec 3; open weights pending Jan 4 ETA) | 1M | M4 $0.8 / $3.1 (cache read $0.05) · Highspeed $1.6 / $6.2 | Lowest list-price entry among new 2.7T-class multimodal MoE APIs, but data leaves your perimeter and public weights are cyber-attenuated — treat today as a cloud API, not sovereign open weights. |
| **[Moonshot Kimi](https://platform.moonshot.ai/docs/pricing/chat)** | `kimi-k3.2-flash` (API released Dec 22–28; native image/video input; weights promised later) | 1M | $0.3 / $1.2 (cached input ~$0.006) | Very cheap 1M-context multimodal agent API; **currently closed weights**, so run through the §06 gateway and keep K3.1-Pro self-hosted as an exit option. K2 API retired/scheduled end-Dec. |

> 🧭 **2027 model judgment · 模型总体判断:**
> 1. **The open–closed gap is narrow but uneven.** Independent summaries put the average gap at ~3.3–3.4 percentage points (Mozilla / Stanford AI Index cited in [deepset's 2026 review](https://www.deepset.ai/blog/ai-trends-2026-lessons-for-2027)), while open-weight models reached the majority of token volume on Vercel's gateway at a small fraction of dollars — directional evidence, not a substitute for your own §11 evals on real tickets. Reasoning-heavy, long-horizon and complex agentic work still favors frontier closed models; high-volume extraction, classification, routine coding and RAG are increasingly won by open weights on cost.
> 2. **The winning architecture is a 3-tier router, not a model religion:** (a) **local open-weight default** (`Qwen4-35B-A3B` / `DeepSeek-V4.1-Flash` / `Gemma 4` / `Muse Glimmer 1.5`) for volume, privacy and predictable unit cost; (b) **gatewayed closed escalation** (Sonnet/Opus 5.6, GPT-6.2 Sol/6.3 Astra, Gemini 4 Neon/Carbon) for hard verifiable tasks; (c) **an internal security-model lane** that does not depend on vendor refusal/reroute policies (see §12).
> 3. **Weight freshness is now ~quarterly and model-EOL risk is real** (Kimi K2 API end-Dec retirement, Mistral 5 preview restrictions, MiniMax M4 weight delay). Pin exact checkpoint IDs, keep two harnesses and one self-hosted open-weight fallback warm, and verify weight LICENSE + engine support *before* procurement.

## 02 · Training / Fine-tuning / Post-training (incl. RL)

> **Adoption logic:** 99% of enterprises do not pretrain. The action is in **fine-tuning** (domain adaptation) and **post-training / RL** (alignment + reasoning gains).
> 引入逻辑：重点是微调（领域适配）与后训练/RL（对齐与推理增强）。

**Distributed pretraining / large-scale training**
- **[Megatron-LM](https://github.com/NVIDIA/Megatron-LM)** (`NVIDIA`) 🌍 ⭐ 🟢 — De-facto large-scale parallel training standard (BSD-3-Clause); **absorbed Megatron-Bridge on Dec 21, 2026** (unified Megatron-LM now owns HF checkpoint conversion, SFT/LoRA recipes and standalone Bridge migrations — standalone Bridge repo is read-only).
- **[DeepSpeed](https://github.com/deepspeedai/DeepSpeed)** (`deepspeedai`) 🌍 ⭐ 🟢 — ZeRO optimization; memory & throughput.
- **[NeMo](https://github.com/NVIDIA-NeMo)** (`NVIDIA-NeMo` org) 🌍 ⭐ 🟢 — NVIDIA end-to-end training suite, reorganized into per-domain repos ([Speech](https://github.com/NVIDIA-NeMo/Speech), [Automodel](https://github.com/NVIDIA-NeMo/Automodel)); Megatron-based training/conversion now consolidated in [Megatron-LM](https://github.com/NVIDIA/Megatron-LM). NVIDIA-GPU centric — do not confuse it with a domestic Ascend/NPU stack.
- **[ColossalAI](https://github.com/hpcaitech/ColossalAI)** (`hpcaitech`) 🧪 🟢 — Parallel-training toolbox.
- **[TorchTitan](https://github.com/pytorch/torchtitan)** (`pytorch`) 🧪 🟢 — PyTorch-native large-model training reference.

**Fine-tuning (most common)**
- **[LLaMA-Factory](https://github.com/hiyouga/LlamaFactory)** (`hiyouga`) 🇨🇳 ⭐ 🟢 🏠 — One-stop fine-tuning; the most widely deployed in China.
- **[ms-swift](https://github.com/modelscope/ms-swift)** (`modelscope`) 🇨🇳 ⭐ 🟢 🏠 🛡️ — ModelScope training/tuning suite; good domestic-ecosystem fit.
- **[Unsloth](https://github.com/unslothai/unsloth)** (`unslothai`) 🌍 ⭐ 🟢 — Efficient single-GPU fine-tuning; saves VRAM.
- **[Axolotl](https://github.com/axolotl-ai-cloud/axolotl)** (`axolotl-ai-cloud`) 🌍 ⭐ 🟢 — Config-driven fine-tuning.
- **[TRL](https://github.com/huggingface/trl)** (`huggingface`) 🌍 ⭐ 🟢 — HF post-training library (SFT / DPO / GRPO).

**RLHF / RL (the reasoning-boost hot zone)**
- **[verl](https://github.com/verl-project/verl)** (`verl-project`, ex-`volcengine`) 🇨🇳 ⭐ 🟢 — ByteDance Seed's production-grade RL framework (HybridFlow).
- **[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)** (`OpenRLHF`) 🌍 ⭐ 🟢 — Early-popular, approachable RLHF library.
- **[ROLL](https://github.com/alibaba/ROLL)** (`alibaba`) 🇨🇳 🧪 🟢 — Alibaba large-scale RL framework.
- **[AReaL](https://github.com/areal-project/AReaL)** (`areal-project` / Ant) 🇨🇳 🧪 🟢 — Asynchronous RL, throughput-focused.
- **[slime](https://github.com/THUDM/slime)** (`THUDM`) 🇨🇳 🧪 🟢 — Zhipu/Tsinghua-lineage RL scaling.
- **[NeMo-RL](https://github.com/NVIDIA-NeMo/RL)** (`NVIDIA-NeMo`) 🌍 🧪 🟢 — NVIDIA post-training RL.
- **[DAPO](https://github.com/BytedTsinghua-SIA/DAPO)** (`BytedTsinghua-SIA`) 🇨🇳 👀 🔴 ⚠️ — ByteDance × Tsinghua RL algorithm/system reference (built on verl). ⚠️ **No root LICENSE file in repo** (all rights reserved by default) and no main-branch commits since May 2025 — treat as paper reference only; reuse code/weights only after legal clearance or port ideas into `verl` (Apache-2.0, active).
- **[ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART)** (`OpenPipe`) 🌍 ⭐ 🟢 — GRPO-based RL to give multi-step **agents** "on-the-job" training on open weights (Qwen, gpt-oss, Llama); practical post-training for real agent tasks, not just chat.

**Learn from scratch (capability-building for your seed engineers)**
- **[Karpathy](https://github.com/karpathy)** (`karpathy`) 🌍 ⭐ 🟢 — [nanoGPT](https://github.com/karpathy/nanoGPT) / [llm.c](https://github.com/karpathy/llm.c) / [nanochat](https://github.com/karpathy/nanochat) / [micrograd](https://github.com/karpathy/micrograd); the best "understand LLMs from zero" teaching code.

## 03 · High-performance Kernels & Low-level Systems

> **Adoption logic:** in-house teams need these; almost everyone else only *uses* them, never *edits* them. Understanding them is what lets you push inference/training cost down.
> 引入逻辑：绝大多数公司只「用」不「改」，但理解它们决定你能不能压低成本。

- **[DeepSeek open-infra-index](https://github.com/deepseek-ai/open-infra-index)** (`deepseek-ai`) 🇨🇳 ⭐ 🟢 — Index of [FlashMLA](https://github.com/deepseek-ai/FlashMLA) (MLA decode kernel), [DeepEP](https://github.com/deepseek-ai/DeepEP) (MoE comm library), [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) (FP8 GEMM), [DualPipe](https://github.com/deepseek-ai/DualPipe) (pipeline parallel), [3FS](https://github.com/deepseek-ai/3FS) (parallel filesystem). Production-validated, mostly MIT.
- **[FlashAttention](https://github.com/Dao-AILab/flash-attention)** (`Dao-AILab`) 🌍 ⭐ 🟢 — The attention-acceleration standard.
- **[FlashInfer](https://github.com/flashinfer-ai/flashinfer)** (`flashinfer-ai`) 🌍 ⭐ 🟢 — Kernel library for LLM serving (attention, MoE, sampling); the de-facto kernel backend under vLLM / SGLang / TensorRT-LLM.
- **[Triton](https://github.com/triton-lang/triton)** (`triton-lang`) 🌍 ⭐ 🟢 — Language for writing GPU kernels.
- **[CUTLASS](https://github.com/NVIDIA/cutlass)** (`NVIDIA`) 🌍 ⭐ 🟢 — CUDA matrix-op template library.
- **[Liger-Kernel](https://github.com/linkedin/Liger-Kernel)** (`linkedin`) 🌍 🧪 🟢 — Fused training kernels; saves VRAM.
- **[DeepSpec](https://github.com/deepseek-ai/DeepSpec)** (`deepseek-ai`) 🇨🇳 🧪 🟢 — Full-stack codebase for training and evaluating **speculative decoding** — the reference stack for the biggest current inference cost-cut lever; MIT.

## 04 · Inference Engines

> **Adoption logic:** this is the **main cost battleground.** Engine choice directly sets per-GPU throughput and concurrency cost.
> 引入逻辑：降本主战场，引擎选型直接决定单卡吞吐与并发成本。

- **[vLLM](https://github.com/vllm-project/vllm)** (`vllm-project`) 🌍 ⭐ 🟢 🏠 — High-throughput inference standard (`v0.36.0` released Dec 25, 2026; ~100k stars, daily commits); PagedAttention, native speculative decoding and chunked prefill — default engine for most enterprise GPU fleets.
- **[vllm-ascend](https://github.com/vllm-project/vllm-ascend)** (`vllm-project` / Ascend ecosystem) 🇨🇳 ⭐ 🟢 🏠 🛡️ — Ascend NPU hardware plugin for vLLM (`v0.30` line in Dec 2026, active); enables serving DeepSeek, Qwen and Llama on Ascend 910B/310P-class hardware — key Xinchuang on-prem inference path (validate exact model-card op support per release).
- **[SGLang](https://github.com/sgl-project/sglang)** (`sgl-project`) 🌍 ⭐ 🟢 🏠 — High-performance serving (`v1.0.1` Dec 22, 2026 — reached the v1.x line); strong prefix/radix caching and structured output for RAG and agent workloads.
- **[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)** (`NVIDIA`) 🌍 ⭐ 🟡 🏠 ⚠️ — Peak optimization on NVIDIA GPUs (`v1.3.0` line). Core Apache-2.0, but LICENSE explicitly lists several kernel/cubin directories under the **NVIDIA Software License Agreement + Product Specific Terms** — legal review before redistributing engines/binaries.
- **[LMDeploy](https://github.com/InternLM/lmdeploy)** (`InternLM`) 🇨🇳 ⭐ 🟢 🏠 — InternLM team's deploy stack; domestic-ecosystem friendly.
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** (`ggml-org`) 🌍 ⭐ 🟢 🏠 📱 — CPU / edge / quantized deployment.
- **[Xinference](https://github.com/xorbitsai/inference)** (`xorbitsai`) 🇨🇳 🧪 🟢 🏠 — Multi-model local inference server.
- **[KTransformers](https://github.com/kvcache-ai/ktransformers)** (`kvcache-ai` / Tsinghua) 🇨🇳 ⭐ 🟢 🏠 — Heterogeneous CPU+GPU offload that runs huge MoE models (DeepSeek / Kimi-class) on limited GPU — slashes hardware cost for on-prem serving of frontier-size open weights.
- **[xLLM](https://github.com/jd-opensource/xllm)** (`jd-opensource` / JD.com) 🇨🇳 🧪 🟢 🏠 — Production inference engine for LLM / VLM / DiT / REC, optimized for **diverse / domestic AI accelerators** — a path for sovereign-chip (Xinchuang) or non-NVIDIA fleets.
- **[ds4](https://github.com/antirez/ds4)** (`antirez`) 🌍 🧪 🟢 🏠 — DeepSeek-4 Flash/Pro local inference engine for Metal / CUDA / ROCm by the Redis creator; a credible single-purpose, fully offline alternative to llama.cpp for the strongest open-weight family.
- **[omlx](https://github.com/jundot/omlx)** (`jundot`) 🌍 🧪 🟢 🏠 📱 — Inference server with continuous batching + SSD KV-cache for **Apple Silicon** — turns enterprise Mac fleets into viable inference nodes for large MoE models.

## 05 · Compute Scheduling & Serving Orchestration

> **Adoption logic:** once you have multi-GPU / multi-node clusters, you need a layer *above* the engine for load balancing, autoscaling, and multi-tenancy.
> 引入逻辑：引擎之上需要调度与编排做负载均衡、扩缩容、多租户。

- **[llm-d](https://github.com/llm-d/llm-d)** (`llm-d`) 🌍 🧪 🟢 🏠 — K8s-native vLLM/SGLang orchestration (`v1.1.0` Dec 2026): smart routing, tiered KV-cache, prefill/decode disaggregation and SLO autoscaling; pilot before fleet-wide standardization on disaggregated topology.
- **[llmaz](https://github.com/InftyAI/llmaz)** (`InftyAI`) 🌍 🧪 🟢 🏠 — Lightweight inference platform on K8s.
- **[K8s scheduler-plugins](https://github.com/kubernetes-sigs/scheduler-plugins)** (`kubernetes-sigs`) 🌍 ⭐ 🟢 🏠 — GPU scheduling plugins.
- **[Ray / Ray Serve](https://github.com/ray-project/ray)** (`ray-project`) 🌍 ⭐ 🟢 🏠 — Distributed serving & orchestration; elastic, multi-model.
- **[KServe](https://github.com/kserve/kserve)** (`kserve`) 🌍 ⭐ 🟢 🏠 — The K8s model-serving standard.
- **[NVIDIA Triton](https://github.com/triton-inference-server/server)** + **[Dynamo](https://github.com/ai-dynamo/dynamo)** (`triton-inference-server` / `ai-dynamo`) 🌍 ⭐ 🟢 — Official inference serving, enterprise support.
- **[BentoML](https://github.com/bentoml/BentoML)** / **[OpenLLM](https://github.com/bentoml/OpenLLM)** (`bentoml`) 🌍 ⭐ 🟢 🏠 — Packaging & deployment.
- **[AIBrix](https://github.com/vllm-project/aibrix)** (`vllm-project`) 🌍 🧪 🟢 🏠 — Cost-efficient, pluggable K8s infra for LLM inference (ByteDance-origin): LLM-aware autoscaling, KV-cache offload, routing.
- **[LMCache](https://github.com/LMCache/LMCache)** (`LMCache`) 🌍 🧪 🟢 🏠 — KV-cache layer that accelerates serving via cross-request reuse / offload; pairs with vLLM and llm-d.
- **[OME (Open Model Engine)](https://github.com/ome-projects/ome)** (`ome-projects`) 🌍 🧪 🟢 🏠 — K8s operator for LLM serving: engine-agnostic model lifecycle, GPU scheduling and prefill/decode disaggregation across SGLang / vLLM / TensorRT-LLM / Triton.
- **[kvcached](https://github.com/ovg-project/kvcached)** (`ovg-project`) 🌍 🧪 🟢 🏠 — Virtualized, elastic KV-cache that lets multiple models share GPU memory dynamically; raises utilization on expensive fleets (distinct from LMCache offload).
- **[checkpoint-engine](https://github.com/MoonshotAI/checkpoint-engine)** (`MoonshotAI`) 🇨🇳 🧪 🟢 🏠 — Lightweight middleware to hot-update model weights in running inference engines; for RLHF online updates and zero-downtime model swaps.
- **[Mooncake](https://github.com/kvcache-ai/Mooncake)** (`kvcache-ai` / Moonshot) 🇨🇳 ⭐ 🟢 🏠 — KV-cache-centric **disaggregated** (prefill/decode split) serving platform that powers Kimi in production; pairs with vLLM / SGLang for large-scale, cost-efficient inference.
- **[GPUStack](https://github.com/gpustack/gpustack)** (`gpustack` / Seal) 🇨🇳 ⭐ 🟢 🏠 — Self-hosted GPU-cluster manager that schedules and serves models across vLLM / SGLang (and Ascend / MindIE) nodes — an air-gappable control plane for heterogeneous fleets.

## 06 · Gateway / Routing / API & Cost Governance

> **Adoption logic:** the **first piece of enterprise AI infrastructure** — unify multi-source access, keys/quota/billing, audit, rate-limit, fallback.
> 引入逻辑：企业级 AI「第一块基础设施」，统一接入与治理。

**LLM gateways / API aggregation**
- **[LiteLLM](https://github.com/BerriAI/litellm)** (`BerriAI`) 🌍 ⭐ 🟡 🏠 — Widest model-adapter ecosystem, fast to integrate, self-hostable; **open-core** — MIT outside `litellm/enterprise/`, which carries a separate commercial license (`v1.116` line active).
- **[Portkey Gateway](https://github.com/Portkey-AI/gateway)** (`Portkey-AI`) 🌍 🧪 🟢 🏠 — MIT routing / caching / guardrails / observability gateway. ⚠️ Cadence slowed: last tagged release `v1.15.2` (Jan 2026) and last default-branch commit May 2026 — re-verify maintenance/support commitments before standardizing.
- **[Kong AI Gateway](https://github.com/Kong/kong)** (`Kong`) 🌍 ⭐ 🟢 — AI features on a mature API gateway; first choice if you already run Kong.
- **[Helicone](https://github.com/Helicone/helicone)** (`Helicone`) 🌍 🧪 🟢 🏠 — Lightweight gateway/observability, easy to integrate.
- **[New-API](https://github.com/QuantumNous/new-api)** (`QuantumNous`) 🇨🇳 ⭐ 🔴 🏠 ⚠️ — Actively maintained multi-tenant API gateway with keys, quota, billing and audit (active release cadence into Dec 2026). **AGPL-3.0 — legal review mandatory before network SaaS or redistribution.**
- **[Higress](https://github.com/higress-group/higress)** (`higress-group` / Alibaba) 🇨🇳 ⭐ 🟢 🏠 — AI-native API gateway (Envoy-based) with token rate-limiting, semantic cache and content-safety plugins; China-origin, good Xinchuang/medical-content-safety story.
- **[Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway)** (`envoyproxy` / CNCF) 🌍 🧪 🟢 🏠 — CNCF-backed, Envoy-native unified gateway for GenAI traffic; the natural fit for enterprises already standardized on Envoy / Kubernetes.
- **[Bifrost](https://github.com/maximhq/bifrost)** (`maximhq`) 🌍 ⭐ 🟢 🏠 — High-throughput AI gateway (claims ~50× LiteLLM, <100µs overhead at 5k RPS) with adaptive load balancing, cluster mode, guardrails and 1000+ models.
- **[Plano (ex-Arch)](https://github.com/katanemo/plano)** (`katanemo`) 🌍 ⭐ 🟢 🏠 — Envoy-based AI-native proxy / data plane for agentic apps: smart LLM routing, safety and observability at the edge of every agent call.

**Model routing (pick a model per prompt — cut cost, raise quality)**
- **[vLLM Semantic Router](https://github.com/vllm-project/semantic-router)** (`vllm-project`) 🌍 🧪 🟢 🏠 — Open, programmable signal-driven decision layer for model and compute routing (`v0.5.0` Dec 2026, Apache-2.0, very active) — modern maintained successor to early research routers.
- **[Semantic Router](https://github.com/aurelio-labs/semantic-router)** (`aurelio-labs`) 🌍 🧪 🟢 — Lightweight semantic-embedding routing library (active through Dec 2026).
- **[Nemotron 3.5 Decision](https://huggingface.co/nvidia/Nemotron-3.5-Decision-8B-BF16)** (`nvidia` on HF) 🌍 🧪 🟢 🏠 — NVIDIA's 8B **bounded-choice decision model** (OpenMDW-1.1, Dec 15, 2026): classifies/selects from a defined option set and outputs probabilities for model/tool routing, policy pre-checks and confidence-based escalation to a larger model or human. Complements, rather than replaces, prompt-embedding routers.

> ⚠️ **Maintenance watch (untagged — do not start new deployments without a pinned fork):** [One-API](https://github.com/songquanpeng/one-api) (MIT — last release Feb 2025 and last main commit Feb 2025; replace with active New-API if AGPL is acceptable, or Higress / LiteLLM / Envoy AI Gateway) and [RouteLLM](https://github.com/lm-sys/RouteLLM) (last main commit Aug 2024 — superseded in practice by maintained routing layers above).

> ⚠️ The gateway is where keys and logs converge — design security / audit / PII-redaction *here*; it's the cheapest place to do it.

## 07 · Context Engineering & Token Efficiency

> **Adoption logic:** cuts the API/inference bill directly. As "Vibe Coding" scales across your dev team, token cost rises — this layer is explicit ROI.
> 引入逻辑：直接砍 API/推理账单，显性 ROI。

- **[rtk (Rust Token Killer)](https://github.com/rtk-ai/rtk)** (`rtk-ai`) 🌍 ⭐ 🟢 🏠 — CLI proxy that filters/compresses shell command output before it enters context (project reports 60–90% token cuts; Apache-2.0 `v1.4` line); hooks into major coding agents. **Measure task pass-rate alongside token savings** — compressed-away error lines can break debugging.
- **[Headroom](https://github.com/headroomlabs-ai/headroom)** (`headroomlabs-ai`) 🌍 ⭐ 🟢 🏠 — Compresses tool outputs, logs, files and RAG chunks before they reach the LLM (vendor claims 60–95% reduction; `v0.47` line active); library, proxy or MCP modes. Run a §11 needle/faithfulness regression on your own corpus before turning compression on globally.
- **[LLMLingua](https://github.com/microsoft/LLMLingua)** (`microsoft`) 🌍 🧪 🟢 — Prompt / context compression.
- **[kvpress](https://github.com/NVIDIA/kvpress)** (`NVIDIA`) 🌍 🧪 🟢 — KV-cache compression toolkit (a library of "press" methods) to shrink long-context memory with minimal accuracy loss.
- **[Repomix](https://github.com/yamadashy/repomix)** (`yamadashy`) 🌍 ⭐ 🟢 — Pack a repo into a single file to feed a model.
- **[code2prompt](https://github.com/mufeedvh/code2prompt)** (`mufeedvh`) 🌍 ⭐ 🟢 — Actively maintained CLI for assembling code context with templates and token counts (`v5.0` line, Dec 2026).
- **[Graphify](https://github.com/Graphify-Labs/graphify)** (`Graphify-Labs`) 🌍 🧪 🟢 🏠 ⚠️ — Turns a codebase (plus docs/PDFs) into a queryable knowledge graph (`graph.json` + interactive HTML) instead of repeated file-grepping. **Tree-sitter code AST parsing is deterministic and local**; semantic passes over docs/images use your configured LLM — point that at an internal endpoint for data residency. Fast-moving (2026 breakout), so pilot.

## 08 · Orchestration Frameworks & Agents

> **Adoption logic:** the main vehicle for internal enablement (sales / support / docs / R&D). In regulated/medical settings, prefer controllable, auditable, deterministic frameworks — and check the upstream repository's *actual* maintenance status, not just star count.
> 引入逻辑：内部赋能落地的主载体；合规场景优先可控、可审计、确定性强的框架。2026 年多家明星 Agent 框架停更或被收购整合，选型必须看上游真实维护状态而非历史星数。

- **[LangGraph](https://github.com/langchain-ai/langgraph)** (`langchain-ai`) 🌍 ⭐ 🟢 🏠 — Graph-based agent orchestration; MIT, production-ready, highly controllable with checkpointing and human-in-the-loop — default code-first backbone.
- **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)** (`microsoft`) 🌍 ⭐ 🟢 🏠 — MIT framework for Python and .NET; **1.0 GA shipped April 2026** with stable APIs and long-term support commitment (active `1.2x` package line in Dec 2026), deterministic graph workflows, checkpointing, MCP and A2A — the official, production-ready successor to AutoGen and Semantic Kernel orchestration. Pin package minor versions because releases ship frequently.
- **[LlamaIndex](https://github.com/run-llama/llama_index)** (`run-llama`) 🌍 ⭐ 🟢 🏠 — RAG / agent data framework.
- **[DSPy](https://github.com/stanfordnlp/dspy)** (`stanfordnlp`) 🌍 🧪 🟢 — Declarative prompt / program optimization (`3.5.x` line, active).
- **[DeerFlow](https://github.com/bytedance/deer-flow)** (`bytedance`) 🇨🇳 ⭐ 🟢 🏠 — Long-horizon **SuperAgent harness** (v2.x line, MIT: sandboxes, memory, skills, subagents, message gateway) — grew from deep research into a full agent base (`v2.2.0` Nov 2026, active).
- **[AgentScope](https://github.com/agentscope-ai/agentscope)** (`agentscope-ai` / Alibaba) 🇨🇳 ⭐ 🟢 🏠 — Production agent framework with fine-grained permissions, multi-tenancy, sandboxing, MCP + A2A and K8s deploy; Python / TS / **Java** — the JVM-enterprise-friendly pick (`v2.0.x` line).
- **[Dify](https://github.com/langgenius/dify)** (`langgenius`) 🇨🇳 ⭐ 🟢 🏠 — Popular low-code LLM app / workflow platform, self-hostable (`1.21` line active Dec 2026). License update: current main `LICENSE` is **plain Apache-2.0 without the legacy multi-tenant/branding addendum** — still verify the `LICENSE` file inside your exact pinned release tag.
- **[OpenHands](https://github.com/OpenHands/OpenHands)** (`OpenHands`) 🌍 ⭐ 🟢 🏠 — Open-source coding agent (`v1.60` line, MIT, daily releases) — strong for sandboxed software-engineering tasks.
- **[n8n](https://github.com/n8n-io/n8n)** (`n8n-io`) 🌍 ⭐ 🟡 🏠 — Workflow automation with AI nodes (Sustainable Use License + separate `.ee.` enterprise license; confirm terms).
- **[CrewAI](https://github.com/crewAIInc/crewAI)** (`crewAIInc`) 🌍 ⭐ 🟢 — Role-based multi-agent orchestration; popular for business-user agent teams.
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** (`pydantic`) 🌍 ⭐ 🟢 — Type-safe agent framework (`v2.x` line); strong fit for testable, schema-validated enterprise agents (also covers structured output validation formerly handled by archived Guardrails AI).
- **[Google ADK](https://github.com/google/adk-python)** (`google`) 🌍 ⭐ 🟢 — Code-first Agent Development Kit (`v2.17` line): build, evaluate, deploy.
- **[Agno](https://github.com/agno-agi/agno)** (`agno-agi`) 🌍 ⭐ 🟢 — High-performance framework to build and run agent platforms (`v3.x` line).
- **[Bisheng](https://github.com/dataelement/bisheng)** (`dataelement`) 🇨🇳 ⭐ 🟢 🏠 — Pure Apache-2.0 enterprise LLM app platform: workflow + RAG + agents + fine-tune + observability, self-hostable — clean-license low-code alternative when Dify customization terms worry legal.
- **[Agent Executor (AX)](https://github.com/google/ax)** (`google`) 🌍 🧪 🟢 🏠 — Google's distributed agent runtime primitive (`v0.4` line): durable execution, snapshot/resume on crash and sandboxed isolation for long-running agentic workloads — a runtime primitive, not a full framework.
- **[Symphony](https://github.com/openai/symphony)** (`openai`) 🌍 👀 🟢 — OpenAI's Codex-ticket orchestration spec/layer (turns tracker tickets into isolated coding-agent runs). Still `v0.0.x` engineering preview with no commits since Sept 2026 — track, do not standardize org-wide.
- **[Shannon](https://github.com/Kocoro-lab/Shannon)** (`Kocoro-lab`) 🌍 🧪 🟢 🏠 — Production-oriented multi-agent orchestration on Temporal durable workflows, with budget/policy enforcement, a Rust sandbox and OpenTelemetry/Prometheus observability.
- **[agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox)** (`kubernetes-sigs`) 🌍 ⭐ 🟢 🏠 — Official Kubernetes SIG project (`v1.0.x` line, Dec 2026): isolated, stateful, singleton sandboxes as a standard execution substrate for agent runtimes on existing Kubernetes.
- **[Langflow](https://github.com/langflow-ai/langflow)** (`langflow-ai`) 🌍 ⭐ 🟢 🏠 — Visual low-code builder for agents & RAG flows; self-hostable and can export a flow as an API or MCP server. (Telemetry on by default; set `DO_NOT_TRACK` for air-gap.)
- **[Paperclip](https://github.com/paperclipai/paperclip)** (`paperclipai`) 🌍 ⭐ 🟢 🏠 — Open **agent workforce console**: assign, review and audit fleets of agents at work — the management layer *above* your agent frameworks.
- **[nanobot](https://github.com/HKUDS/nanobot)** (`HKUDS`) 🌍 ⭐ 🟢 🏠 — Lightweight MIT agent runtime for tools, chats and workflows from the LightRAG group; small footprint, fast-moving (`v0.5` line) — review code maturity before embedding in core systems.
- **[Page Agent](https://github.com/alibaba/page-agent)** (`alibaba`) 🇨🇳 ⭐ 🟢 🏠 — In-page GUI agent that drives a web app's DOM from natural-language instructions via a single script tag — adds an assistant layer to existing internal web tools without a rewrite; MIT.
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** (`opensandbox-group`) 🌍 🧪 🟢 🏠 — Secure, extensible sandbox runtime for agent code execution (`1.3` release line, active Dec 2026) — self-hostable alternative to sandbox SaaS; pairs with `agent-sandbox` above.
- **[OpenClaw](https://github.com/openclaw/openclaw)** (`openclaw`) 🌍 ⭐ 🟢 🏠 — General-purpose personal AI assistant / agent harness widely wrapped in enterprise ecosystems; raw LICENSE is plain MIT even when GitHub's license detector reports `NOASSERTION`/none. High privilege by design — isolate sandbox and credentials per §12.
- **[SAP Cloud SDK for AI](https://github.com/SAP/ai-sdk-js)** (`SAP`) 🌍 ⭐ 🟢 — Apache-2.0 official SDK (JS/TS, Java, Python) for SAP AI Core, Generative AI Hub and Orchestration — the genuine open-source pro-code substrate under SAP's closed Joule-era agents.
- **[SAP Astonish](https://github.com/SAP/astonish)** (`SAP`) 🌍 👀 🟢 🏠 — SAP's Apache-2.0 multi-tenant agent platform for teams (Studio, CLI, shared memory, reusable flows, sandboxed execution); very small community despite active pushes — experiment only.
- **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** (`anthropics`) 🌍 ⭐ 🟢 — Anthropic's official MIT SDK for building tool-using, MCP-integrated agent loops with subagents, session memory and human-in-the-loop approvals; model calls target Anthropic models (or compatible routing layers), so it is open *client code*, not air-gapped weights.

> **Sunset / legacy — untagged reference only (do not start new deployments; links verified 2027-01-01):**
> - [AutoGen](https://github.com/microsoft/autogen) — archived by Microsoft in Nov 2026 (MIT code, CC-BY docs); upstream explicitly directs new users to **Microsoft Agent Framework** above and publishes an AutoGen→MAF migration guide. Legacy AutoGen Studio/research forks carry unpatched security risk.
> - [MetaGPT](https://github.com/FoundationAgents/MetaGPT) — last tagged release `v0.8.1` (April 2024) and last default-branch commit Jan 2026; keep only for historical multi-agent research reference.
> - [Joule A2A Agent Toolkit](https://github.com/SAP-samples/joule-a2a-agent-toolkit) — archived (redirects to `SAP-archive/joule-a2a-agent-toolkit`); use SAP Cloud SDK for AI or current SAP Joule tooling instead.
> - [Agentforce Agent SDK](https://github.com/salesforce/agent-sdk) — archived Sept 2026 and was only a client wrapper around Salesforce's closed Agentforce platform; pin a fork solely for existing internal maintenance if legal approves.

> ⚠️ Medical Class II/III: fully dynamic multi-agent systems conflict with NMPA "deterministic, auditable" requirements — freeze a traceable chain at the orchestration layer.

## 09 · MCP / Tools / Skills

> **Adoption logic:** the protocol + capability layer that lets agents safely touch enterprise systems. The enterprise focus is *gatewayed MCP + audit + permissions*.
> 引入逻辑：让 Agent 安全接入企业系统的协议层与能力层。

- **[Model Context Protocol](https://modelcontextprotocol.io)** (`modelcontextprotocol`) 🌍 ⭐ 🟢 — Open protocol and official SDKs ([org](https://github.com/modelcontextprotocol)); current specification revision **`2026-07-28`** with Python SDK 2.x line. Stewardship moved to the **Linux Foundation's Agentic AI Foundation (AAIF)** (announced Dec 9, 2025 alongside `AGENTS.md` and `goose`), reducing single-vendor governance lock-in; verify OAuth/RBAC and session controls before exposing remote servers.
- **[awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** (`punkpeye`) 🌍 — The master index of MCP servers.
- **[awesome-mcp-enterprise](https://github.com/bh-rat/awesome-mcp-enterprise)** (`bh-rat`) 🌍 — Enterprise-grade MCP subset.
- **[mcpo](https://github.com/open-webui/mcpo)** (`open-webui`) 🌍 🧪 🟢 🏠 — Lightweight MIT proxy exposing MCP servers as OpenAPI endpoints (active through Dec 2026); useful for adapting legacy REST tooling to MCP clients, but pair with a real auth/audit gateway before multi-tenant use.
- **[MCP Gateway (Microsoft)](https://github.com/microsoft/mcp-gateway)** (`microsoft`) 🌍 🧪 🟢 🏠 — K8s reverse proxy + control plane for MCP servers: session-aware stateful routing, lifecycle management, OAuth2 / Entra ID + RBAC. The MCP front door for Azure/K8s shops.
- **[ContextForge (MCP Gateway)](https://github.com/IBM/mcp-context-forge)** (`IBM`) 🌍 🧪 🟢 🏠 — IBM's Apache-2.0 MCP / A2A / REST gateway + registry (`v1.1` line): federate and proxy tools behind one governed front door with auth, observability and an **air-gapped container build** (`Containerfile.lite`). Clean-license choice for behind-the-firewall MCP.
- **[ToolHive](https://github.com/stacklok/toolhive)** (`stacklok`) 🌍 🧪 🟢 🏠 — Apache-2.0 MCP platform (`v0.82` line, Stacklok): runs each MCP server in an isolated container with minimal permissions, adds gateway/registry-server with provenance & signing, OIDC/SSO policy enforcement, audit logs and a Kubernetes operator. Compare feature split with paid Stacklok Enterprise before assuming every UI/compliance feature is in core; complements [ContextForge](#09--mcp--tools--skills).
- **[Archestra](https://github.com/archestra-ai/archestra)** (`archestra-ai`) 🌍 🧪 🔴 🏠 ⚠️ — Enterprise AI platform: private MCP registry + K8s MCP gateway + deterministic guardrails (prompt-injection isolation) + A2A orchestration. **AGPL-3.0 — legal review before SaaS redistribution.**
- **[Composio](https://github.com/ComposioHQ/composio)** (`ComposioHQ`) 🌍 🧪 🟢 — Tool integration.
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** (`PrefectHQ`) 🌍 ⭐ 🟢 — The fast, Pythonic way to build MCP servers and clients.
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** (`ChromeDevTools`) 🌍 ⭐ 🟢 🏠 — Official MCP server that gives coding agents live control of Chrome for automation, debugging and performance tracing; the de-facto browser-control MCP server.
- **[awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)** (`ComposioHQ`) 🌍 — Skills asset index.
- **[SkillHub](https://github.com/iflytek/skillhub)** (`iflytek`) 🇨🇳 🧪 🟢 🏠 — Self-hosted enterprise agent-skill registry: publish & version SKILL.md packages, team namespaces, RBAC + audit logs, on-prem Docker/K8s. A governed "npm for agent skills."
- **[agent-skills](https://github.com/addyosmani/agent-skills)** (`addyosmani`) 🌍 ⭐ 🟢 — Production-grade engineering skill library for coding agents curated by Addy Osmani (Google Chrome); MIT, directly importable into Claude Code / Codex fleets.
- **[Google Skills](https://github.com/google/skills)** (`google`) 🌍 🧪 🟢 — First-party agent skill packages for Google products and technologies — the vendor-maintained counterpart to the community skill libraries above.
- **[financial-services](https://github.com/anthropics/financial-services)** (`anthropics`) 🌍 🧪 🟢 — Anthropic's official skill/agent pack for financial-services workflows — the first vendor-maintained **regulated-vertical** skill pack, and the pattern to replicate for your own vertical.
- **[Stripe Agent Toolkit](https://github.com/stripe/ai)** (`stripe`) 🌍 🧪 🟢 — MIT toolkit exposing Stripe payments / billing tools to agent frameworks and MCP — the one major finance-adjacent vendor shipping a genuinely open, actively maintained agent toolkit.
- **[Salesforce sf-skills](https://github.com/forcedotcom/sf-skills)** (`forcedotcom`) 🌍 🧪 🟢 — Apache-2.0 curated collection of Salesforce agent skills, optimized for Agentforce Vibes but compatible with general coding agents; the most active repo in Salesforce's agent OSS set.
- **[Skills for Copilot Studio](https://github.com/microsoft/skills-for-copilot-studio)** (`microsoft`) 🌍 🧪 🟢 — MIT first-party Skill that lets coding agents (Claude Code, Copilot CLI, etc.) author and edit Copilot Studio agents as YAML; the Copilot Studio runtime itself remains closed SaaS.
- **[Kingdee Skill Publisher](https://github.com/kingdee/kingdee-skill-publisher)** (`kingdee`) 🇨🇳 👀 🟢 — Tiny reference sample (last commit Mar 2026) of a MIT meta-Skill that generates and publishes Cangqiong ERP business Skills (financial voucher query, supply-chain order query) on top of Kingdee's open-platform APIs and MCP services — the one first-party OSS artifact from a major China ERP vendor's agent stack.
> ⚠️ **Maintenance watch (untagged — removed from tagged picks):** [Lasso MCP Gateway](https://github.com/lasso-security/mcp-gateway) and [mcp-agent](https://github.com/lastmile-ai/mcp-agent) both had their last default-branch commits in **January 2026** (`mcp-agent`'s last release was `v0.0.21` in May 2025) — do not standardize new production stacks on them; use FastMCP + LangGraph/Pydantic AI or Microsoft Agent Framework with ContextForge / Microsoft MCP Gateway / ToolHive above.

## 10 · RAG / Knowledge Base / Data Processing

> 🔗 Full database, OLAP/warehouse, S3 object storage, lakehouse format and ETL pipeline stack is in [§21 Data](#21--data--databases-warehouses-lakes--data-engineering); vector indexes below overlap only where a vector engine also serves general data workloads.
>
> **Adoption logic:** the base for internal-knowledge enablement and product RAG. **Document-parsing quality is usually the real make-or-break of RAG.**
> 引入逻辑：文档解析质量往往是 RAG 成败的真正瓶颈。

**Vector DB / retrieval**
- **[Milvus](https://github.com/milvus-io/milvus)** (`milvus-io` / Zilliz) 🇨🇳 ⭐ 🟢 🏠 — Mainstream vector database.
- **[Qdrant](https://github.com/qdrant/qdrant)** (`qdrant`) 🌍 ⭐ 🟢 🏠 — Rust vector DB.
- **[pgvector](https://github.com/pgvector/pgvector)** (`pgvector`) 🌍 ⭐ 🟢 🏠 — Postgres extension; lowest ops overhead.
- **[TurboVec](https://github.com/RyanCodrai/turbovec)** (`RyanCodrai`) 🌍 🧪 🟢 🏠 — Embedded vector **index** (FAISS-class library, **not a server DB**) on Google Research's TurboQuant quantizer; ~16× compression vs float32 with recall close to FAISS-PQ (project-reported). MIT. Embedded-index limits apply: no distributed clustering, constrained metadata filtering — PoC/local RAG only. New & small team — vet before production.
- **[zvec](https://github.com/alibaba/zvec)** (`alibaba`) 🇨🇳 🧪 🟢 🏠 — Lightweight **in-process vector database** (`v0.9` line, Apache-2.0) — closer to "SQLite for vectors" than an index-only library; removes a whole service tier for embedded / edge RAG and complements Milvus/Qdrant at the small end.

**Embedding / rerank**
- **[BGE](https://github.com/FlagOpen/FlagEmbedding)** (`FlagOpen` / BAAI) 🇨🇳 ⭐ 🟢 🏠 — BGE-M3 / BGE-Reranker; first choice for Chinese-language RAG retrieval.
- **[rerankers](https://github.com/AnswerDotAI/rerankers)** (`AnswerDotAI`) 🌍 🧪 🟢 — Lightweight wrapper API across cross-encoder / reranker models for quick experiments (note: no default-branch commits since Dec 2025; fine as a stable library, but not actively evolving).
- **[TEI (text-embeddings-inference)](https://github.com/huggingface/text-embeddings-inference)** (`huggingface`) 🌍 ⭐ 🟢 🏠 — Production embedding and reranker inference server (Apache-2.0, `v1.10` line): serves BGE and other supported encoder/reranker checkpoints over HTTP/gRPC with batching — the missing serving layer above raw BGE weights for high-QPS RAG.

**RAG frameworks / app platforms**
- **[RAGFlow](https://github.com/infiniflow/ragflow)** (`infiniflow`) 🇨🇳 ⭐ 🟢 🏠 — RAG engine with deep document understanding.
- **[LightRAG](https://github.com/HKUDS/LightRAG)** (`HKUDS`) 🌍 🧪 🟢 — Graph-augmented RAG.
- **[GraphRAG](https://github.com/microsoft/graphrag)** (`microsoft`) 🌍 🧪 🟢 — Knowledge-graph RAG.
- **[FastGPT](https://github.com/labring/FastGPT)** (`labring`) 🇨🇳 ⭐ 🟡 🏠 — Knowledge-base Q&A platform (`v4.18` line active). Custom *FastGPT Open Source License* (Apache-2.0 base + addendum): commercial use allowed, but **operating a competing multi-tenant SaaS without written authorization and removing logo/copyright** require a commercial license — tag corrected from 🟢.

**Document parsing (the real bottleneck)**
- **[Nemotron 3.5 Parse](https://huggingface.co/nvidia/Nemotron-3.5-Parse)** (`nvidia` on HF) 🌍 🧪 🟢 🏠 — Tiny **0.631B-parameter** document-parsing VLM (OpenMDW-1.1, NVIDIA HF): converts page images into text, tables, chart data, reading order and bounding boxes exported as Markdown / HTML / JSON, with optional DFlash2 drafter for throughput; vendor-reported 75.20 on ParseBench (triple-pass) — validate on your own scanned PDFs before replacing heavier pipelines.
- **[MinerU](https://github.com/opendatalab/MinerU)** (`opendatalab`) 🇨🇳 ⭐ 🟡 🏠 — PDF / layout parsing; the domestic first choice. ⚠️ Apache-2.0 **+ additional terms** — confirm for large-scale commercial use.
- **[Docling](https://github.com/docling-project/docling)** (`docling-project` / IBM) 🌍 ⭐ 🟢 🏠 — Documents → structured data.
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** (`Unstructured-IO`) 🌍 ⭐ 🟢 🏠 — Open-source document parsing library (LICENSE is Apache-2.0 — verified full text; tag corrected from 🟡). Hosted Unstructured Platform is a separate commercial service, not covered by this tag.
- **[markitdown](https://github.com/microsoft/markitdown)** (`microsoft`) 🌍 ⭐ 🟢 — Convert Office / PDF / HTML and more into clean Markdown for LLMs.
- **[LiteParse](https://github.com/run-llama/liteparse)** (`run-llama`) 🌍 🧪 🟢 🏠 — Fast, local, model-free document parser (PDF / Office → clean structured output) from the LlamaIndex team; no GPU or API — the on-prem answer to paid parse services.
- **[MonkeyOCR](https://github.com/Yuliang-Liu/MonkeyOCR)** (`Yuliang-Liu`) 🇨🇳 🧪 🟢 🏠 — Lightweight LMM-based document-parsing model; strong on tables, formulas and complex layouts for high-fidelity RAG ingestion of scanned/visual docs.
- **[OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf)** (`opendataloader-project`) 🌍 🧪 🟢 🏠 — Parses PDFs into AI-ready structured output and automates PDF accessibility tagging; a clean Apache-2.0 alternative in the parser cluster with a compliance angle for regulated documents.
- **[ParseBench](https://github.com/run-llama/ParseBench)** (`run-llama`) 🌍 🧪 🟢 — Reproducible benchmark to objectively compare document parsers (OCR, tables, layout) before you standardize on one — the eval companion to the parsers above.
- **[Unlimited-OCR](https://github.com/baidu/Unlimited-OCR)** (`baidu`) 🇨🇳 🧪 🟢 🏠 — Baidu's open-weight OCR model and toolkit for one-shot parsing of very long documents into structured output; MIT code — check the Hugging Face weight terms separately.

**Web ingestion & memory**
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** (`unclecode`) 🌍 ⭐ 🟢 — LLM-friendly web crawler / scraper for RAG data ingestion.
- **[mem0](https://github.com/mem0ai/mem0)** (`mem0ai`) 🌍 ⭐ 🟢 — Memory layer for agents; persistent user / agent memory across sessions.
- **[MemPalace](https://github.com/MemPalace/mempalace)** (`MemPalace`) 🌍 ⭐ 🟢 🏠 — Benchmark-driven agent memory with **published evals** — the evidence-backed alternative in the 2026 memory race; MIT, self-hostable.
- **[Hindsight](https://github.com/vectorize-io/hindsight)** (`vectorize-io`) 🌍 🧪 🟢 🏠 — Self-improving long-term agent memory that learns from past interactions; a vendor-neutral memory backbone, an alternative to mem0.
- **[memsearch](https://github.com/zilliztech/memsearch)** (`zilliztech` / Zilliz) 🇨🇳 🧪 🟢 🏠 — Persistent, unified agent memory backed by Markdown + Milvus; governance-friendly plaintext storage over a production vector DB.
- **[OpenViking](https://github.com/volcengine/OpenViking)** (`volcengine` / ByteDance) 🇨🇳 🧪 🔴 🏠 — Open "context database" for agents: unifies memory, resources and skills under a filesystem paradigm with hierarchical, self-evolving context delivery. **AGPL-3.0 — legal review before SaaS redistribution.**
- **[TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** (`TencentCloud`) 🇨🇳 🧪 🟢 🏠 — Team-level memory hub that turns conversations, docs and code into governed, shareable memory assets (chat memory, skills, an LLM-wiki, a code graph) usable across agent frameworks; MIT via a custom-worded LICENSE file (GitHub reports no SPDX id).

**Knowledge formats & context standards**
- **[Auto Ontology](https://github.com/NVIDIA/auto-ontology)** (`NVIDIA`) 🌍 👀 🟢 🏠 ⚠️ — Open library that drafts a **semantic layer over databases** — business terms with synonyms, column mappings, joins, SQL metric definitions and lineage — from schemas and query history, for expert certification and serving to text-to-SQL agents over MCP / REST (Postgres + pgvector; Ossie YAML import/export). ⚠️ **Defaults to NVIDIA-hosted models** (schemas, sampled values and query history leave the network), and only `openai/`-prefixed, `azure/`-prefixed or `aws/`-prefixed model ids use the generic OpenAI client — for data residency point every model role at a self-hosted NIM. **Structured sources only** — document / Markdown input is still an open feature request. Public since Nov 2026 (`v1.5.0` release Dec 2026) — still young, so track before adopting.
- **[OKF (Open Knowledge Format)](https://github.com/GoogleCloudPlatform/knowledge-catalog/tree/main/okf)** (`GoogleCloudPlatform` / Google Cloud) 🌍 👀 🟢 🏠 — Vendor-neutral open spec (v0.1) that packages curated enterprise knowledge — table schemas, metrics, join paths, docs — as plain **Markdown + YAML frontmatter** files agents can read, diff in Git, and ship as a tarball. Formalizes the "LLM wiki" / `AGENTS.md` / *metadata-as-code* pattern into a portable knowledge graph (markdown links = edges); separates knowledge *producers* from *consumers*. Apache-2.0; ships a BigQuery enrichment agent + a self-contained HTML graph visualizer + sample bundles. **New standard — track the direction before standardizing on it.**

## 11 · Evaluation / Observability / Guardrails / Governance

> **Adoption logic:** the CAIO's **shield.** Without this layer, everything above is unauditable and indefensible to the board.
> 引入逻辑：CAIO 的「盾」。没有这一层，前面所有引入都不可审计、不可向董事会交代。

**Evaluation**
- **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** (`EleutherAI`) 🌍 ⭐ 🟢 — The academic eval standard.
- **[OpenCompass](https://github.com/open-compass/opencompass)** (`open-compass`) 🇨🇳 ⭐ 🟢 — Comprehensive China-origin eval.
- **[promptfoo](https://github.com/promptfoo/promptfoo)** (`promptfoo`) 🌍 ⭐ 🟢 🏠 — Engineering-grade prompt/model eval & red-teaming.
- **[Ragas](https://github.com/vibrantlabsai/ragas)** (`vibrantlabsai`) 🌍 ⭐ 🟢 — RAG evaluation toolkit (faithfulness, answer relevancy, context metrics).
- **[DeepEval](https://github.com/confident-ai/deepeval)** (`confident-ai`) 🌍 ⭐ 🟢 — LLM evaluation / unit-testing framework with many built-in metrics; **now also absorbs DeepTeam's red-teaming** under `deepeval.red_team` (vulnerabilities, attacks, guardrails and YAML CLI) — standalone `deepteam` package is deprecated on **Jan 30, 2027**, so import from `deepeval` for new code.
- **[WorkBuddy Bench](https://github.com/Tencent/workbuddy-bench)** (`Tencent`) 🇨🇳 🧪 🔴 — 260-task agent benchmark (Code 80 / Web 70 / Office 50 / Security 60) that drops an agent CLI into a Docker sandbox and grades the result; the only real first-party GitHub artifact in Tencent's Buddy family — custom Tencent license explicitly excluding EU use, legal review mandatory.
- **[ServiceNow StarShell](https://github.com/ServiceNow/StarShell)** (`ServiceNow`) 🌍 👀 🟢 — Apache-2.0 source for the paper "Terminal Agents Suffice for Enterprise Automation" — a directly on-thesis first-party research codebase from ServiceNow's otherwise-closed AI Agents vendor.

**Observability / tracing**
- **[Langfuse](https://github.com/langfuse/langfuse)** (`langfuse`) 🌍 ⭐ 🟡 🏠 — Leading self-hostable LLM observability, eval and prompt management (`v4.x` line). **Open-core**: MIT outside `ee/` directories (`ee/` is commercially licensed), and copyright/ownership sits with **ClickHouse, which acquired Langfuse in Jan 2026** (vendor reaffirmed MIT core and self-hosting commitment).
- **[Phoenix](https://github.com/Arize-ai/phoenix)** (`Arize-ai`) 🌍 ⭐ 🟡 🏠 ⚠️ — Tracing & evaluation platform (active). **Elastic License 2.0 (ELv2)** — source-available, **not OSI open source**: internal self-hosting and modification are allowed, but you may **not offer it to third parties as a hosted/managed service** or circumvent license-key controls. Tag corrected from 🟢.
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** (`traceloop`) 🌍 🧪 🟢 — OpenTelemetry semantic conventions for LLMs.
- **[OpenInference](https://github.com/Arize-ai/openinference)** (`Arize-ai`) 🌍 ⭐ 🟢 🏠 — OpenTelemetry semantic conventions and instrumentation libraries for LLMs and agents (LangChain, LlamaIndex, DSPy, CrewAI, AutoGen); standardizes tracing payloads to prevent observability vendor lock-in.
- **[LangWatch](https://github.com/langwatch/langwatch)** (`langwatch`) 🌍 🧪 🟢 🏠 — Fully open-source (Apache-2.0) LLM evaluation + agent testing + tracing in one platform; OTel-style instrumentation, self-hostable.
- **[Keep](https://github.com/keephq/keep)** (`keephq`) 🌍 ⭐ 🟡 🏠 — Open-source alert-management / AIOps platform ("GitHub Actions for monitoring") with AI-driven alert correlation and enrichment across observability integrations; open-core — MIT core, separately licensed `ee/` tree.
- **[bk-lite](https://github.com/TencentBlueKing/bk-lite)** (`TencentBlueKing`) 🇨🇳 👀 🟡 🏠 — Lightweight AI-first IT-ops/AIOps platform from Tencent's BlueKing suite (ops-plane alert automation, *not* LLM quality eval). **Open-core**: main tree is MIT with a custom preamble, but `enterprise/` is a **git submodule pointing to `WeOps-Lab/WeOpsX-Enterprise` (enterprise edition — public GitHub API returns 404, i.e. closed/inaccessible)** — tag corrected to 🟡.

**Guardrails / safety**
> 🔗 Offensive LLM red-teaming scanners (`garak`, `PyRIT`, `AI-Infra-Guard`) are consolidated in [§12](#12--security-red-teaming--aiagent-defense) to keep one maturity/license tag per project.

- **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** (`NVIDIA-NeMo`) 🌍 ⭐ 🟢 🏠 — Conversational guardrails.
- **[gpt-oss-safeguard](https://huggingface.co/openai/gpt-oss-safeguard-20b)** (`openai` on HF) 🌍 🧪 🟢 🏠 — OpenAI's Apache-2.0 open-weight safety classification models (20B and 120B, 131K context): classify prompts/outputs against your own written safety policy at inference time, self-hostable on local GPUs — an open alternative to closed moderation endpoints.
- **[Llama Guard / PurpleLlama](https://github.com/meta-llama/PurpleLlama)** (`meta-llama`) 🌍 ⭐ 🟡 — Safety classification.
- **[Presidio](https://github.com/data-privacy-stack/presidio)** (`data-privacy-stack`, ex-`microsoft`) 🌍 ⭐ 🟢 🏠 ⚠️ — PII / PHI detection, redaction and anonymization; the gateway-side control for medical / financial data.
- **[Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)** (`microsoft`) 🌍 🧪 🟢 🏠 — First-party policy enforcement, zero-trust agent identity and execution sandboxing for autonomous agents, mapped to all 10 of the **OWASP Agentic Top 10** — governance scaffolding a CAIO can adopt directly.
- **[OpenAI Privacy Filter](https://huggingface.co/openai/privacy-filter)** (`openai` on HF) 🌍 🧪 🟢 🏠 — Apache-2.0 PII token-classification model (1.5B total / ~50M active params, 128K context, safetensors/ONNX/browser-friendly): single-pass contextual PII detection and masking that runs on a laptop or CPU/GPU node — pairs with Presidio's rule pipeline for high-volume gateway redaction.

> ⛔ **Guardrails AI — archived (reference only, untagged):** [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) was acquired by legal-AI company Harvey (announced Sept 9, 2026), retired hosted remote inference and Hub installs on Aug 25, 2026, and **archived the repo on Dec 30, 2026** with `guardrailsai.com` no longer resolving. Validators were moved to standalone PyPI packages with no upstream home. Do not adopt new; for output schema validation use Pydantic AI (§08), for policy rails NeMo Guardrails above. Also note `Keep` and `bk-lite` above are **IT AIOps / alert management**, not LLM output evaluation.

## 12 · Security, Red-Teaming & AI/Agent Defense

> **Adoption logic:** this section now covers **both directions of cybersecurity** a CAIO/CISO must fund:
> 1. **Security *for* AI (protect the stack):** model-weight & container provenance, pickle/skill/MCP supply-chain scanning, sandboxed agent execution, secrets kept outside model context, policy enforcement and agent runtime detection.
> 2. **Security *of* AI (red-team & validate):** jailbreak/prompt-injection/data-leak probes, guardrail efficacy and authorized vulnerability discovery in code and apps.
> 3. **AI *for* Cybersecurity (augment the SOC):** alert triage, SOAR workflows, threat-intel correlation, endpoint DFIR and vulnerability research — sitting on a SIEM/telemetry data plane you control.
> 4. **Classic security substrate & standards:** SAST/DAST/SCA/secrets/XDR and OWASP / NIST / MITRE / 等保 mapping.
> 引入逻辑：安全板块同时补齐两个方向 —— **守护 AI（Security for AI）**：模型权重与镜像供应链、Skill/MCP 投毒、沙箱与密钥隔离、Agent 运行时检测；**用 AI 做安全（AI for Cybersecurity）**：告警分诊、SOAR 自动化、威胁情报、终端取证与漏洞研究；并保留模型红队测试与传统安全底座。原则：扫描器可以上流水线，但自主攻防 Agent 必须有书面授权范围、隔离沙箱和出网白名单。

**Cybersecurity reference stacks · 网络安全起步组合**

| Job | Default OSS picks | Alternative / trade-off | Non-negotiable guardrail |
| --- | --- | --- | --- |
| **Model & image supply chain** | [safetensors](https://github.com/safetensors/safetensors) format + [cosign](https://github.com/sigstore/cosign) signing + [Trivy](#12--security-red-teaming--aiagent-defense) / [OSV-Scanner](#12--security-red-teaming--aiagent-defense) | ModelScan for legacy pickle files (slow upstream cadence) | Stage on connected host → scan & sign → pin `@sha256` → import to offline registry (§16) |
| **Skill & MCP admission gate** | [SkillSpector](#12--security-red-teaming--aiagent-defense) + [MCP Scanner](#12--security-red-teaming--aiagent-defense) (offline static/YARA) | [snyk/agent-scan](#12--security-red-teaming--aiagent-defense) (needs Snyk cloud token) | Internal allowlisted mirror only (SkillHub); scanners are bypassable — pin SHA-256 of every resource and nested package |
| **Agent containment & keys** | [nono](#12--security-red-teaming--aiagent-defense) on laptops/CLI + [agent-sandbox](#08--orchestration-frameworks--agents) on K8s + [OneCLI](#12--security-red-teaming--aiagent-defense) / Infisical vault | [NemoClaw](#12--security-red-teaming--aiagent-defense) for OpenShell path | Keys injected via proxy outside sandbox; egress default-deny; human approval on irreversible actions |
| **Runtime agent detection & policy** | [uber/ADR](#12--security-red-teaming--aiagent-defense) (discovery/telemetry/detection) + Agent Governance Toolkit (§11) | [AgentAegis](#12--security-red-teaming--aiagent-defense) (watch) | Remember ADR **does not open-source Prevention** — enforce blocks at gateway/sandbox, not in a detector-only dashboard |
| **SOC / SecOps augmentation** | [OpenSearch](#12--security-red-teaming--aiagent-defense) (log/SIEM plane) + [Vigil](#12--security-red-teaming--aiagent-defense) (HITL triage) + [MISP](#12--security-red-teaming--aiagent-defense) / [Sigma](#12--security-red-teaming--aiagent-defense) | [Tracecat](#12--security-red-teaming--aiagent-defense) (mature SOAR, AGPL + paid RBAC) or [AiSOC](#12--security-red-teaming--aiagent-defense) (watch) | AI proposes containment, human authorizes execution (NIST SP 800-61); log every prompt, tool call and verdict to WORM/append-only storage |

> 🔐 **The cyber-model access reality (new in 2026 Q4) — why pure API dependence fails in a SOC:** frontier labs now deliberately restrict offensive/cyber-adjacent reasoning:
> - **OpenAI [Daybreak](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access)** ([GPT-6.2 Cyber model card](https://developers.openai.com/api/docs/models/gpt-6.2-cyber)): **Daybreak Blue** (application-approved) gives reduced refusals on supported models for defensive triage, malware analysis, detection engineering and patch validation; **Daybreak Red** (invitation-only) is required for advanced vulnerability research and the dedicated **Cyber** models (`gpt-5.6-cyber`, `gpt-6-cyber`, `gpt-6.2-cyber`, each needing separate approval). OpenAI explicitly prohibits enabling Daybreak for customer-facing/downstream product traffic. [Request access](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access) early if your SOC uses OpenAI models.
> - **Anthropic** Opus/Sonnet 5.6 use cyber classifiers that can automatically reroute flagged requests to an older model; **Google** offers Helium for cyber only to approved **Fairwind Program** accounts (see §01 closed table); **MiniMax M4**'s public general weights are cyber-attenuated with a separate vetted **Cyber edition** ([official blog](https://www.minimax.io/blog/m4)).
> - **CAIO conclusion:** use approved vendor blue-team tiers for heavy hosted analysis when data-residency allows, **but also maintain a self-hosted open-weight model lane** inside your perimeter (fine-tuned/prompted on your runbooks via §02 + grounded by MISP/Sigma/Wazuh context) so incident response never stalls on a refusal classifier or closed beta approval. Benchmark cyber utility on authorized internal labs — vendor "cyber" branding is a policy tier as much as a capability tier.

**AI / model / skill / MCP supply-chain & admission security · 供应链与准入安全**
- **[safetensors](https://github.com/safetensors/safetensors)** (`safetensors`) 🌍 ⭐ 🟢 🏠 — Safe tensor serialization format (Apache-2.0) that avoids Python `pickle` arbitrary-code execution on model load. Make `safetensors`-only weights your default admission policy from §01/§17; inspect provenance before converting untrusted pickle checkpoints (conversion itself can execute code).
- **[cosign](https://github.com/sigstore/cosign)** (`sigstore`) 🌍 ⭐ 🟢 🏠 — Sign and verify container images, OCI-packaged model artifacts and release bundles against your internal key/KMS or CA; pair with immutable `@sha256` pinning and SBOM attestations in the §16 air-gap staging pipeline.
- **[SkillSpector](https://github.com/NVIDIA/SkillSpector)** (`NVIDIA`) 🌍 🧪 🟢 🏠 — NVIDIA skill-package security scanner (Apache-2.0, `v2.14` line, active Dec 2026): flags prompt injection, malicious patterns and supply-chain risks in `SKILL.md` bundles before installation. Use in skill-registry CI, not as your only defense (see OWASP AST08 below on scanner bypass).
- **[MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner)** (`cisco-ai-defense` / Cisco) 🌍 🧪 🟢 🏠 ⚠️ — Cisco's Apache-2.0 MCP security scanner (CLI/REST): static/YARA rules, behavioral source analysis, `pip-audit` dependency CVE checks, optional LLM analysis and MCP `2026-07-28` / legacy protocol negotiation. Supports **offline static scans of pre-generated JSON** for air-gapped CI. ⚠️ Cloud modes (Cisco AI Defense API, external LLM key, VirusTotal hash lookup) transmit metadata externally — disable them inside the perimeter.
- **[snyk/agent-scan](https://github.com/snyk/agent-scan)** (`snyk`) 🌍 🧪 🟢 ☁️ ⚠️ — Successor to Invariant Labs' `mcp-scan` (redirects here after Snyk acquired Invariant): Apache-2.0 CLI discovering installed agents, MCP servers and skills and flagging prompt injections and hidden malicious payloads. **Two catches:** normal scans require a **`SNYK_TOKEN` cloud account** (so it is not air-gapped despite the OSS license), and CLI output schema is explicitly experimental — also scanning stdio MCP configs **executes server commands** to read tool descriptions, so run untrusted scans inside a disposable VM/container (or pass `--dangerously-run-mcp-servers` only where justified, never blindly).
- **[ModelScan](https://github.com/protectai/modelscan)** (`protectai`) 🌍 🧪 🟢 🏠 ⚠️ — Scans legacy model serialization formats (pickle / H5 / SavedModel) for embedded malicious code. ⚠️ Not archived, but last default-branch commit was **Feb 2026** — maintenance has slowed; prefer `safetensors` prevention by default and `trailofbits/fickling` (LGPL-3.0, active pickle static analysis) as an additional forensic lens.

**Agent runtime sandbox, credentials & detection/response · 运行时隔离、密钥与检测响应**
- **[nono](https://github.com/nolabs-ai/nono)** (`nolabs-ai`) 🌍 🧪 🟢 🏠 — from the Sigstore builders: Apache-2.0 single-binary agent runtime security (`v0.84` line, pre-1.0 APIs stabilizing): unprivileged kernel-enforced tool sandboxes (file/network/command rules), **proxy-based credential injection keeping raw keys outside the agent sandbox**, domain/method-level HTTP policy, Sigstore verification of skills/hooks/instruction files, tamper-evident audit logs and atomic file rollback. Strong fit for coding CLI agents and CI on macOS/Linux/WSL2.
- **[uber/ADR](https://github.com/uber/ADR)** (`uber`) 🌍 🧪 🟢 🏠 — Apache-2.0 **Agentic AI Detection and Response**, run in production inside Uber with an MLSys 2026 paper (`sensor-v1.0.0` release): discovers unsanctioned AI apps, IDE extensions, local runtimes and MCP servers on employee endpoints; `ADR Sensor` normalizes session traces across 7+ coding agents; `ADR-Bench` (300+ tasks, 134 MCP servers) + dual-agent detector benchmark threat detection. ⚠️ **Open-source release omits Prevention and the ADR Explorer hardening engine** — use it for visibility, benchmarking and detection, and enforce blocks elsewhere.
- **[Infisical](https://github.com/Infisical/infisical)** (`Infisical`) 🌍 ⭐ 🟡 🏠 — Enterprise secrets, certificates and access management with an agent-vault domain (active `v0.167` line). Open-core: MIT outside `ee/` directories, which are separately licensed (hence the conditional license tag). Centralize model API keys, MCP OAuth secrets and service credentials instead of scattering `.env` files into agent workspaces.
- **[OneCLI](https://github.com/onecli/onecli)** (`onecli`) 🌍 🧪 🟢 🏠 — Pure Apache-2.0 open-source vault for AI-agent credentials (`v3.6` line, active Dec 2026): stores keys outside agent prompts/files and brokers access for tools. Lightweight permissive alternative when you do not need a full Infisical/Vault platform.
- **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** (`NVIDIA`) 🌍 🧪 🟢 🏠 — NVIDIA agent execution stack (`v0.1` releases in Dec 2026 — still early): runs agents inside NVIDIA OpenShell with managed inference; vendor-backed containment option to evaluate alongside OpenSandbox / `agent-sandbox` / nono.
- **[AgentAegis](https://github.com/antgroup/agent-aegis)** (`antgroup` / Ant + Tsinghua) 🇨🇳 👀 🟢 🏠 — Runtime protection concept for agents: prompt-injection / intent-tampering detection, permission gating on sensitive ops, audit and resource circuit breakers. ⚠️ Last main commits June 2026 — watch only, not production standard.

**AI / LLM red-teaming & authorized offensive testing · 红队测试与授权攻防**
- **[garak](https://github.com/NVIDIA/garak)** (`NVIDIA`) 🌍 ⭐ 🟢 🏠 — De-facto open LLM vulnerability scanner (Apache-2.0, `v0.18.0` Dec 2026): jailbreak, prompt-injection, data-leak and toxicity probes; promote to standard pre-release model/adapter gate. Canonical entry here (removed duplicate from §11).
- **[PyRIT](https://github.com/microsoft/PyRIT)** (`microsoft`) 🌍 🧪 🟢 🏠 — Microsoft's MIT Python risk-identification toolkit (`v1.3.0` Dec 31, 2026 — actively maintained again after earlier slow cadence) for automated, multi-turn generative-AI red-teaming campaigns; scriptable in Python rather than a turnkey SaaS.
- **[Giskard](https://github.com/Giskard-AI/giskard-oss)** (`Giskard-AI`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 open-source eval + vulnerability scan for LLM agents and ML models (hallucination, injection, bias, robustness); wires red-teaming into CI/CD gates.
- **[Strix](https://github.com/usestrix/strix)** (`usestrix`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 multi-agent AI penetration-testing tool (`v1.8.1` Dec 2026) that finds and validates application vulnerabilities. ⚠️ **Strictly scope to owned/written-authorized targets**: run in an isolated network namespace with explicit target allowlists and no lateral access to corporate production networks.
- **[Shannon](https://github.com/KeygraphHQ/shannon)** (`KeygraphHQ`) 🌍 🧪 🔴 🏠 — White-box web application & API pentesting agent combining source-code analysis with exploit validation (actively maintained). **AGPL-3.0** (legal review for redistribution/SaaS) — permissive-license counterpart to Strix at a glance, heavier copyleft obligations; same authorization discipline applies.
- **[AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard)** (`Tencent`) 🇨🇳 🧪 🟢 🏠 — Tencent red-teaming platform (`v4.6` line, active Dec 2026) scanning agents, skills, MCP servers and AI infra plus jailbreak evaluation — good China-origin counterpart to garak/PyRIT with strong MCP/AI-infra focus.
- **[defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness)** (`anthropics`) 🌍 🧪 🟢 🏠 — Anthropic's defensive security skills (threat modeling, scanning, triage and patching) plus an autonomous scanning harness (LICENSE file is Apache-2.0 despite GitHub `NOASSERTION` detector label). Pin a commit before internal CI use.
- **[codex-security](https://github.com/openai/codex-security)** (`openai`) 🌍 🧪 🟢 🏠 — OpenAI's Apache-2.0 CLI and TypeScript SDK for finding, validating and fixing code vulnerabilities (`action-v0.17` line, active Dec 2026); check model backend routing (OpenAI-hosted by default unless configured otherwise — not air-gapped out of the box).

> 🔗 Also in [§11](#11--evaluation--observability--guardrails--governance): **promptfoo** (CI red-team assertions), **DeepEval** (`deepeval.red_team` — replaces standalone DeepTeam, which deprecates Jan 30, 2027), **NeMo Guardrails**, **PurpleLlama** (Llama Guard / Prompt Guard), **Presidio** and **OpenAI Privacy Filter** (PII redaction at the gateway). Archived [LLM Guard](https://github.com/protectai/llm-guard) (read-only July 2026, unmaintained models — untagged reference only) should **not** be adopted new; combine gateway input/output policies (NeMo/OPA), PII models above and `garak`/`PyRIT` pre-release testing instead.

**AI for Cybersecurity — SOC triage, SOAR, threat intel & DFIR · AI 赋能安全运营、编排、情报与取证**
- **[OpenSearch](https://github.com/opensearch-project/OpenSearch)** (`opensearch-project`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 distributed search and analytics engine — the open **log/telemetry and SIEM data plane** AI SOC agents should query (read-only service accounts) instead of raw log files; pair with the Apache-2.0 [`security-analytics`](https://github.com/opensearch-project/security-analytics) plugin for threat detection and rule execution.
- **[Vigil](https://github.com/Vigil-SOC/vigil)** (`Vigil-SOC`) 🌍 🧪 🟢 🏠 — Apache-2.0 **human-on-the-loop agentic SOC** (created Mar 2026, `v1.4.1` Dec 18; vendor calls it GA, we tag Pilot until independently proven): specialist agents over MCP, plain-Markdown workflows, response actions always proposed as approval requests for a human, and an append-only decision ledger so later runs recall prior verdicts. Works with local Ollama models; **not a SIEM/log store** — feed findings from OpenSearch/Wazuh over MCP.
- **[Tracecat](https://github.com/TracecatHQ/tracecat)** (`TracecatHQ`) 🌍 🧪 🔴 🏠 — Agentic **SOAR + case management + workflow builder** (`1.7` line, active Dec 2026) with 100+ response workflows mapped to MITRE D3FEND, MCP tools and `nsjail` sandboxing; ships documented **air-gapped Kubernetes** and self-hosted Docker deployment. **AGPL-3.0**, and README lists fine-grained **RBAC/ABAC, OAuth scopes and Git-based workspace sync under Enterprise Edition** — confirm free-core authorization fits your audit model before regulated rollout.
- **[AiSOC](https://github.com/beenuar/AiSOC)** (`beenuar`) 🌍 👀 🔴 🏠 — Fast-growing integrated self-hosted AI SOC (`v25.x` releases — very high version velocity for a project created May 2026): telemetry normalization, rule correlation, AI-agent investigation with recorded prompts/tool calls and human approval before external response actions. **AGPL-3.0**; tag Watch despite star count because the project is young — benchmark false-positive/correlation quality in a lab before trusting its rule-pack claims.
- **[MISP](https://github.com/MISP/MISP)** (`MISP`) 🌍 ⭐ 🔴 🏠 — Standard open-source threat-intelligence platform for collecting, correlating and sharing IoCs, campaigns and threat events via structured feeds/API — the clean external-knowledge grounding layer for SOC LLM triage so models aren't reasoning from stale parametric memory. **AGPL-3.0** (internal SOC use is fine; review SaaS redistribution).
- **[Velociraptor](https://github.com/Velocidex/velociraptor)** (`Velocidex`) 🌍 ⭐ 🔴 🏠 — Endpoint digital forensics and incident response (DFIR) at scale using VQL artifacts: hunt fleets, collect volatile memory/process/timeline evidence and expose structured results to incident-response runbooks. **AGPL-3.0** verified LICENSE (tag 🔴); agents should invoke read-only hunts and leave containment actions to human approval.
- **[Sigma](https://github.com/SigmaHQ/sigma)** (`SigmaHQ`) 🌍 ⭐ 🟡 🏠 ⚠️ — Canonical vendor-neutral SIEM **detection rule corpus** and specification: specification and logo are public domain, but repository **rules are under Detection Rule License (DRL) 1.1** (not an OSI license — commercial SIEM/product bundling and redistribution have conditions). Great as ground-truth detection logic for security agents to query and translate.

> ⛔ **Excluded / retired security names to know:** TheHive's open repo (`TheHive-Project/TheHive`) is archived (Jul 2025) and discontinued — don't adopt it new; use Tracecat for open-core SOAR/cases or your existing ITSM. LLM Guard and Guardrails AI are archived as noted above.

**Agent-operated security skill libraries · 由 Agent 调用的安全技能库**
- **[Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** (`mukul975`) 🌍 ⭐ 🟢 🏠 — Large English-first community pack: **817 agent skills across 29 security domains**, each an agentskills.io-standard `SKILL.md` folder with a `validate-skill.py` gate, cross-mapped to MITRE ATT&CK / ATLAS / D3FEND, NIST CSF 2.0 / AI RMF and MITRE F3; installable plugin for major coding-agent harnesses. Apache-2.0, very active (`v1.3.0` tag, main commits Dec 2026). *Community project named for the format, not an official Anthropic release.* Vendor a pinned subset internally — do not load all 817 into one context.
- **[CyberSecurity-Skills](https://github.com/Hi-FullHouse/CyberSecurity-Skills)** (`Hi-FullHouse`) 🇨🇳 🧪 🟢 🏠 ⚠️ — Chinese-first AI-operated security knowledge base: **39 modules / 195 skills** as `SKILL.md`-style files spanning offense and defense, with `agent-manifest.json`, `index.json` and `skill_query.py` CLI, mapped to PTES, OWASP WSTG, NIST SP 800-115/61, MITRE ATT&CK/ATLAS, CIS and 等保 2.0. MIT — vendor offline. ⚠️ Last default-branch commit was **May 2026**: treat it as structured fundamentals/playbook prose, not live vulnerability intelligence, and have an engineer verify commands against current tool versions before execution. (Offensive modules require strict scope allowlists.)

**Enterprise security substrate the AI stack rides on · AI 栈所依赖的传统安全底座**
- **[Trivy](https://github.com/aquasecurity/trivy)** (`aquasecurity`) 🌍 ⭐ 🟢 🏠 — All-in-one scanner: container images, IaC, filesystems, SBOM, secrets — scan every base/inference/sandbox image before it hits your GPU cluster (`v0.77` line, Dec 2026).
- **[Wazuh](https://github.com/wazuh/wazuh)** (`wazuh`) 🌍 ⭐ 🔴 🏠 — Open-source unified **XDR + SIEM** (`v5.0.0` Dec 15, 2026) for log analysis, threat detection and compliance — the self-hosted SOC backbone for an AI platform. ⚠️ License updated: **the Wazuh engine (`src/engine/`) is now AGPLv3-or-later**, while the rest is GPLv2 / AGPLv3 dual-licensed (verified in LICENSE) — tag 🔴, legal review before redistribution/SaaS. Security agents should query Wazuh over read-only APIs and write incidents only via approved SOAR paths.
- **[Falco](https://github.com/falcosecurity/falco)** (`falcosecurity`) 🌍 ⭐ 🟢 🏠 — CNCF runtime security: kernel-level anomaly detection in K8s pods — catches a compromised agent or model server spawning shells or touching unexpected mounts at runtime (`0.45` line).
- **[Semgrep](https://github.com/semgrep/semgrep)** (`semgrep`) 🌍 ⭐ 🟡 🏠 — Fast multi-language **SAST** for AI-app, tool and MCP-server code. LGPL-2.1 core (check linking/embedding terms); rulesets have their own terms — verify for commercial CI redistribution.
- **[Gitleaks](https://github.com/gitleaks/gitleaks)** (`gitleaks`) 🌍 ⭐ 🟢 🏠 — Secret scanner for Git repos and CI — stop model API keys, gateway tokens and cloud creds leaking into agent-generated commits (main commits active through Oct 2026).
- **[Nuclei](https://github.com/projectdiscovery/nuclei)** (`projectdiscovery`) 🌍 ⭐ 🟢 🏠 — Template-driven vulnerability scanner for exposed services and endpoints — verify no unauthenticated model-serving/MCP management ports are reachable after deployment.
- **[OWASP ZAP](https://github.com/zaproxy/zaproxy)** (`zaproxy`) 🌍 ⭐ 🟢 🏠 — De-facto open **DAST** web-app scanner for the HTTP/chat/agent surfaces your AI apps expose.
- **[OSV-Scanner](https://github.com/google/osv-scanner)** (`google`) 🌍 ⭐ 🟢 🏠 — Dependency vulnerability scanner over the OSV database — Python/JS supply-chain check for agent harnesses and MCP tool dependencies (`v2.8` line).

**Standards & frameworks · 标准与框架 (references, no license tag)**
- **[OWASP Top 10 for LLM Applications & GenAI Security](https://genai.owasp.org/)** — *OWASP.* Canonical risk taxonomy for LLM/GenAI apps plus the Agentic Security initiative; the checklist §11–§12 map to.
- **[OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)** — *OWASP, 2025.* Agentic counterpart to the LLM Top 10 — baseline checklist for systems that plan, call tools and hold memory.
- **[OWASP Agentic Skills Top 10](https://github.com/OWASP/www-project-agentic-skills-top-10)** — *OWASP (active through Dec 2026).* Directly addresses 2026's skill-marketplace incidents: `AST02` supply-chain/provenance gaps (malicious skills inheriting agent credentials, dependency confusion, typosquatted nested packages, repo config/hook hijacking) and `AST08` scanner evasion — read alongside `AST01`. Its mitigations (internal allowlisted registries, pinned hashes, signed bundles, treating `.claude/settings.json` hooks as executable code) are why this list prefers a curated mirror over raw marketplace installs.
- **[OWASP MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)** — *OWASP Cheat Sheet Series.* Concrete threat/mitigation reference for MCP token passthrough, confused deputy, session hijacking and server compromise — hand to engineers building §09 gateways.
- **[OWASP AI Security Solutions Landscape for Agentic AI](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-agentic-ai-q2-2026/)** — *OWASP, 2026.* Quarterly map of agent-security tooling across the lifecycle — procurement companion next to the Top 10.
- **[MITRE ATLAS](https://atlas.mitre.org/)** + **[MITRE D3FEND](https://d3fend.mitre.org/)** — *MITRE.* Adversarial threat matrix for AI systems paired with the defensive countermeasure knowledge graph — use ATLAS for red-team coverage and D3FEND to verify controls exist, not just detections.
- **[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)** + **[NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)** — *NIST.* `Govern / Map / Measure / Manage` for board-defensible AI risk plus `Govern / Identify / Protect / Detect / Respond / Recover` for the CISO program — align CAIO and CISO reporting on one control vocabulary.
- **[NIST COSAiS](https://csrc.nist.gov/projects/cosais)** — *NIST.* Control Overlays for Securing AI Systems (SP 800-53 overlays for single- and multi-agent AI) — track emerging audit baselines.
- **[Agent Skills standard (agentskills.io)](https://agentskills.io/)** — *Open spec.* Cross-vendor `SKILL.md` packaging convention both security skill libraries build on — pair format portability with internal provenance/signing controls above.
- **[EU AI Act — official framework page](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)** — *European Commission.* Obligations timeline (verify current Digital-Omnibus status with counsel).
- **[《智能体规范应用与创新发展实施意见》 (China's AI-agent regulation)](https://www.cac.gov.cn/2026-05/08/c_1779979789472520.htm)** — *CAC · NDRC · MIIT, 2026.* National AI-agent regulatory framework (19 application scenarios and tiered oversight for sensitive sectors) — mandatory reading for China deployments.

## 13 · Autonomous Research & Scientific Discovery

> **Adoption logic:** the "research accelerator" for R&D / medical affairs. Mostly 👀 **Watch** for now — mind the non-standard licenses and reproducibility.
> 引入逻辑：研发/医学事务的「研究加速器」，当前多为观察期。

- **[AI Scientist / v2](https://github.com/SakanaAI/AI-Scientist)** (`SakanaAI`) 🌍 👀 🔴 — Pioneering end-to-end autonomous research. ⚠️ **Non-standard license (RAIL-derived, with a mandatory-disclosure clause) — legal review mandatory before any enterprise use.**
- **[AI-Researcher](https://github.com/HKUDS/AI-Researcher)** (`HKUDS`) 🌍 👀 🟢 — HKU Data Intelligence Lab; autonomous research innovation.
- **[open-ai-co-scientist](https://github.com/llnl/open-ai-co-scientist)** (`llnl`) 🌍 👀 🟢 — Open reproduction of Google's AI co-scientist multi-agent system.
- **[GPT-Researcher](https://github.com/assafelovic/gpt-researcher)** (`assafelovic`) 🌍 🧪 🟢 🏠 — Autonomous deep-research agent.
- **[Arbor](https://github.com/RUC-NLPIR/Arbor)** (`RUC-NLPIR` / Renmin Univ.) 🇨🇳 👀 🟢 🏠 — Generalist autonomous research agent that runs experiments and iteratively self-optimizes; academic, early-stage — track before adopting.
- **[Tongyi DeepResearch](https://github.com/Alibaba-NLP/DeepResearch)** (`Alibaba-NLP`) 🇨🇳 👀 🟢 🏠 — Open deep-research agent **model** (30B-A3B) plus training pipeline. ⚠️ Last main commit **Feb 2026** and no tagged releases: the model generation has aged and active maintenance slowed — benchmark against newer open models (and DeerFlow v2 orchestration) before adopting.
- **[autoresearch](https://github.com/karpathy/autoresearch)** (`karpathy`) 🌍 👀 🔴 — Agents autonomously running research experiments on nanochat training; the most-starred reference point for agentic research loops. ⚠️ **No license (all rights reserved) and dormant since March — reference only, cannot be adopted.**
- **[DeerFlow](#08--orchestration-frameworks--agents)** (see §08) 🇨🇳 — Deep-research orchestration, self-hostable.

## 14 · Vibe Coding — Enterprise R&D Enablement

> **Adoption logic:** the highest-ROI internal rollout — AI that makes your *own* engineers faster. Prefer **self-hostable / BYO-model** agents you can point at an internal endpoint (vLLM / Ollama / gateway), with a transparent, auditable action loop. Closed clients (Claude Code, Cursor, Copilot) are **not OSS entries** — closed field notes are separated below with no license tags.
> 引入逻辑：对内提效 ROI 最高的一层。优先可自托管 / 自带模型、动作可审计的开源 Agent；2026 年中「自托管 Copilot」赛道发生集中关停（Tabby 归档、Continue 被 Cursor 收购停更、Roo Code 关停），旧清单里的三大默认已全部失效，下面按 2027-01 实际维护状态重排。
>
> ⚠️ Client license & supply chain: an open terminal client (Codex / Gemini CLI) is not air-gapped by default if its model calls a hosted API. Also check GitHub `archived:false` with skepticism — Continue's README declares it unmaintained/read-only even though its API `archived` flag is false. Pin commits/forks before org-wide rollout.

**Active IDE agents & editors (BYO local / internal model friendly)**
- **[Cline](https://github.com/cline/cline)** (`cline`) 🌍 ⭐ 🟢 🏠 — Leading in-editor autonomous agent (`v4.1` line, Apache-2.0, active): plan/act, MCP, terminal and CLI/headless modes; runs against internal/self-hosted OpenAI-compatible endpoints and supports explicit per-action approval — safe default VS Code/JetBrains choice.
- **[Kilo Code](https://github.com/Kilo-Org/kilocode)** (`Kilo-Org`) 🌍 ⭐ 🟢 🏠 — All-in-one agentic IDE extension (Roo/Cline lineage, MIT, active through Dec 2026); the largest actively maintained migration target for Roo-Code users — pin an approved version for teams.
- **[Zed](https://github.com/zed-industries/zed)** (`zed-industries`) 🌍 ⭐ 🔴 🏠 — Fast open-source code editor (`v1.33` line, active) with native agent panel and verified local-model support (llama.cpp, Ollama, LM Studio, local OpenAI-compatible servers, and self-hosted edit prediction per [Zed's local-model doc](https://zed.dev/docs/ai/use-a-local-model)). **License**: Zed editor code is **GPL-3.0** (`LICENSE-GPL`) with Apache-2.0 components (`LICENSE-APACHE`) — fine for internal developer use, legal review before distributing a modified binary.
- **[Void](https://github.com/voideditor/void)** (`voideditor`) 🌍 🧪 🟢 🏠 ⚠️ — MIT VS Code-derived open AI IDE with agent workflows, review bots and local model hosting (frequent releases, `v0.2.x` line). ⚠️ Markets real-time team chat/memory sync — verify which sync backend holds your code/chat data and self-host or disable sync in regulated estates; still pre-1.0 versioning.
- **[Zoo Code](https://github.com/Zoo-Code-Org/Zoo-Code)** (`Zoo-Code-Org`) 🌍 🧪 🟢 🏠 — Community Apache-2.0 fork explicitly recommended in Roo Code's official shutdown notice; carries the Roo extension model forward with active commits (Dec 2026). Smaller than Kilo Code/Cline — good option for teams wanting a community-owned fork, pilot first.

> ⛔ **Sunset / archived IDE assistants — do not adopt new (untagged reference):**
> - [Tabby](https://github.com/TabbyML/tabby) — archived (Dec 2026; final stable `v0.32.0` from Jan 2026, open-core Apache-2.0 + `ee/`). Vendor's newer [Pochi](https://github.com/TabbyML/pochi) is a small agent extension, not a drop-in self-hosted completion server replacement.
> - [Continue](https://github.com/continuedev/continue) — acquired by **Cursor** (~June 16, 2026); pushed a final `2.0.0` release (June 19, removed telemetry/auth) and its README now states the repo is **no longer actively maintained / read-only for all users** despite `archived:false` in the API.
> - [Roo Code](https://github.com/RooCodeInc/Roo-Code) — extension shut down and repo archived on **May 15, 2026**; upstream notice recommends Zoo Code or Cline (and Kilo Code above is the larger active alternative).

**Terminal / CLI coding agents**
- **[OpenCode](https://github.com/anomalyco/opencode)** (`anomalyco`) 🌍 ⭐ 🟢 🏠 — Model-agnostic terminal coding agent (`v2.7.0` Dec 29, 2026, MIT, >200k stars); works cleanly against OpenAI-compatible internal endpoints — top vendor-neutral CLI default.
- **[pi](https://github.com/earendil-works/pi)** (`earendil-works`) 🌍 ⭐ 🟢 🏠 — TypeScript agent toolkit bundling unified LLM API, agent loop, TUI and coding CLI (`v1.12` line, MIT); highly embeddable when you want to own the harness inside internal tooling.
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** (`QwenLM`) 🇨🇳 ⭐ 🟢 🏠 — Apache-2.0 terminal agent tuned for the Qwen-Coder family — cleanest fully on-prem, open-weight coding stack paired with vLLM/SGLang on internal GPUs.
- **[Goose](https://github.com/aaif-goose/goose)** (`aaif-goose` / Block → AAIF) 🌍 ⭐ 🟢 🏠 — Block-origin local-first agent (`v1.64` line, Apache-2.0) now under Linux Foundation AAIF governance; MCP-based extension model for internal tooling and local models.
- **[Codex CLI](https://github.com/openai/codex)** (`openai`) 🌍 ⭐ 🟢 — OpenAI's Apache-2.0 terminal agent (Rust `rust-v0.180` line): scriptable, strong harness, but defaults to OpenAI-hosted models (not air-gapped unless pointed at compatible local endpoints you validate yourself).
- **[Gemini CLI](https://github.com/google-gemini/gemini-cli)** (`google-gemini`) 🌍 ⭐ 🟢 — Google's Apache-2.0 terminal agent (`v0.74` line) and a popular fork base; open client, hosted Gemini by default — apply corporate data-loss policy before login.
- **[Mistral Vibe](https://github.com/mistralai/mistral-vibe)** (`mistralai`) 🌍 🧪 🟢 🏠 — Apache-2.0 CLI coding agent from Mistral (`v3.2` line, active Dec 2026) — EU-vendor first-party option relevant under EU sovereignty requirements.
- **[Grok Build](https://github.com/xai-org/grok-build)** (`xai-org`) 🌍 👀 🟢 — xAI's open coding-agent harness/TUI (Rust); open client with hosted Grok models by default and no tagged releases yet — track rather than standardize.
- **[DeepSeek Harness (dsh)](https://github.com/deepseek-ai/deepseek-harness)** (`deepseek-ai`) 🇨🇳 👀 🟢 🏠 — DeepSeek's `everything-is-a-plugin` agent harness (Cordis-based, CLI + local web UI, MIT, massive community traction in late 2026) — README still explicitly warns **developer preview with compatibility-breaking changes** and zero tagged releases; pilot only.

> ⚠️ **Low-activity watch (untagged):** [Aider](https://github.com/Aider-AI/aider) — last stable release `v0.86.0` (Aug 2025) and last default-branch commit May 22, 2026. Still fine for individuals with pinned installs, but no longer a default new-rollout recommendation over actively released OpenCode / Qwen Code / pi above.

**Autonomous SWE & the agent-harness layer**
- **[SWE-agent](https://github.com/SWE-agent/SWE-agent)** (`SWE-agent` / Princeton) 🌍 🧪 🟢 🏠 — Reference "GitHub issue → patch" agent that runs in your own sandbox (SWE-ReX); main commits through July 2026 — base for internal issue-automation experiments rather than unsupervised merge.
- **[Superpowers](https://github.com/obra/superpowers)** (`obra`) 🌍 ⭐ 🟢 — Curated MIT skills and software-engineering methodology layer for coding agents (huge community adoption, `v7.1` release Dec 2026); vendor it internally and **pin a commit/tag** before standardizing behavior org-wide.
- **[mattpocock/skills](https://github.com/mattpocock/skills)** (`mattpocock`) 🌍 🧪 🟢 — Popular 2026 breakout MIT collection of engineering skills from Matt Pocock's `.agents` setup (`v1.3` line, active Dec 2026). Like all skill packs, read the instructions and scripts before distribution and pin a commit — skills steer agent behavior with your repo permissions.
- **[open-code-review](https://github.com/alibaba/open-code-review)** (`alibaba`) 🇨🇳 ⭐ 🟢 🏠 — Hybrid deterministic-pipeline + LLM-agent code review (`v1.15` line active Dec 2026, Apache-2.0); strong production guardrail for AI-generated code entering enterprise repos.

> 📌 **Closed client reference (not open source — no adoption tags):**
> - [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent (`LICENSE.md`: *"© Anthropic PBC. All rights reserved"*, governed by [Commercial / Consumer Terms](https://code.claude.com/docs/en/legal-and-compliance)). Previously tagged `🟢` here by mistake — corrected. Embedding or running it inside your hosted products/sandboxes requires Commercial Terms, an unmodified binary and end-user-held credentials (no reselling or intermediating usage). Great proprietary reference for harness UX, and MIT **Claude Agent SDK** (§08) is the legitimate open-source building block for custom Anthropic-model agents.

**Practices & playbooks (企业实践 — field reports, not tools)**
- **[Equipping Agents for the Real World with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)** — *Anthropic Engineering, 2025.* The practice behind Skills: package team know-how as composable `SKILL.md` folders (instructions + scripts + resources) loaded on demand; capture real-world failures in a growing "gotchas" list.
- **[How Anthropic Teams Use Claude Code](https://www.anthropic.com/news/how-anthropic-teams-use-claude-code)** — *Anthropic, 2025.* Field report across data science, security, design, growth and legal on wiring coding agents into daily work (applies as workflow patterns even if you run open harnesses below).
- **[The Complete Guide to Building Skills for Claude (PDF)](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf)** — *Anthropic, 2025.* Skill authoring reference: lean `SKILL.md`, progressive disclosure, deterministic scripts for deterministic work, one job per skill, validation scripts.
- **[Agentic Engineering Patterns](https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/)** — *Simon Willison, 2026.* Community practice handbook: red/green TDD and verification loops — what separates engineering from unverified vibe coding.
- **[Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)** — *Anthropic Engineering, 2026.* Decouple the brain from the hands: virtualize harness vs sandboxes/sessions/tools behind stable interfaces so agent systems survive model upgrades.
- **[How We Contain Claude](https://www.anthropic.com/engineering/how-we-contain-claude)** — *Anthropic Engineering, 2026.* Layered containment (gVisor, OS sandboxes, VMs, egress controls) with disclosed vulnerability lessons — hand this to your CISO; pair with §12 nono / agent-sandbox.
- **[2026 Agentic Coding Trends Report](https://resources.anthropic.com/2026-agentic-coding-trends-report)** — *Anthropic, 2026.* The **delegation gap**: AI touches a large share of work but is fully delegable for only a small fraction — keep human review on high-blast-radius changes.
- **[State of Harness 2026](https://www.harness-hub.org/reports/2026)** — *Harness Hub, Dec 2026.* Year-end synthesis worth reading critically (methodology mixes public benchmarks and market estimates): harness choice changes task cost by up to 2.4× at fixed model, power concentrated into a few lab harnesses, while neutral-governance MCP / AGENTS.md and open harnesses (Pi, OpenCode) became the enterprise hedge — supporting this list's "keep two harnesses, one open, sandbox everything" rule.
- **[How Agents Are Transforming Work](https://openai.com/index/how-agents-are-transforming-work/)** — *OpenAI, 2026.* Quantified agent-native work inside a frontier lab: heavy coding-agent usage spreading to non-developers — useful rollout benchmark for internal adoption targets.

## 15 · Internal Knowledge Base — Research, Docs & Web Collection

> **Adoption logic:** turn scattered company knowledge — docs, wikis, PDFs, the open web — into an AI-queryable base. Three jobs: a **self-hosted KB / enterprise-search** front, **research & literature** tooling, and **web collection** to feed it. Parsing/connector quality and data-residency decide success. Sits on §10 (RAG engines, vector DBs, parsers) and the §10 OKF knowledge format.
> 引入逻辑：把散落的文档 / wiki / PDF / 公开网页变成可被 AI 检索的知识库 —— 自托管检索前台 + 科研文献工具 + 网页采集。
>
> ⚠️ Many strong picks here are copyleft (AGPL / GPL) or open-core — fine for internal self-host, but **legal review before SaaS redistribution.**

**Knowledge-base & enterprise-search apps (self-hosted)**
- **[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm)** (`Mintplex-Labs`) 🌍 ⭐ 🟢 🏠 — Local-first, all-in-one RAG workspace: doc connectors, agents and per-workspace access control; air-gap-friendly, clean MIT.
- **[Onyx](https://github.com/onyx-dot-app/onyx)** (`onyx-dot-app`, ex-Danswer) 🌍 ⭐ 🟡 🏠 — Enterprise search/chat over 40+ connectors (Slack / Drive / Confluence) with RBAC and document-level permissions; the open "Glean" alternative. Open-core — MIT core, proprietary `ee/`.
- **[MaxKB](https://github.com/1Panel-dev/MaxKB)** (`1Panel-dev`) 🇨🇳 ⭐ 🔴 🏠 — Turnkey enterprise KB + agent platform with a workflow builder; a top on-prem chatbot choice in China. **GPL-3.0 — legal review for redistribution.**
- **[Khoj](https://github.com/khoj-ai/khoj)** (`khoj-ai`) 🌍 ⭐ 🔴 🏠 — Self-hostable "second brain" search over docs + web with custom agents and scheduled automations. **AGPL-3.0 — network-copyleft.**
- **[DocsGPT](https://github.com/arc53/DocsGPT)** (`arc53`) 🌍 🧪 🟢 🏠 — Private doc-Q&A and enterprise-search platform with agents and API connectivity; clean MIT.
- **[WeKnora](https://github.com/Tencent/WeKnora)** (`Tencent`) 🇨🇳 ⭐ 🟢 🏠 — LLM knowledge platform: RAG Q&A + ReAct agent + self-maintaining wiki, auto-sync from Feishu / Notion / Yuque; powers the WeChat dialog open platform — high fit for WeCom/Feishu-stack enterprises. MIT (with listed third-party components).

**Scientific research, documents & literature**
- **[PaperQA2](https://github.com/Future-House/paper-qa)** (`Future-House`) 🌍 ⭐ 🟢 🏠 — High-accuracy RAG that answers questions over scientific PDFs with grounded inline citations; the literature-Q&A reference.
- **[Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)** (`paperless-ngx`) 🌍 ⭐ 🔴 🏠 — Self-hosted document management with OCR, tagging and full-text archive; the standard for internal doc archival. **GPL-3.0.**
- **[STORM](https://github.com/stanford-oval/storm)** (`stanford-oval`) 🌍 🧪 🟢 🏠 — Generates cited, Wikipedia-style research reports from a topic; useful for internal literature synthesis.
- **[Zotero](https://github.com/zotero/zotero)** (`zotero`) 🌍 ⭐ 🔴 🏠 — The de-facto open reference/literature manager for collecting, annotating and citing sources; anchors a research KB. **AGPL-3.0.**

**Document & content authoring (AI writing tools)**
- **[OfficeCLI](https://github.com/iOfficeAI/OfficeCLI)** (`iOfficeAI`) 🌍 🧪 🟢 🏠 — Single-binary CLI that lets agents read, edit and render Word, Excel and PowerPoint files without an Office installation, including HTML/PNG rendering for visual verification of generated documents.
- **[OpenWiki](https://github.com/langchain-ai/openwiki)** (`langchain-ai`) 🌍 🧪 🟢 🏠 — CLI that writes and continuously maintains agent-facing documentation for a codebase — keeps the internal "LLM wiki" current instead of hand-curating it; pairs with §10's OKF knowledge format.

**Web collection — crawlers & scrapers (corpus ingestion)**
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** (`firecrawl`) 🌍 ⭐ 🔴 🏠 — Turn whole sites into clean, LLM-ready markdown; the dominant ingestion tool. **AGPL-3.0 — flag before SaaS use.**
- **[Scrapy](https://github.com/scrapy/scrapy)** (`scrapy`) 🌍 ⭐ 🟢 🏠 — The battle-tested production crawling framework; clean BSD-3, air-gappable.
- **[Crawlee](https://github.com/apify/crawlee)** (`apify`) 🌍 ⭐ 🟢 🏠 — Reliable Node.js (and Python twin) crawler with proxy rotation; explicitly outputs LLM / RAG-ready data.
- **[Trafilatura](https://github.com/adbar/trafilatura)** (`adbar`) 🌍 ⭐ 🟢 🏠 — Precise main-content + metadata extraction to clean Markdown / JSON; the gold standard for corpus cleaning.
- **[Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai)** (`ScrapeGraphAI`) 🌍 ⭐ 🟢 🏠 — LLM-driven scraping: turn prompts + URLs into structured extraction pipelines; clean MIT.
- **[Crawlab](https://github.com/crawlab-team/crawlab)** (`crawlab-team`) 🇨🇳 🧪 🟢 🏠 — Distributed crawler-management platform to run and schedule scraper fleets at scale; BSD-3.

> 🔗 See also §10 — **[Crawl4AI](#10--rag--knowledge-base--data-processing)**, **[RAGFlow](#10--rag--knowledge-base--data-processing)**, the document parsers (**LiteParse / MinerU / Docling**) and **[GraphRAG](#10--rag--knowledge-base--data-processing)** — the RAG engines and parsers this knowledge base sits on.

## 16 · Private / Xinchuang / Edge Deployment

> **Adoption logic:** the hard constraints of medical / government / SOE — data never leaves, domestic substitution, edge/on-device. This layer decides whether everything above can *legally land*.
> 引入逻辑：数据不出域、国产化替代、边缘端侧 —— 决定前面所有项目能不能合规落地。

- **[awesome-private-ai](https://github.com/tdi/awesome-private-ai)** (`tdi`) 🌍 — On-prem / air-gap / self-hosted curated list.
- **[MindSpore](https://github.com/mindspore-ai/mindspore)** / **[CANN](https://www.hiascend.com/software/cann)** (`mindspore-ai` / Huawei Ascend) 🇨🇳 ⭐ 🟢 🏠 🛡️ — Ascend training/inference stack.
- **vllm-ascend** — see canonical tagged entry in [§04 Inference Engines](#04--inference-engines); listed here as a cross-reference so its production-maturity tag stays consistent.
- **[openPangu 2.0](https://huggingface.co/openpangu/openPangu-2.0-Flash)** (`openpangu`) 🇨🇳 🧪 🟡 🏠 🛡️ — on HF / Ascend Tribe — replaces 418-blocked GitCode link: Huawei Ascend-native Pangu weights: **2.0-Flash** (92B total / 6B active MoE, 512K context, MLA + DSA/SWA attention and 3-head MTP self-speculation; trained on Ascend) is publicly downloadable on HF. Larger [openPangu-Ultra-MoE-718B-V1.1](https://huggingface.co/openpangu/openPangu-Ultra-MoE-718B-V1.1) (718B-A39B, improved tool-calling and lower hallucination vs V1.0) is **gated and marked EU-disallowed on HF**. ⚠️ Custom *openPangu Model License* (and gate terms for Ultra) — legal review and export/territory check before commercial use; pair with MindIE/omni-infer on Ascend.
- **[LocalAI](https://github.com/mudler/LocalAI)** (`mudler`) 🌍 ⭐ 🟢 🏠 📱 — OpenAI-compatible local inference.
- **[Jan](https://github.com/janhq/jan)** (`janhq`) 🌍 ⭐ 🟢 🏠 📱 — Offline AI assistant.
- **[Ollama](https://github.com/ollama/ollama)** (`ollama`) 🌍 ⭐ 🟢 🏠 📱 — Local model runtime (MIT; mind trademark & commercial positioning, not the license).
- **[Open WebUI](https://github.com/open-webui/open-webui)** (`open-webui`) 🌍 ⭐ 🟡 🏠 ⚠️ — The de-facto self-hosted chat + RAG front-end over local models (Ollama / OpenAI-compatible); runs fully offline. **Custom license** (BSD-3 + a branding clause restricting white-labeling above 50 users) — legal review before rebranding; set `ANONYMIZED_TELEMETRY=false` for true air-gap.
> ⚠️ **Low-activity watch (untagged):** [GPT4All](https://github.com/nomic-ai/gpt4all) — MIT and offline-capable, but last release `v3.10.0` was Feb 2025 and last main commit May 2025. Prefer actively maintained Jan / Ollama / LocalAI above for new desktop deployments.
- **[ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw)** (`zeroclaw-labs`) 🌍 ⭐ 🟢 🏠 📱 — Rust single-binary autonomous-assistant/agent infrastructure with swappable components; any OS, no cloud dependency — ideal for air-gapped and edge estates.
- **[llmfit](https://github.com/AlexsJones/llmfit)** (`AlexsJones`) 🌍 🧪 🟢 🏠 — One command to determine which of hundreds of models actually run on your hardware — the capacity-planning answer to "what fits on our GPUs?" *before* procurement.

### 🔒 The Air-gap Bundle — what to self-carry behind the firewall (LAN-ready)

> **Adoption logic:** the CAIO's **self-carried library**. Air-gap is not *no internet ever* — it's *no internet at runtime*: stage once on a connected host, then run on the LAN with egress denied. Below is the assembly; the **shippable starter files** — real `SKILL.md` packages, an internal MCP manifest, agent definitions and an offline `docker-compose` — live in [`/bundle`](bundle/).
> 引入逻辑：CAIO 的「自带库」。气隙 ≠ 永不联网，而是**运行时不出网** —— 连网主机一次性装载，局域网内断网运行。可直接复制的起步文件见 [`/bundle`](bundle/)。

| Capability · 能力 | Pull behind the firewall (all 🏠, run with zero egress) | Self-carry file in `/bundle` |
| --- | --- | --- |
| **Skill registry & governance** | [SkillHub](#09--mcp--tools--skills) · [awesome-claude-skills](#09--mcp--tools--skills) | [`skills/`](bundle/skills/) — 3 `SKILL.md` packages |
| **MCP gateway & audit** | [MCP Gateway (Microsoft)](#09--mcp--tools--skills) · [ContextForge](#09--mcp--tools--skills) · [mcpo](#09--mcp--tools--skills) | [`mcp/servers.json`](bundle/mcp/) + run/audit notes |
| **Agent platform (self-hosted)** | [Dify](#08--orchestration-frameworks--agents) · [Bisheng](#08--orchestration-frameworks--agents) · [LangGraph](#08--orchestration-frameworks--agents) · [Langflow](#08--orchestration-frameworks--agents) | [`agents/`](bundle/agents/) — 2 agent defs |
| **Offline model + RAG base** | [Ollama](#16--private--xinchuang--edge-deployment) / [vLLM](#04--inference-engines) · [pgvector](#10--rag--knowledge-base--data-processing) / [Milvus](#10--rag--knowledge-base--data-processing) · [RAGFlow](#10--rag--knowledge-base--data-processing) · [BGE](#10--rag--knowledge-base--data-processing) · [MinerU](#10--rag--knowledge-base--data-processing) | [`stack/`](bundle/stack/) — offline `docker-compose` |

> **Air-gap hardening:** egress-deny by default · MCP only through the gateway (auth · RBAC · audit) · telemetry off (`ANONYMIZED_TELEMETRY=false`, `DO_NOT_TRACK=1`) · secrets via secret-manager, never inline · pin image digests at staging · license / SBOM review (mind Open WebUI's custom license and any AGPL registry). Full checklist in [`/bundle/README.md`](bundle/README.md).

## 17 · Platforms, Hubs & Registries — where CAIOs source & host

> **Adoption logic:** the repos are only half the story. A CAIO also needs the **sourcing & hosting map** — where models actually live, where you pull them behind the firewall, and which managed clouds and domestic silicon you can stand on.
> 引入逻辑：知道仓库还不够，还要知道「去哪取模型、在哪托管、靠哪个国产栈」。
>
> ⚠️ Managed clouds below are listed as **sourcing/hosting venues**, not as OSS entries — included because that is where CAIOs source & host in practice.

**Model hubs & registries · 模型枢纽**
- **[Hugging Face](https://huggingface.co)** 🌍 — The default global hub for models, datasets & Spaces.
- **[ModelScope 魔搭](https://modelscope.cn)** 🇨🇳 — Alibaba-backed hub; the de-facto China mirror for weights & datasets.
- **[GitCode AI / 模型广场](https://ai.gitcode.com)** 🇨🇳 — CSDN-backed mirror of OSS & models.
- **[Kaggle Models](https://www.kaggle.com/models)** 🌍 — Hosted models + notebooks.
- **[Ollama Library](https://ollama.com/library)** 🌍 📱 — One-command local model pulls.

**Code hosting · 代码托管**
- **[GitHub](https://github.com)** 🌍 — Where most of this list lives.
- **[Gitee 码云](https://gitee.com)** 🇨🇳 — China's largest host; many domestic OSS mirrors.
- **[GitLab](https://gitlab.com)** 🌍 — Self-hostable CE, common behind the firewall.
- **[AtomGit](https://atomgit.com)** 🇨🇳 🛡️ — OpenAtom Foundation hosting, Xinchuang-aligned.

**Managed AI clouds — overseas · 海外云**
- **[AWS Bedrock / SageMaker](https://aws.amazon.com/bedrock/)** 🌍 ☁️
- **[Azure AI Foundry](https://ai.azure.com)** 🌍 ☁️
- **[Google Vertex AI](https://cloud.google.com/vertex-ai)** 🌍 ☁️
- **[NVIDIA NGC / NIM](https://catalog.ngc.nvidia.com)** 🌍 ☁️ 🏠 — Containers, models, microservices.

**Managed AI clouds — China · 国内云**
- **[Alibaba Cloud Model Studio 百炼](https://www.aliyun.com/product/bailian)** 🇨🇳 ☁️
- **[Volcengine Ark 火山方舟](https://www.volcengine.com/product/ark)** 🇨🇳 ☁️
- **[Baidu Qianfan 千帆](https://qianfan.cloud.baidu.com)** 🇨🇳 ☁️
- **[Tencent Cloud TI / Hunyuan 腾讯云](https://cloud.tencent.com/product/ti)** 🇨🇳 ☁️
- **[Huawei Cloud ModelArts 华为云](https://www.huaweicloud.com/product/modelarts.html)** 🇨🇳 ☁️ 🛡️

**Inference-as-a-service / API aggregators · 推理即服务**
- **[OpenRouter](https://openrouter.ai)** 🌍 — Many models behind one key.
- **[Together](https://www.together.ai)** / **[Fireworks](https://fireworks.ai)** / **[Groq](https://groq.com)** / **[DeepInfra](https://deepinfra.com)** 🌍 — Hosted open-weight inference at speed.
- **[SiliconFlow 硅基流动](https://siliconflow.cn)** 🇨🇳 — Low-cost hosted open-weight inference.

**Domestic compute stacks · 国产算力栈 (信创)**
- **[Huawei Ascend CANN](https://www.hiascend.com)** 🇨🇳 🛡️ — The Ascend NPU compute architecture (the CUDA analog for Xinchuang).
- **[MindSpore](https://www.mindspore.cn)** 🇨🇳 🛡️ — Huawei's AI framework.
- **[Cambricon 寒武纪](https://www.cambricon.com)** · **[Moore Threads 摩尔线程](https://www.mthreads.com)** · **[Hygon 海光](https://www.hygon.cn)** · **[Biren 壁仞](https://www.birentech.com)** 🇨🇳 🛡️ — Domestic accelerators to evaluate for Xinchuang procurement.

## 18 · Orgs & People to Follow (open-source account index)

> **Adoption logic:** follow the *source*, not the repo. Watching these official org accounts gets you the signal earlier than chasing single repos. **Prioritize org accounts; keep personal accounts minimal.**
> 引入逻辑：跟仓库不如跟「源头」。

**Models & low-level — China:** [`deepseek-ai`](https://github.com/deepseek-ai) · [`QwenLM`](https://github.com/QwenLM) · [`zai-org`](https://github.com/zai-org) (GLM) · [`OpenBMB`](https://github.com/OpenBMB) · [`ByteDanceSeed`](https://github.com/ByteDance-Seed) · [`MoonshotAI`](https://github.com/MoonshotAI) (Kimi) · [`MiniMax-AI`](https://github.com/MiniMax-AI) · [`FlagOpen`](https://github.com/FlagOpen) (BAAI) · [`InternLM`](https://github.com/InternLM) · [`modelscope`](https://github.com/modelscope)

**Meta open weights note:** Meta's new Muse line publishes weights on Hugging Face under verified org [`meta-models`](https://huggingface.co/meta-models) rather than `meta-llama` — follow both.

**Models & low-level — global:** [`NVIDIA`](https://github.com/NVIDIA) · [`microsoft`](https://github.com/microsoft) · [`meta-llama`](https://github.com/meta-llama) · [`mistralai`](https://github.com/mistralai) · [`huggingface`](https://github.com/huggingface) · [`google-research`](https://github.com/google-research)

**Inference / infrastructure:** [`vllm-project`](https://github.com/vllm-project) · [`sgl-project`](https://github.com/sgl-project) · [`ray-project`](https://github.com/ray-project) · [`InftyAI`](https://github.com/InftyAI) · [`llm-d`](https://github.com/llm-d) · [`BerriAI`](https://github.com/BerriAI) (LiteLLM)

**Agents / apps / RAG:** [`langchain-ai`](https://github.com/langchain-ai) · [`run-llama`](https://github.com/run-llama) · [`langgenius`](https://github.com/langgenius) (Dify) · [`infiniflow`](https://github.com/infiniflow) (RAGFlow) · [`HKUDS`](https://github.com/HKUDS) · [`opendatalab`](https://github.com/opendatalab)

**Data & data engineering (databases, warehouses, lakes, pipelines):** [`StarRocks`](https://github.com/StarRocks) · [`ClickHouse`](https://github.com/ClickHouse) · [`pingcap`](https://github.com/pingcap) · [`datawhalechina`](https://github.com/datawhalechina) (learning community, not a DB vendor) · [`pgsty`](https://github.com/pgsty) (Silo / `mc` MinIO fork maintainer) · [`apache`](https://github.com/apache) (Doris / Iceberg / Polaris / Paimon / Fluss / Kyuubi / DolphinScheduler / Airflow 等顶级项目)

**Protocol / tools:** [`modelcontextprotocol`](https://github.com/modelcontextprotocol) · [`ComposioHQ`](https://github.com/ComposioHQ)

**People (OSS maintainers, follow as needed):** [`karpathy`](https://github.com/karpathy) (understand LLMs from zero) — otherwise track via the org accounts above.

## 19 · Other Awesome Lists (meta-index)

> This list doesn't reinvent the wheel. Below are deeper, domain-specific lists — use them as drill-down entry points.
> 本清单不重复造轮子；以下是各细分领域更深的专门清单。

- **[tensorchord/Awesome-LLMOps](https://github.com/tensorchord/Awesome-LLMOps)** — Full-stack LLMOps; best-structured.
- **[Not-Diamond/awesome-ai-model-routing](https://github.com/Not-Diamond/awesome-ai-model-routing)** — Model-routing focus.
- **[xlite-dev/Awesome-LLM-Inference](https://github.com/xlite-dev/Awesome-LLM-Inference)** — Inference acceleration: papers + code.
- **[deepseek-ai/open-infra-index](https://github.com/deepseek-ai/open-infra-index)** — DeepSeek's official infra index.
- **[Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM)** — The classic master LLM list.
- **[EthicalML/awesome-production-machine-learning](https://github.com/EthicalML/awesome-production-machine-learning)** — Production ML / governance, the elder list.
- **[punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** · **[bh-rat/awesome-mcp-enterprise](https://github.com/bh-rat/awesome-mcp-enterprise)** — MCP ecosystem.
- **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** · **[e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — Apps & agents.
- **[scadastrangelove/awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools)** — Deep drill-down on AI-security tooling (mixes OSS and commercial tools — verify license on each item; repo active Dec 2026).
- **[RiccardoBiosas/awesome-MLSecOps](https://github.com/RiccardoBiosas/awesome-MLSecOps)** — MLSecOps / AI supply-chain security meta-list (MIT repo; active Dec 2026).

## 20 · Department & Vertical Agent Applications

> **Adoption logic:** the vertical layer on top of everything above — where agents meet a specific business function rather than a technical layer. Surveyed across finance, marketing, after-sales, supply chain, procurement, quality, manufacturing, infrastructure, legal, admin, government affairs, IT, brand, board office, president's office and internal audit, the 2026 pattern is stark and consistent: vendors open the harness, models and SDKs (§01/§08/§09) while keeping almost every department-suite runtime closed. After-sales is the one function with real, deployable OSS; finance and supply-chain OSS exists only at the edges; every other department surveyed returned effectively zero genuine open-source cores — treat those as buy-or-track, not build.
> 引入逻辑：叠加在前面所有层之上的垂直应用层 —— Agent 真正对接具体业务职能，而非技术层。覆盖财务、营销、售后、供应链、采购、质量、生产、基建、法务、行政、政府事务、IT、品牌、董事会办公室、总裁办、内控审计等职能后，2026 年的规律非常一致且鲜明：厂商开源 harness、模型与 SDK（对应 §01/§08/§09），但几乎所有部门级套件运行时都保持闭源。售后是唯一有真实可部署开源方案的职能；财务与供应链的开源仅存在于边缘地带；其余被调研的职能基本没有真正的开源内核 —— 只能等或买，而非自建（这里的「买或等」针对的是**开箱即用的闭源部门 AI 套件**；若接受「开源业务系统做底座 + 自有 Agent 做编排」，§24–§25 的开源 ERP/CRM/BPM/ITSM 提供了可自主落地的另一条路）。

**After-sales / customer service · 售后与客服（唯一有真实开源方案的职能）**
- **[Chatwoot](https://github.com/chatwoot/chatwoot)** (`chatwoot`) 🌍 ⭐ 🟡 🏠 — The largest genuinely open-source after-sales / customer-service desk (omnichannel chat, email, ticketing) with a built-in Captain AI agent; open-core — MIT-style core with a separately licensed `enterprise/` tree, so tag conditional, not plain MIT.
- **[Frappe Helpdesk](https://github.com/frappe/helpdesk)** (`frappe`) 🌍 🧪 🔴 🏠 — Open-source customer-service / ticketing system in the ERPNext ecosystem; self-hostable and genuinely open source, but **AGPL-3.0** — network copyleft and redistribution terms require legal review (tag 🔴, not 'cleanest license').
- **[Agent Desk](https://github.com/huabeitech/agent-desk)** (`huabeitech`) 🇨🇳 👀 🟢 🏠 — 2026-native open-source customer-support system built agent-first ("AI-first support, human-ready operations") rather than a ticketing tool with a bot bolted on; Apache-2.0, young and small.

**Finance · 财务（开源仅存在于边缘地带）**
- **[FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)** (`AI4Finance-Foundation`) 🌍 🧪 🟢 🏠 — Apache-2.0 finance agent platform (equity research, forecasting, valuation, report generation); the most-adopted OSS finance-department framework, though aimed at analysis rather than close / reconciliation / FP&A workflow.
- **[Accounted](https://github.com/erp-mafia/accounted)** (`erp-mafia`) 🌍 👀 🔴 🏠 — Agent-native open-source bookkeeping ERP exposing its full double-entry engine as ~100 MCP tools (categorize, draft vouchers, reconcile, prepare filings); AGPL-family license and Sweden-specific accounting — a proof-of-pattern, not a globally deployable finance agent.

**Supply chain · 供应链**
- **[frePPLe](https://github.com/frePPLe/frepple)** (`frePPLe`) 🌍 🧪 🟢 🏠 — Open-source supply-chain planning / MRP engine (demand forecasting, inventory, capacity-constrained scheduling); classical optimization rather than agentic AI, but the one genuinely open, actively-maintained planning core in a department where every commercial "AI agent" (SAP IBP, o9, Blue Yonder, Kinaxis) is closed. Free under MIT; paid tier adds support/extra features.

**Practices & playbooks — closed department suites, cited for field data · 实践案例（闭源套件，仅作数据引用）**
- **[SAP Business AI: Q2 2026 Release Highlights](https://news.sap.com/2026/07/sap-business-ai-release-highlights-q2-2026/)** — *SAP, 2026.* The best-documented first-party department-agent rollout: GA/beta agents across finance, procurement, supply chain and sales with quantified outcomes (−30% expense-report time, −75% billing-discrepancy resolution, ~−50% order-exception analysis).
- **[AI Service Agents Improve Customer Satisfaction](https://www.salesforce.com/news/stories/ai-service-agents-improve-customer-satisfaction/)** — *Salesforce, 2026.* Service-org AI-agent adoption rose 39% → 66% year over year; 70% report measurable value within 60 days — first-party adoption data from the reference closed after-sales agent suite.
- **[Alibaba launches Qwen Work 千问办公](https://www.alibabagroup.com/zh-HK/document-2021039099929952256)** — *Alibaba Group, 2026.* First-party announcement of the enterprise agent office suite (public beta 2026-08): QoderWork + MuleRun + 悟空 merged into one platform on Qwen3.8, wired into DingTalk's 20M+ organizations — the harness stays closed even as Alibaba open-sources the models and Qwen Code.
- **[Tencent Cloud launches WorkBuddy Enterprise & Agent Suite](https://cn.chinadaily.com.cn/a/202606/08/WS6a266fc1a310942cc49b0842.html)** — *China Daily, 2026.* Coverage of Tencent's 2026-06-05 launch binding CodeBuddy + WorkBuddy + Managed Agents into one per-seat enterprise suite (198–316 CNY/mo) — the umbrella product is closed; WorkBuddy Bench above is the only public first-party artifact.
- **[Kingdee 苍穹Agent平台 2.0 launch](https://www.kingdee.com/article/1925506968693325826.html)** — *Kingdee 金蝶, 2026.* First-party write-up of a major China ERP vendor's low/zero-code agent platform and five named department agents (金钥财报 financial reporting, ChatBI, recruiting, travel, enterprise knowledge) deployed across its 星瀚/星空/星辰 product lines.

> 🔗 Infrastructure these vertical apps sit on: **[Microsoft Agent Framework](#08--orchestration-frameworks--agents)**, **[SAP Cloud SDK for AI](#08--orchestration-frameworks--agents)** and **[Kingdee Skill Publisher](#09--mcp--tools--skills)** in §08/§09, and **[WorkBuddy Bench](#11--evaluation--observability--guardrails--governance)** in §11. (Note: the archived Salesforce `agent-sdk` wrapper is listed only in §08's sunset notes — building on Salesforce itself remains a closed Agentforce commitment.)

> 🔗 **Where open systems of record live · 开源业务系统底座索引（§22–§25）**：部门 AI Agent（§20）只是交互与决策层，真正的单据、图纸、客户、流程记录往往应落在可控的开源业务系统里，由 §08 Agent 通过 API / MCP 调用。
>
> | 业务域 | 开源系统底座所在位置 | 代表性开源系统 | Agent 接入方式 |
> | --- | --- | --- | --- |
> | 3D / 设计 / 培训媒体 | [§22 3D, Media & Creative Production](#22--3d-media--creative-production) | Blender (`bpy` Python API)、three.js、Penpot、FFmpeg | Blender Python / 社区 Blender MCP（GPL）；REST / CLI 脚本 |
> | 工业设计 / 仿真 / 产线 | [§23 Industrial Design, CAD, CAE & Factory Systems](#23--industrial-design-cad-cae--factory-systems) | **CADCraft**（内置 MCP）、CadQuery/build123d（Python 代码生成）、FreeCAD、Node-RED | 原生 MCP / CLI、Python 参数化脚本、Node-RED 流程 API |
> | 财务 / 进销存 / CRM / HR | [§24 ERP, CRM & Enterprise Management Systems](#24--erp-crm--enterprise-management-systems) | Odoo (LGPL 社区版)、ERPNext (GPL)、OFBiz (Apache)、Krayin (MIT CRM) | REST / JSON-RPC / OpenAPI；Agent 只授予最小单据权限，过账与付款强制人审（§12） |
> | 办公协同 / 审批流 / IT 运维 | [§25 Office, Collaboration, Workflow & IT Operations](#25--office-collaboration-workflow--it-operations) | LibreOffice、Zulip (Apache)、BookStack (MIT)、**Flowable / Activiti** (Apache BPMN) | BPMN 确定性流程引擎包裹 AI 节点；Zulip bot / API；PdfCraft 原生 MCP |

---

## 21 · Data — Databases, Warehouses, Lakes & Data Engineering

> **Adoption logic:** models change every quarter; **your data plane stays for a decade**. This layer supplies transactional state, analytical SQL, object storage for weights/corpora, open lakehouse tables and fresh features/context to RAG (§10), fine-tuning (§02) and agents (§08–§09). Three CAIO rules:
> 1. **Don't stand up distributed infrastructure too early.** PostgreSQL + DuckDB cover a surprising share of team-to-mid-size AI workloads before you need a multi-node warehouse.
> 2. **Decouple storage/table format from compute.** Put open tables (Iceberg / Delta) on S3-compatible object storage behind an open catalog so StarRocks / Doris / Trino / Spark / DuckDB stay swappable.
> 3. **2026 proved data-infra licenses and source availability can retreat faster than you migrate.** MinIO's community repo is archived, Redpanda closed its new engine source, and tools such as Airbyte and Soda Core (ELv2) or SDV / SurrealDB (BSL) sit under source-available terms. Separate **internal self-host** from **managed-service resale** before picking a license tag.
> 引入逻辑：模型每季度换一代，**数据底座要用十年** —— 这一层为 RAG、微调和 Agent 提供事务状态、分析查询、权重与语料对象存储、开放湖表与新鲜特征。原则：① 小团队别急着上分布式集群，PostgreSQL + DuckDB 能扛很多早期负载；② 存储/湖表格式与计算引擎解耦，保住换引擎的自由；③ 2026 年数据基础软件密集发生闭源退潮（MinIO 归档、Redpanda 新引擎闭源）与 ELv2/BSL 源码可见化，选型前必须先分清「内部自用」与「对外提供托管服务」。

**Data reference starter stack · 数据起步组合 (all self-hostable)**
- **Lean team / single-node AI data & RAG state:** PostgreSQL (with `pgvector` from §10 for vectors) + DuckDB for local Parquet/JSON/CSV analytics — smallest ops footprint, permissive licenses.
- **High-concurrency OLAP / real-time BI / hybrid search:** StarRocks or Apache Doris (China-ecosystem friendly) or ClickHouse (log/telemetry-scale columnar analytics) — pick **one** primary OLAP engine per workload, not all three.
- **Lakehouse core (decoupled):** S3 storage — **SeaweedFS** / **Ceph** (greenfield), **Silo** (drop-in MinIO continuity, AGPL) or **RustFS** (pilot) — plus **Apache Iceberg** tables on **Parquet** + **Arrow** memory transport and an open catalog (**Polaris** or **Gravitino**; add **Amoro** pilot for automatic table optimization).
- **Movement, CDC & streaming:** NiFi (visual flows with provenance) or SeaTunnel for ingestion + Debezium (CDC) + Kafka / Fluss + Flink for real-time processing — keep lakehouse tables and RAG indexes incrementally fresh.
- **Scheduling (3 layers, do not conflate):** Airflow or **DolphinScheduler** (visual DAG) for business batch DAGs; **StreamPark** for Flink/Spark streaming-job control planes; **Volcano** (gang scheduling) or **Kueue** (quota/queue admission) on Kubernetes.
- **Transforms, quality & governance:** dbt OSS built from Apache source + SQL access via **Kyuubi** (multi-tenant JDBC/ODBC) → StarRocks/Doris/Trino + **Superset** for BI + OpenMetadata/DataHub + OpenLineage + GX Core / Pandera.
- **AI data preparation:** Polars + Hugging Face Datasets (check dataset-card licenses separately!) + Feast for features + Label Studio / FiftyOne for domain eval and preference data.

**Transactional SQL / OLTP & distributed SQL · 事务与分布式关系库**
- **[PostgreSQL](https://github.com/postgres/postgres)** (`postgres`) 🌍 ⭐ 🟢 🏠 — official read-only GitHub mirror of `git.postgresql.org`: Permissive PostgreSQL License (`COPYRIGHT`); **PostgreSQL 19** released Nov 19, 2026 (verified official news/FTP tarballs). Default transactional database for AI apps, metadata and (via `pgvector` §10) small-to-mid vector workloads.
- **[TiDB](https://github.com/pingcap/tidb)** (`pingcap` / PingCAP) 🇨🇳 ⭐ 🟢 🏠 — Apache-2.0 MySQL-compatible distributed SQL / HTAP database with ACID guarantees (calendar-versioned `v26.x` release tags — `v26.9.0` in tags, active through Dec 2026; GitHub's `releases/latest` field points to older maintenance tags). Scale-out transactional layer for spiky multi-user/agent workloads.
- **[OceanBase](https://github.com/oceanbase/oceanbase)** (`oceanbase` / Ant ecosystem) 🇨🇳 ⭐ 🟢 🏠 — Distributed relational database with strong MySQL compatibility and horizontal scale; Community source verified standard **Apache-2.0** (`v4.6` CE line, active Dec 2026). Check which advanced enterprise features are outside CE before cost modeling.
- **[MySQL](https://github.com/mysql/mysql-server)** (`mysql` / Oracle) 🌍 ⭐ 🔴 🏠 — Ubiquitous OLTP database (`MySQL 26.10.0 Community` licensing manual): **GPL-2.0 with the Universal FOSS Exception** — internal use fine, legal review before embedding/redistributing inside proprietary appliances. Tag reflects GPL copyleft (`🔴`), not code quality.
- **[MariaDB](https://github.com/mariadb/server)** (`mariadb`) 🌍 ⭐ 🔴 🏠 — Community MySQL fork (`GPL-2.0` verified COPYING, active through Jan 1, 2027) — escape hatch from Oracle stewardship and version strategy; same GPL-2.0 distribution obligations apply.

**OLAP, data warehouses & hybrid analytics · 数仓、OLAP 与实时混合分析**
- **[StarRocks](https://github.com/StarRocks/starrocks)** (`StarRocks`) 🇨🇳 ⭐ 🟢 🏠 — Linux Foundation project: Apache-2.0 (`LICENSE.txt` standard Apache text) vectorized MPP OLAP engine (`v4.2.1` Dec 22, 2026). Queries **directly over Hive, Iceberg, Delta Lake and Hudi** without copying data into proprietary storage — top pick when you want sub-second SQL and lakehouse acceleration on one engine (correct spelling: **StarRocks**, not "starock").
- **[ClickHouse](https://github.com/ClickHouse/ClickHouse)** (`ClickHouse`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 columnar real-time OLAP database (`v26.8` LTS line, daily commits): best-in-class append-heavy event, telemetry and time-bucketed analytics at high compression. Also the storage engine Langfuse runs on (ClickHouse acquired Langfuse in Jan 2026 — engine license itself remains Apache-2.0). Use PostgreSQL for heavy row-update transactions, not ClickHouse.
- **[Apache Doris](https://github.com/apache/doris)** (`apache`) 🇨🇳 ⭐ 🟢 🏠 — Baidu/China-origin project, Apache TLP: Apache-2.0 MPP real-time analytics & hybrid-search database (`4.2.0` Dec 14, 2026): combines Iceberg/Delta/Hudi lakehouse acceleration with SQL-native JSON, full-text and vector hybrid search — strong fit when BI and AI retrieval want to share a warehouse (also overlaps §10 vector/RAG use cases).
- **[DuckDB](https://github.com/duckdb/duckdb)** (`duckdb` / DuckDB Foundation) 🌍 ⭐ 🟢 🏠 📱 — MIT in-process analytical database (**reached 2.0**: `v2.0.1` Nov 2026, active Dec 31) — queries local or S3 Parquet/CSV/JSON directly and reads/writes Iceberg and Delta (plus DuckLake). Ideal embedded data-prep, agent-local SQL analysis and pipeline staging engine; **not** a multi-user transactional server.
- **[Databend](https://github.com/databendlabs/databend)** (`databendlabs`) 🇨🇳 🧪 🟢 🏠 ☁️ — Rust cloud-native analytical warehouse / data-engine platform positioning itself for AI agents; repo actively commits daily, but recent GitHub tags are fast-moving `-nightly` builds (`v1.2.*`) — pin a verified build and pilot before replacing a GA warehouse.

**Time-series, graph & document databases · 时序、图与文档数据库**
- **[VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics)** (`VictoriaMetrics`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 time-series / metrics database (`v1.159` line Dec 2026; README confirms **both single-node and cluster versions are Apache-2.0**) — efficient Prometheus-compatible long-term metrics for GPU clusters, model-latency SLOs and RAG service monitoring; optional Enterprise extras ship in separate licensed binaries.
- **[GreptimeDB](https://github.com/GreptimeTeam/greptimedb)** (`GreptimeTeam`) 🇨🇳 🧪 🟢 🏠 — Apache-2.0 cloud-native observability database (`v1.3` line Dec 2026) unifying metrics, logs and traces on object storage — pilot for cost-efficient telemetry retention at scale.
- **[QuestDB](https://github.com/questdb/questdb)** (`questdb`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 high-throughput time-series database (`10.4.0` Dec 18, 2026) — fast ingestion and SQL analytics for IoT, industrial and market/tick series feeding real-time features.
- **[TimescaleDB](https://github.com/timescale/timescaledb)** (`timescale`) 🌍 ⭐ 🟡 🏠 — Time-series extension on PostgreSQL (`2.32` line). Split license: Apache-2.0 outside `tsl/`, but `tsl/` features and `-tsl` binaries use the custom **Timescale License** — tag `🟡` open-core; build Apache-only extension if custom terms block you.
- **[NebulaGraph](https://github.com/vesoft-inc/nebula)** (`vesoft-inc`) 🇨🇳 🧪 🟢 🏠 — Apache-2.0 distributed graph database for large-scale relationship traversal (pairs with §10 GraphRAG / graph-memory ideas). ⚠️ Last tagged release is `v3.8.0` (May 2024) although commits ran through Sep 2026 — pin a tested commit and pilot before production.
- **[Neo4j](https://github.com/neo4j/neo4j)** (`neo4j`) 🌍 ⭐ 🔴 🏠 — De-facto property-graph database; Community source is **GPL-3.0** (`🔴`, verify redistribution terms), while commercial Enterprise is proprietary. Keep to internal single-purpose deployments behind a service API after legal review.
- **[MongoDB](https://github.com/mongodb/mongo)** (`mongodb`) 🌍 ⭐ 🔴 🏠 — Flexible JSON document database (active through Dec 2026) licensed under **SSPL v1** — server-side copyleft with broad obligations if offered as a service; **non-OSI / `🔴` legal-review tag**. Internal application use is straightforward; managed-service resale is not.

**S3-compatible object storage · 对象存储（MinIO 之后的选型）**
- **[Silo (PGSTY SILO)](https://github.com/pgsty/silo)** (`pgsty`) 🌍 ⭐ 🔴 🏠 ⚠️ — 由 `pgsty/minio` 于 2026-08-06 更名的 MinIO 直接 fork；[官方站](https://silo.pgsty.com/): **真·代码分支 fork（GitHub `fork: true`）传承 MinIO 的开源实现**：恢复了上游砍掉的完整 Web 管理控制台（buckets、IAM、监控、站点复制）并持续提供**预编译二进制/软件包/多架构容器镜像和 CVE 安全补丁**（最新 release `RELEASE.2026-12-26...`）。保持 S3 协议与磁盘格式（`.minio.sys`）、`MINIO_*` 环境变量、`minio_*` 指标、`x-minio-*` 头和 `/minio/*` 健康检查路由不变 —— **存量 MinIO 不换数据格式、不重写客户端的 drop-in 承接首选**。落地证据：Docker Hub `pgsty/silo` 拉取量约 994 万次，RAGFlow 官方默认 `docker-compose.yml` 已直接把 `pgsty/silo` 作为 `minio` 服务运行；二进制/包/镜像改名为 `silo`，配套维护的客户端 fork 是 [`pgsty/mc`](https://github.com/pgsty/mc)。⚠️ **AGPL-3.0-or-later（`🔴`）**：修改或对外提供网络服务须法务评审；且上游策略为单一活跃维护线、best-effort 修复、无商业 SLA —— 需要厂商 SLA 的场景请内部分支固定 LTS 补丁版本或购买商业存储。
- **[SeaweedFS](https://github.com/seaweedfs/seaweedfs)** (`seaweedfs`) 🌍 ⭐ 🟢 🏠 — Pure **Apache-2.0** distributed storage with S3 gateway (`4.60` Dec 31, 2026; root LICENSE verified standard Apache). Lighter to operate than Ceph while supporting core S3 features (versioning, lifecycle, multipart, policies and retention features per project docs); SeaweedFS's own README explicitly warns against retired MinIO. Paid Enterprise binaries exist — confirm needed features are in Apache core.
- **[Ceph](https://github.com/ceph/ceph)** (`ceph`) 🌍 ⭐ 🟡 🏠 — Enterprise unified **block + file + S3 object (RGW)** storage platform with the deepest S3 semantics and long production track record. Mostly **LGPL-2.1 / LGPL-3** with some GPL/BSD components (`🟡` copyleft-lite, read LICENSE); highest operational complexity — deploy only with a real storage team.
- **[RustFS](https://github.com/rustfs/rustfs)** (`rustfs`) 🌍 🧪 🟢 🏠 — Apache-2.0 Rust-built high-performance S3 object store (`1.1.0` Dec 18, 2026, OpenSSF best-practices badge, very active community momentum) — strongest clean-license Apache MinIO-style alternative (unlike Silo, not a fork of MinIO's codebase). Tagged `🧪` rather than `⭐` because it is still young compared with Ceph/SeaweedFS: test S3 edge cases, drive/node failure recovery and rolling upgrades on non-critical data first.
- **[Apache Ozone](https://github.com/apache/ozone)** (`apache`) 🌍 ⭐ 🟢 🏠 — Hadoop 生态: Apache-2.0 distributed object/block store built for analytics and billions-of-objects workloads (`ozone-2.2.2` Oct 2026, active commits Jan 1) — native S3-compatible gateway plus Hadoop-compatible filesystem access — a natural on-prem storage upgrade for existing HDFS-heavy lakehouses scaling past NameNode limits.

> ⛔ **MinIO — archived / do not adopt new (untagged reference):** [minio/minio](https://github.com/minio/minio) is **archived** (archived by owner Apr 25, 2026; last commit Feb 2026; last community release tag Oct 15, 2025). Upstream README says *"THIS REPOSITORY IS NO LONGER MAINTAINED"*, and community Docker images/prebuilt binaries stopped shipping in Oct 2025. Remaining code is **AGPL-3.0** (network copyleft) with no security fixes; official README points to **AIStor Free** (free but non-OSS license, standalone) and **AIStor Enterprise** (paid). If you run legacy MinIO today, treat it like an EOL appliance: isolate it and pick one of two migration tracks — (a) **drop-in lineage track:** migrate to the maintained fork [Silo](https://github.com/pgsty/silo) above after testing on a restored data copy (keeps `.minio.sys` format and full console; accepts AGPL and best-effort governance), or (b) **clean-license format-independent track:** migrate S3 buckets to SeaweedFS / Ceph (or RustFS after pilot), or buy a commercial AIStor contract knowingly after license review.

**File formats, lakehouse tables & catalogs · 文件格式、湖表格式、实时存储与目录**
- **[Apache Parquet](https://github.com/apache/parquet-format)** (`apache`) 🌍 ⭐ 🟢 — 格式规范仓库；参考实现 [parquet-java](https://github.com/apache/parquet-java) `v1.18` 线: Apache-2.0 columnar file format specification (spec repo active Dec 2026): the default on-disk physical layout underneath Iceberg / Delta / Hudi tables — pair with Iceberg or Paimon for ACID table semantics.
- **[Apache Arrow](https://github.com/apache/arrow)** (`apache`) 🌍 ⭐ 🟢 🏠 — Universal columnar **in-memory** format and multi-language toolbox (`apache-arrow-27.0` tag line, active Jan 1): Arrow Flight RPC and C Data Interface let Spark / DataFusion / Trino / DuckDB / Polars / Python clients exchange zero-copy columnar data without serialization tax — the memory bus of a modern lakehouse.
- **[Apache ORC](https://github.com/apache/orc)** (`apache`) 🌍 ⭐ 🟢 — Apache-2.0 columnar file format optimized for Hive/Hadoop workloads (`v2.3.1` Jul 2026, commits Dec) — retain for existing Hive ORC tables and max-compression Hive pipelines; Parquet + Iceberg is usually cleaner for new cross-engine lakehouses.
- **[Apache Iceberg](https://github.com/apache/iceberg)** (`apache`) 🌍 ⭐ 🟢 — Apache-2.0 open table format (`v1.12` line Dec 2026): ACID snapshots, schema/partition evolution and time travel independent of any single query engine — default open format for cross-engine enterprise lakehouses.
- **[Delta Lake](https://github.com/delta-io/delta)** (`delta-io`) 🌍 ⭐ 🟢 — Linux Foundation Delta Lake: Apache-2.0 lakehouse table/storage format (`v4.5.0` Dec 12, 2026) — strongest default if your teams already standardize on Spark/Databricks tooling; pick Iceberg when neutral multi-engine independence is the top priority.
- **[Apache Hudi](https://github.com/apache/hudi)** (`apache`) 🌍 ⭐ 🟢 — Apache-2.0 lakehouse table format built for record-level upserts/deletes and incremental query (`release-1.2` line) — strong when CDC changefeeds continuously land in a data lake.
- **[Apache Paimon](https://github.com/apache/paimon)** (`apache`) 🇨🇳 🧪 🟢 — Streaming lakehouse table format originating from Alibaba (`release-2.1` line, active Dec 2026) — strong Flink-native real-time lakehouse ingestion path; ecosystem smaller than Iceberg/Delta, so pilot against your exact engine matrix.
- **[Apache Fluss](https://github.com/apache/fluss)** (`apache`) 🇨🇳 🧪 🟢 🏠 — Alibaba 起源，2026-07-16 毕业为 ASF 顶级项目，官方孵化清单核实: Streaming storage built specifically as the **real-time data layer for lakehouses** (`v1.0.0` Sep 2026, active Dec 31): columnar streaming log storage with sub-second streaming reads, pushdown/pruning and stream-table union with Paimon/Iceberg — bridges Kafka-style event streaming and lakehouse tables for sub-minute freshness RAG/analytics.
- **[Apache Amoro (incubating)](https://github.com/apache/amoro)** (`apache`) 🇨🇳 🧪 🟢 🏠 — 网易起源，Apache 孵化器 **status=current** 项目: Self-optimizing lakehouse management system for **Iceberg and Paimon** (`v0.9.0-incubating` Nov 10, 2026): automates small-file compaction, snapshot expiration, orphan-file cleanup and table lifecycle health from a central control plane — solves the table-maintenance debt that quietly kills self-built lakehouses. **Still incubating** — pilot with pinned version.
- **[Lance](https://github.com/lance-format/lance)** (`lance-format`) 🌍 🧪 🟢 🏠 — Open columnar **lakehouse format for multimodal AI** (`v15.0.0` Nov 30, 2026; canonical repo now `lance-format/lance`): stores tensors/embeddings/media features alongside metadata with fast random access and dataset versioning — better suited than Parquet for training/RAG pipelines that randomly sample media rows.
- **[Vortex](https://github.com/vortex-data/vortex)** (`vortex-data`) 🌍 👀 🟢 — Extensible high-performance columnar file format (`0.99.0` Dec 23, 2026 — **pre-1.0** API/format line): targets faster analytical scans than traditional Parquet layouts. Track promising format direction; standardize on Parquet/Iceberg until format compatibility and ecosystem maturity stabilize.
- **[LanceDB](https://github.com/lancedb/lancedb)** (`lancedb`) 🌍 🧪 🟢 🏠 — Apache-2.0 multimodal vector database built on the Lance columnar format (`v0.43` pre-1.0 release tags, active Dec 31) — embedded/serverless vector + hybrid retrieval over multimodal tables; compare with §10's Milvus/Qdrant/pgvector before adding another store.
- **[Apache Polaris](https://github.com/apache/polaris)** (`apache`) 🌍 🧪 🟢 🏠 — Open Iceberg **REST catalog** (`v1.10` line Dec 2026, graduated Apache top-level project Feb 18, 2026, official incubator XML verified): gives engines interoperable table discovery and catalog-level governance so your lakehouse metadata isn't locked to one vendor's proprietary catalog.
- **[Unity Catalog OSS](https://github.com/unitycatalog/unitycatalog)** (`unitycatalog`) 🌍 🧪 🟢 🏠 — Open multi-modal catalog spec/service for tables, volumes and AI models (`v0.8.0` Dec 10, 2026 — **pre-1.0 OSS version**) — separate from Databricks' commercial managed Unity Catalog; pilot when you specifically want open multi-modal asset governance.
- **[Apache Gravitino](https://github.com/apache/gravitino)** (`apache`) 🇨🇳 🧪 🟢 🏠 — Federated metadata lake (`v2.0.0` Dec 7, 2026, active Jan 1) that unifies Hive/Iceberg/Delta/Paimon/Kafka/fileset metadata under one REST catalog and permission model — strong China-origin multi-catalog governance candidate.
- **[Nessie](https://github.com/projectnessie/nessie)** (`projectnessie`) 🌍 🧪 🟢 🏠 — Transactional lake catalog with Git-like **branches, tags and merges** (`v0.110` line Dec 2026) — lets teams experiment on dataset/feature transformations in an isolated branch and atomically promote to production RAG/training views.

**Federated SQL, SQL gateways & distributed compute · 联邦查询、多租户 SQL 网关与分布式计算**
- **[Trino](https://github.com/trinodb/trino)** (`trinodb`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 distributed MPP SQL query engine (`484` release tag Oct 2026, commits active through Dec 31) — query Iceberg/Delta/S3 and relational databases federated in one SQL without moving data.
- **[PrestoDB](https://github.com/prestodb/presto)** (`prestodb`) 🌍 ⭐ 🟢 🏠 — Presto Software Foundation: Apache-2.0 distributed SQL engine (`0.300` Nov 2026, active Dec 31) — mature federated SQL alternative; don't run both new Trino and Presto clusters without a clear boundary.
- **[Apache Kyuubi](https://github.com/apache/kyuubi)** (`apache`) 🇨🇳 ⭐ 🟢 🏠 — ASF 顶级项目，官方孵化清单核实: Distributed, multi-tenant Thrift JDBC/ODBC SQL serverless gateway over Spark (and Flink and other engines) (`v1.13.0` Dec 11, 2026, active Jan 1) — gives BI tools, notebooks and SQL clients a standard JDBC/ODBC endpoint with connection pooling, impersonation and multi-tenancy instead of embedding heavy Spark drivers in every app — key production access layer for enterprise Spark lakehouses.
- **[Apache Linkis](https://github.com/apache/linkis)** (`apache`) 🇨🇳 🧪 🟢 🏠 — 微众银行起源，ASF 顶级项目: Computation middleware layer connecting upper applications (DataSphereStudio/自研数据平台) to underlying Spark, Flink, Hive, Trino, Presto and Python engines with unified job execution, governance, scripting variables and permission controls. Note last release tag `release-1.8.0` (Oct 17, 2025) while main commits continued to Dec 2026 — pin a tested commit and pilot.
- **[Apache Livy](https://github.com/apache/livy)** (`apache`) 🌍 🧪 🟢 🏠 — 2026-05-20 毕业为 ASF 顶级项目，12 月仍在合并安全补丁: REST interface for submitting and managing Apache Spark batch jobs and interactive shared Spark contexts (multi-user impersonation, YARN/local support) — practical bridge when notebooks, BI tools or internal web apps must drive remote Spark without bundling Spark libraries locally. Installs come via official project release channels (GitHub mirror has no GitHub release tags); pin a reviewed build.
- **[Apache DataFusion](https://github.com/apache/datafusion)** (`apache`) 🌍 ⭐ 🟢 🏠 — High-performance native Rust SQL/DataFrame query engine built on Apache Arrow (`56.1.0` tag verified, active Jan 1) — extensible, embeddable engine for building custom lakehouse/query services in Rust without a JVM runtime.
- **[DataFusion Comet](https://github.com/apache/datafusion-comet)** (`apache`) 🧪 🟢 🏠 — Native Spark SQL accelerator (`1.3.0` Dec 21, active Dec 31; Apache DataFusion subproject): offloads supported Spark SQL/DataSource operators to Rust DataFusion + Arrow — near drop-in CPU efficiency boost for Spark lakehouse ETL; test fallback behavior and operator coverage on your SQL first.
- **[DataFusion Ballista](https://github.com/apache/datafusion-ballista)** (`apache`) 🧪 🟢 🏠 — Distributed SQL/DataFrame execution engine built on DataFusion and Arrow Flight (`56.0.0` Dec 20, active Dec 30) — lightweight Rust-native distributed compute cluster alternative to heavy JVM Spark stacks for elastic deployments (fast-moving version train, pilot).
- **[Apache Spark](https://github.com/apache/spark)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 general distributed analytics & DataFrame/SQL engine (`v4.3.0` tag verified in git tags, active Dec 31; Apache publishes tags rather than GitHub Releases objects) — heavy batch ETL, large-scale feature engineering and lakehouse table maintenance.
- **[Apache Flink](https://github.com/apache/flink)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 stateful stream-processing engine (`release-2.4.0` tag in git tags, active Dec 31) — event-time processing, stateful transformations and real-time feature pipelines for latency-sensitive agents.

**Shuffle & native engine acceleration (大型湖仓作业稳定性/降本层)**
- **[Apache Gluten](https://github.com/apache/gluten)** (`apache`) 🌍 🧪 🟢 🏠 — 2026-02 毕业为 ASF 顶级项目: Middle layer offloading JVM Spark SQL operators to native engines (Velox / ClickHouse backends) (`v1.8.0` Dec 8, active Jan 1) — speeds up Spark lakehouse ETL and cuts CPU/GPU resource cost by bypassing Java serialization/GC on supported operators; test native-library compatibility and fallback rates per query.
- **[Apache Celeborn](https://github.com/apache/celeborn)** (`apache`) 🇨🇳 🧪 🟢 🏠 — 阿里起源，2024-03 毕业为 ASF 顶级项目: Elastic **remote shuffle and intermediate-data service** for Spark, Flink and MapReduce (`v0.7.0` Aug 2026 tag, active commits Jan 1) — moves shuffle data off worker local disks into a dedicated elastic service, preventing local disk exhaustion, fetch failures and stragglers on Kubernetes/Spot fleets. Very relevant for 2027 enterprise K8s lakehouse rollouts; pre-1.0 tag so pilot on a job group first.
- **[Apache Uniffle](https://github.com/apache/uniffle)** (`apache`) 🇨🇳 🧪 🟢 🏠 — 腾讯起源，2025-02 毕业为 ASF 顶级项目: General-purpose **Remote Shuffle Service** for big-data engines (`v0.10.0` tag, main commits Dec 25, 2026) — remoteizes shuffle storage to decouple compute from local storage and cut network/disk pressure — main peer to Celeborn; evaluate one (not both) for your Spark workload.

**On-prem Hadoop lake foundations & BI consumption · 本地 Hadoop 湖仓基础与 BI 消费**
- **[Apache Hive](https://github.com/apache/hive)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 SQL-on-Hadoop system and **Hive Metastore** service (`rel/release-4.2.1` git tag verified, active Dec 30) — even teams moving compute to StarRocks/Doris/Trino/Spark often keep a lightweight **standalone Hive Metastore** as the shared metadata catalog for Iceberg/external tables — deploy Metastore separately from legacy HiveServer2 query workloads where needed.
- **[Apache Hadoop](https://github.com/apache/hadoop)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 HDFS + **YARN** cluster resource management foundation (`hadoop-3.4.x` and `hadoop-3.5.0` official `downloads.apache.org` release directories verified; active commits Dec 31) — keep as substrate for established on-prem HDFS/YARN Spark/Flink/Hive estates; for greenfield cloud/K8s builds prefer S3 object storage + Kubernetes schedulers over running new HDFS NameNode/DataNode ops.
- **[Apache HBase](https://github.com/apache/hbase)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 distributed wide-column NoSQL database on HDFS/Ozone (`rel/3.0.0` — 3.0.0 release Aug 6, 2026, commits Dec 31) — millisecond key-value point lookups over massive datasets on top of lake-adjacent storage; complements OLAP warehouses for online feature/item serving.
- **[Apache Impala](https://github.com/apache/impala)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 native C++ MPP SQL query engine for Hadoop/Iceberg (`4.5.3` Oct 6, 2026, active Dec 30) — low-latency interactive SQL without JVM query startup on existing Cloudera/HDFS/Iceberg deployments; compare against Trino/StarRocks for greenfield non-Cloudera builds.
- **[Apache Superset](https://github.com/apache/superset)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 enterprise data visualization and SQL exploration platform (`6.1` app release line verified via GitHub `releases/latest`, daily commits Jan 1) — the standard open-source **BI dashboard and ad-hoc SQL layer** on top of StarRocks, Doris, ClickHouse, Trino and PostgreSQL lakehouse endpoints — completes the consumption side of the lakehouse stack.

> ⚠️ **Legacy / archived scheduler names (untagged — do not adopt new):** [Apache Oozie](https://github.com/apache/oozie) GitHub mirror is **archived** (read-only) and [Azkaban](https://github.com/azkaban/azkaban) has had no default-branch commits since Aug 2023 (last release tag from 2021) — legacy Hadoop schedulers only; migrate new jobs to Airflow, DolphinScheduler, Dagster or Prefect below. [Apache Tez](https://github.com/apache/tez) remains active (Dec 2026 commits) as Hive's DAG execution engine on Hadoop, but is a Hive component dependency rather than something CAIO teams pick standalone.
**Ingestion, CDC, streaming & workflow orchestration · 数据集成、CDC、流处理与调度**
- **[Apache Kafka](https://github.com/apache/kafka)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 durable event-streaming standard (`4.4.0` git tag verified; Kafka uses git tags rather than GitHub Releases API objects) — decouples OLTP CDC, application events and real-time feature/RAG-update pipelines. Clean open alternative after Redpanda's source retreat (below).
- **[Apache Pulsar](https://github.com/apache/pulsar)** (`apache`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 pub-sub messaging and streaming platform (`v5.0.2` Dec 22, 2026) — native multi-tenancy, built-in geo-replication and tiered storage; evaluate when those fit better than Kafka's partition model.
- **[Debezium](https://github.com/debezium/debezium)** (`debezium`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 log-based **change data capture (CDC)** standard — turns WAL/binlog changes from Postgres, MySQL and other sources into event streams so downstream warehouses, vector indexes and agent memory stay incremental rather than full-rebuilt.
- **[Apache SeaTunnel](https://github.com/apache/seatunnel)** (`apache`) 🇨🇳 ⭐ 🟢 🏠 — Apache-2.0 batch/stream data integration platform (`3.1.0` Nov 17, active Dec 31) with wide source-to-sink connectors — practical ETL/ELT backbone for moving enterprise DB/SaaS data into warehouses and RAG pipelines.
- **[Flink CDC](https://github.com/apache/flink-cdc)** (`apache`) 🇨🇳 🧪 🟢 🏠 — Apache-2.0 streaming integration pipelines built on Flink (`release-3.7.0` Oct 2026, active Dec 31) — YAML-defined whole-database CDC with automatic schema evolution into downstream stores (Paimon/Iceberg/Doris/StarRocks); strong real-time alternative to bespoke sync scripts.
- **[Airbyte](https://github.com/airbytehq/airbyte)** (`airbytehq`) 🌍 🧪 🟡 🏠 ⚠️ — Broad-connector ELT data movement platform for SaaS/API/DB ingestion into warehouses and data stacks (active commits Dec 2026). ⚠️ **License check:** root `LICENSE` file is **Elastic License 2.0** (ELv2 — source-available, *not OSI*; README also shows MIT badges for certain components — verify each connector directory's license). Internal self-host allowed; **cannot offer as a competing hosted/managed service** under ELv2 — hence `🟡`, not `🟢`.
- **[dbt (dbt OSS source repo)](https://github.com/dbt-labs/dbt)** (`dbt-labs`) 🌍 ⭐ 🟢 🏠 ⚠️ — repository redirects from `dbt-labs/dbt-core`: Repository `main` holds the **Apache-2.0 source code of the Rust rewrite of dbt v2** (`dbt OSS`; legacy Python v1 lives on the `1.latest` branch; `v2.0.15` tag Dec 3). ⚠️ Vendor's recommended prebuilt `dbt` binary (formerly Fusion) mixes in **proprietary features under the dbt Product License Agreement** — free local installation is **not** open source. For pure OSS compliance, build from this Apache source (`dbt OSS`) or pin v1 `1.latest` Python `dbt-core` after review.
- **[Apache NiFi](https://github.com/apache/nifi)** (`apache`) 🌍 ⭐ 🟢 🏠 — Visual dataflow automation, routing and ingestion platform (`rel/nifi-2.13` release line Dec 2026, active Dec 29) — drag-and-drop processor flows with **built-in fine-grained data provenance**, backpressure and prioritization — strong enterprise edge/file/API/log ingestion where end-to-end data lineage and replayability are audited.

> ⛔ **Redpanda — closed-source pivot / archived repo (untagged reference):** [redpanda-data/redpanda](https://github.com/redpanda-data/redpanda) was **archived Nov 12, 2026** (read-only). Starting with **26.3.1** and the R2 engine, Redpanda Streaming/Operator are **no longer source-available** and moved to the non-OSI *Redpanda Community Edition License* (free tier capped at **50 total CPU cores per organization** per vendor terms/reports; upgrades above cap restricted). Existing users can stay on pinned pre-closure releases at their own security-update risk, but new open-source stream-processing builds should choose **Apache Kafka**, **Pulsar** or Flink/SeaTunnel above.

**Scheduling — three distinct layers (别把「调度」混为一谈) · 业务调度、流任务控制面与算力调度**

> Many lakehouse failures come from confusing three different schedulers. Buy/build all three explicitly, not one giant tool pretending to be all three:
> 1. **Business DAG / workflow orchestration** (Airflow, DolphinScheduler, Dagster, Prefect): decides *what runs in what order, when, and on failure* across SQL/ETL/ML tasks.
> 2. **Streaming job control plane** (StreamPark): deploys, upgrades, monitors and manages checkpoints/savepoints of long-running Flink/Spark streaming jobs — 7×24 daemon lifecycle, not cron DAGs.
> 3. **Cluster resource & admission scheduling** (YARN, Volcano, Kueue, YuniKorn): decides *which node and how many CPUs/GPUs get allocated at once* — gang scheduling and queue quotas that prevent distributed jobs from half-starting and deadlocking on a Kubernetes cluster.

**Layer 1 — Business DAG & workflow schedulers · 业务工作流调度**
- **[Apache Airflow](https://github.com/apache/airflow)** (`apache`) 🌍 ⭐ 🟢 🏠 — De-facto Apache-2.0 batch workflow/DAG scheduler (`3.4.1` Dec 14, 2026) — Python-defined code-as-workflows, retries, backfills, dependency visibility and huge operator ecosystem (Spark/Flink/K8s operators). Pick for engineering-led, Git-versioned pipeline teams.
- **[Apache DolphinScheduler](https://github.com/apache/dolphinscheduler)** (`apache`) 🇨🇳 ⭐ 🟢 🏠 — 中国起源 ASF 顶级项目: Visual distributed DAG scheduling and data orchestration platform (`3.4.3` Sep 6, 2026, active commits Jan 1): drag-and-drop workflow DAGs, tenant/worker-group isolation, distributed retries, alerting and rich task plugins (SQL, Spark, Flink, SeaTunnel, Shell, Python, HTTP) — **top visual scheduler choice for Chinese enterprise data teams** that want a self-hosted web console over code-only Airflow.
- **[Dagster](https://github.com/dagster-io/dagster)** (`dagster-io`) 🌍 🧪 🟢 🏠 — Apache-2.0 **asset-centric** data orchestrator (`1.13` line Dec 30) — models tables/datasets as first-class assets with lineage and freshness checks rather than only task DAGs; strong fit when RAG corpus freshness is a product SLO.
- **[Prefect](https://github.com/PrefectHQ/prefect)** (`PrefectHQ`) 🌍 🧪 🟢 🏠 — Apache-2.0 Python-native workflow orchestration (`3.10.0` Dec 30, 2026) — dynamic Python pipelines with less DAG boilerplate than classic Airflow; verify self-hosted server deployment terms when scaling enterprise features.

**Layer 2 — Streaming job development & operations control plane · 流计算任务管控**
- **[Apache StreamPark](https://github.com/apache/streampark)** (`apache`) 🇨🇳 🧪 🟢 🏠 — 2025-01 毕业为 ASF 顶级项目: Open control plane for real-time data applications (Flink & Spark streaming jobs): project build, job submit/deploy, savepoint lifecycle, Kubernetes/YARN deployment modes and job monitoring — the production operations console for 7×24 stream pipelines rather than a batch cron scheduler. ⚠️ Last tagged release `v2.1.7` dates to Nov 2025 while main commits continued to Dec 2026 — pin a tested build or internal build commit for production pilots.

**Layer 3 — Cluster resource, gang & admission scheduling · 集群资源与算力准入调度**
- **[Volcano](https://github.com/volcano-sh/volcano)** (`volcano-sh`) 🌍 ⭐ 🟢 🏠 — CNCF 项目, non-ASF: Apache-2.0 cloud-native **batch system for Kubernetes** (`v1.16.1` Nov 26, active Dec 31): gang scheduling (all-or-nothing pod allocation), job queues, fair-share, priority/preemption and topology-aware bin-packing — prevents half-launched distributed Spark/Flink/AI jobs from holding partial GPU/CPU resources and deadlocking. Production scheduler on K8s for mixed batch + AI lakehouse fleets.
- **[Kueue](https://github.com/kubernetes-sigs/kueue)** (`kubernetes-sigs`) 🌍 🧪 🟢 🏠 — Kubernetes SIG, non-ASF: Kubernetes-native **job queueing and admission control** (`v0.21.2` Dec 17, active Jan 1): cluster-wide resource flavors, quotas, borrowing/lending and cohort sharing — sits above kube-scheduler as a fair quota/queue layer rather than replacing node placement; pre-1.0 `v0.21` tag so pilot with defined API version.
- **[Apache YuniKorn](https://github.com/apache/yunikorn-core)** (`apache`) 🌍 🧪 🟢 🏠 — ASF 顶级项目: Fine-grained resource scheduler for **Kubernetes and YARN** (`v1.11` tag line, active commits Dec 30, 2026): hierarchical queues, fair sharing, gang scheduling and placement constraints — natural migration path for teams used to YARN capacity-queue semantics wanting them on Kubernetes without maintaining YARN daemons.
- **YARN cross-reference:** on existing Hadoop clusters the capacity/fair scheduler lives in [Apache Hadoop](#21--data--databases-warehouses-lakes--data-engineering) YARN above — consolidate queues there rather than running a second cluster-wide scheduler on the same nodes.

**Metadata, lineage & data quality · 元数据、血缘与数据质量**
- **[OpenMetadata](https://github.com/open-metadata/OpenMetadata)** (`open-metadata`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 metadata, business glossary, classification, column lineage and data-observability platform (`2.1` release line Dec 2026) — practical governance & PII-ownership layer between raw data and what AI agents are allowed to query.
- **[DataHub](https://github.com/datahub-project/datahub)** (`datahub-project`) 🌍 ⭐ 🟢 🏠 — LinkedIn-origin: Apache-2.0 data & AI asset context/catalog platform (`v1.10.0` Dec 11) — rich metadata graph, domains and ownership across tables, dashboards, pipelines and models. Choose OpenMetadata **or** DataHub as your canonical catalog, not both long-term.
- **[OpenLineage](https://github.com/OpenLineage/OpenLineage)** (`OpenLineage`) 🌍 ⭐ 🟢 🏠 — Linux Foundation project: Apache-2.0 open standard and client libraries for runtime dataset/job lineage (`1.56.0` Dec 30) — emits lineage from Airflow/Spark/Flink/dbt into your catalog so you can prove which dataset version produced a model or agent answer.
- **[GX Core (Great Expectations)](https://github.com/fivetran/great_expectations)** (`fivetran`) 🌍 ⭐ 🟢 🏠 — redirects from `great-expectations/great_expectations`: Apache-2.0 data-quality expectation suites (`v1.25.0` Nov 12, commits Dec 15): executable data contracts/checks before loading raw or agent-cleaned tables into a warehouse or RAG index. Repository now lives in Fivetran's org — pin OSS GX Core and check vendor Cloud feature boundaries.
- **[Pandera](https://github.com/unionai-oss/pandera)** (`unionai-oss`) 🌍 ⭐ 🟢 🏠 — MIT lightweight DataFrame schema and statistical validation (`v0.37.1` Dec 17, active Dec 30) — fail CI on type/null/range/distribution drift in Python feature pipelines before bad features reach training or retrieval.

**AI data engineering, features, labeling & synthetic data · AI 数据工程、特征、标注与合成数据**
- **[Polars](https://github.com/pola-rs/polars)** (`pola-rs`) 🌍 ⭐ 🟢 🏠 — MIT Rust multi-threaded DataFrame/query engine with Python bindings (`py-2.2` line Nov 2026, commits Dec 31) — fast, low-memory cleaning, joins and feature transformation on single/multi-core nodes; pair with DuckDB for SQL-heavy steps.
- **[Hugging Face Datasets](https://github.com/huggingface/datasets)** (`huggingface`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 standard loader/streaming library for ML datasets (`v5.2.0` Nov 2026) — bridges corpus sources on Hugging Face Hub or local S3/Parquet to §02 fine-tuning pipelines. ⚠️ Code is Apache-2.0, **each dataset card's data license is separate** — check before commercial fine-tuning.
- **[Daft](https://github.com/Eventual-Inc/Daft)** (`Eventual-Inc`) 🌍 🧪 🟢 🏠 — Apache-2.0 distributed multimodal data engine (`v0.7` line Oct 2026, commits Nov) — DataFrame/SQL pipelines natively over images, video, audio and PDFs with Ray/S3 execution — useful for preparing multimodal RAG corpora and vision/audio fine-tuning sets from object storage.
- **[Feast](https://github.com/feast-dev/feast)** (`feast-dev`) 🌍 ⭐ 🟢 🏠 — LF AI & Data origin: Apache-2.0 de-facto open **feature store** (`v0.69.0` Dec 4, active Jan 1) — defines features once to generate point-in-time-correct training sets and low-latency online serving features, eliminating training/serving skew in ML/agent features.
- **[Label Studio](https://github.com/HumanSignal/label-studio)** (`HumanSignal`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 open multi-type data labeling tool (text, image, audio, video, PDF — `1.23` line active Dec 30) — build domain ground-truth sets, human-eval labels and preference pairs (DPO/RLHF §02) inside your perimeter.
- **[FiftyOne](https://github.com/voxel51/fiftyone)** (`voxel51`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 dataset curation, visualization and model-error slicing toolkit for visual/multimodal data (`v1.22` line, active Dec 16; commercial Teams/Enterprise features separate) — find label errors, duplicates and data drift before spending GPU budget on bad samples.
- **[Mostly AI (Synthetic Data SDK)](https://github.com/mostly-ai/mostlyai)** (`mostly-ai`) 🌍 🧪 🟢 🏠 — **Apache-2.0** synthetic tabular/relational data generator (`6.3.2` Dec 3, active) — generate synthetic development/test datasets without copying raw production customer rows into non-prod environments (still run §12 privacy/re-identification checks).

> ⚠️ **Source-available BSL / ELv2 watch & maintenance notes (untagged — review before choosing):**
> - [SDV](https://github.com/sdv-dev/SDV) — popular tabular synthetic-data library, but its current `LICENSE` is **Business Source License 1.1 (non-OSI)** prohibiting use as a *Synthetic Data Service* (converts to MIT four years after release). Above we list Mostly AI as the pure Apache-2.0 alternative.
> - [SurrealDB](https://github.com/surrealdb/surrealdb) — multi-model document/graph DB under **BSL 1.1** (explicitly "not an Open Source license" until change date; Additional Use Grant bars operating it as a **Database Service**).
> - [Materialize](https://github.com/MaterializeInc/materialize) — live SQL incremental view engine often pitched as a real-time context layer for agents; **BSL 1.1** with specific additional-use conditions and change license to Apache in 2031 — verify non-production/service scope before adopting.
> - [Soda Core](https://github.com/sodadata/soda-core) — data contracts/quality engine; root `LICENSE` is now **Elastic License 2.0** (source-available, not OSI) — GX Core or Pandera above are pure-permissive alternatives.
> - [Alluxio](https://github.com/Alluxio/alluxio) and [Argilla](https://github.com/argilla-io/argilla) — both Apache-2.0, but releases/commits have slowed markedly (Alluxio last release `v2.9.4` Jun 2024, last main commit Sep 2026; Argilla last main commit Aug 2025). Prefer verified Ceph/S3 native caching paths and Label Studio/FiftyOne above for new rollouts.

> **Community & capability building (社区学习资源 — not software adoption entries, no license/maturity tags):**
> - **[Datawhale](https://github.com/datawhalechina)** (`datawhalechina`, 🇨🇳) — 中国开源数据与 AI 学习社区（155 个公开仓库，2018 年成立），**不是数据库或数据平台厂商**，因此不挂数据库采用标签。适合作为企业内部数据与 AI 人才培养的中文免费教材库：数据/RAG 方向可看 [all-in-rag](https://github.com/datawhalechina/all-in-rag)（RAG 全栈实战）与 [llm-universe](https://github.com/datawhalechina/llm-universe)，微调部署实践看 [self-llm](https://github.com/datawhalechina/self-llm)，底层原理看 [happy-llm](https://github.com/datawhalechina/happy-llm) / [hello-agents](https://github.com/datawhalechina/hello-agents)。教材内容活跃更新（截至 2026-12/2027-01），内部引用或二次分发课件/代码前请单独查看各子仓库 LICENSE。

> 🔗 Adjacent links: vector-first indexes and RAG engines live in [§10](#10--rag--knowledge-base--data-processing) (`Milvus`, `Qdrant`, `pgvector`, `RAGFlow`); agent memory backends in §10 (mem0, Hindsight); Air-gap offline model + pgvector starter stack in [§16](#16--private--xinchuang--edge-deployment); cyber-SOC telemetry data plane (`OpenSearch`) and threat-intel sharing (`MISP`) in [§12](#12--security-red-teaming--aiagent-defense). Default data-stack exit triggers and MinIO migration planning are in the [Data adoption card](docs/adoption-cards/06-data-platform.md).


## 22 · 3D, Media & Creative Production

> **Adoption logic:** two very different tracks sit in creative software:
> - **Mature production tools** (Blender, GIMP, Krita, OBS, FFmpeg): decades of production use and enormous plugins, mostly **GPL/copyleft (`🔴`)** — a critical distinction for CAIOs is that **GPL on the tool does not put your rendered images, videos, models or designs under GPL** (only redistributed/modified software binaries and linked derivative code carry copyleft).
> - **Clean-room & AI-native newcomers** (ArtCraft Crafting Apps, TRELLIS / Hunyuan 3D generation): permissive MIT/Apache code licenses (huge procurement appeal) or open-weight 3D generation, **but** several carry upstream self-declared `early alpha` / `early development` status, and model weights often have custom territory/MAU terms. Treat them as pilot/watch with scoped outputs, never as proven CAD/asset truth on day one.
> 引入逻辑：创意工具分两类 —— **成熟生产工具**（Blender/GIMP/OBS/FFmpeg 多为 GPL，但 GPL 只约束软件二进制分发，不约束你做出的图像/视频/模型版权）；**洁净室重写与 AI 原生新秀**（ArtCraft 系列、AI 3D 生成）许可干净却常处早期阶段，权重许可另算。企业用法：成熟软件承载正式产出，新秀用于可隔离的非核心场景试点；给 Agent 接入时用 `bpy`、Python 脚本或白名单 MCP，禁止无审批自动覆盖原稿。

> 🧱 **Quick stack · 快速选型**：3D 建模/动画/批量渲染 Blender + Python `bpy`；3D 场景跨软件交换 OpenUSD；Web 三维/数字孪生前台 three.js（或 Babylon.js）；实景三维重建 COLMAP + gsplat；平面/UI/流程图 Penpot（自托管）+ draw.io + Excalidraw；培训视频制作 OBS 录制 + Kdenlive 剪辑 + FFmpeg 转码（纯内部使用选默认 LGPL 构建，勿混 `--enable-gpl` 后对外发二进制）。

**3D DCC, rendering & scene interchange · 三维建模、渲染与场景标准**
- **[Blender](https://github.com/blender/blender)** (`blender`) 🌍 ⭐ 🔴 🏠 ⚠️ — GitHub 为官方只读镜像 — De-facto open-source 3D creation suite for modeling, rigging, animation, simulation and Cycles/EEVEE rendering (official download server lists Blender `5.3.1` Dec 8, 2026 and `5.2.6` Dec 15, 2026 builds). LICENSE explicitly states Blender is available **only under GNU GPL** (`🔴` for software redistribution) — **but `.blend` files and rendered models/images belong to their creators, not the GPL**. Scriptable via `bpy` Python for automated asset/marketing pipelines; legal review before redistributing modified binaries or bundling non-GPL-compatible add-ons.
- **[OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)** (`PixarAnimationStudios`) 🌍 ⭐ 🟡 🏠 — Pixar's Universal Scene Description (`v26.11` tag line, active Dec 24) — composable scene graphs, assets, materials and layout layers that let different 3D DCC tools, renderers and digital-twin apps collaborate on one scene without destructive format conversions. **License is not plain Apache-2.0**: `LICENSE` uses **Tomorrow Open Source Technology License 1.0** (modified only in Section 6 trademark terms — verified) -> `🟡` non-standard permissive variant; legal read once for enterprise-wide standardization.
- **[Open3D](https://github.com/isl-org/Open3D)** (`isl-org`) 🌍 ⭐ 🟢 🏠 — MIT 3D data-processing library (`v0.20.0` release line, active Dec 13; raw `LICENSE` is plain MIT despite SPDX `NOASSERTION`) — point-cloud registration, mesh processing, reconstruction and 3D ML primitives for scan-to-BIM / factory digitization preprocessing.
- **[trimesh](https://github.com/mikedh/trimesh)** (`mikedh`) 🌍 ⭐ 🟢 🏠 — Lightweight MIT Python library for loading, inspecting and transforming triangle meshes (`5.2.6` Dec 21) — ideal for scripted 3D asset cleanup, bounding-volume checks and format conversion before rendering or 3D printing.
- **[PyVista](https://github.com/pyvista/pyvista)** (`pyvista`) 🌍 ⭐ 🟢 🏠 — MIT Python 3D plotting and mesh-analysis wrapper over VTK (`v0.49` line, active Jan 1) — fast scriptable mesh inspection and engineering result rendering without writing C++ OpenGL code.

**Web 3D, digital twins & spatial reconstruction · Web 三维、数字孪生与实景重建**
- **[three.js](https://github.com/mrdoob/three.js)** (`mrdoob`) 🌍 ⭐ 🟢 — MIT JavaScript 3D library for the browser (`r188` Dec 21, active Jan 1) — default web technology for internal digital-twin viewers, 3D product configurators and factory/plant spatial dashboards; pair with OpenUSD/glTF conversion pipelines behind an internal asset host.
- **[Babylon.js](https://github.com/BabylonJS/Babylon.js)** (`BabylonJS`) 🌍 ⭐ 🟢 — Apache-2.0 browser 3D engine (`9.40` release line Dec 14) — strong alternative to three.js when you want built-in physics, PBR materials and game-engine-style scene tooling (pick one per frontend team, not both in one app).
- **[COLMAP](https://github.com/colmap/colmap)** (`colmap`) 🌍 ⭐ 🟢 🏠 — Structure-from-Motion and Multi-View Stereo pipeline for turning overlapping site/facility photos into point clouds and meshes (`4.2.1` Sep release tag, active Dec 30; library `LICENSE` is BSD-3-Clause — note the upstream warning that third-party build dependencies have their own licenses). Pairs with gsplat or Blender for facility as-built documentation.
- **[gsplat](https://github.com/nerfstudio-project/gsplat)** (`nerfstudio-project`) 🌍 🧪 🟢 🏠 — Apache-2.0 CUDA-accelerated Gaussian Splatting rasterization library (main commits active Dec 31, 2026) — fast 3D radiance-field training/rendering for photorealistic site capture, museum/space digitization and visual training environments; last tagged release `v1.5.3` predates recent commits, so pin a tested commit.

> ⚠️ **Low-activity 3D notes (untagged):** [nerfstudio](https://github.com/nerfstudio-project/nerfstudio) is Apache-2.0 but last main commit was July 2025 and last release `v1.1.5` Nov 2024 — for Gaussian splatting prefer `gsplat` above over a fresh `nerfstudio` stack. Older [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) stalled in Oct 2025 (use 2.1 below); [TripoSR](https://github.com/VAST-AI-Research/TripoSR) MIT last main commit June 2026 — track only.

**AI 3D asset generation · AI 三维生成（原型道具 vs 工程 CAD 要分清）**
- **[Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1)** (`Tencent-Hunyuan`) 🇨🇳 🧪 🔴 🏠 ⚠️ — High-fidelity image-to-3D generation pipeline producing textured 3D meshes for game/film/e-commerce prop prototyping (active Dec 22, 2026). ⚠️ **`🔴` Tencent Hunyuan 3D 2.1 Community License**: `LICENSE` explicitly states the agreement **does not apply in the EU, UK and South Korea** (territory restriction), carries additional commercial terms including a **>1 million MAU** threshold clause and non-automated-high-stakes-use restrictions — global enterprise legal review is mandatory before commercial asset use (generated meshes still need human topology/UV check for production).
- **[TRELLIS.2](https://github.com/microsoft/TRELLIS.2)** (`microsoft`) 🌍 👀 🟢 — 代码仓库 MIT: Microsoft's native structured-latent 3D generation codebase (MIT repo `LICENSE`; sibling first-gen [TRELLIS](https://github.com/microsoft/TRELLIS) has commits through Oct 2026). Tagged `👀` because `TRELLIS.2` last default-branch commit is **June 5, 2026** and it has no tagged GitHub releases — verify Hugging Face checkpoint weight terms and current community forks before piloting. Useful for visual concept models, **not** dimensionally verified mechanical parts.

**ArtCraft clean-room creative apps (ArtCraft 家族 — 代码许可干净、阶段极早期)**
- **[VectorCraft](https://github.com/storytold/vectorcraft)** (`storytold`) 🌍 🧪 🟢 🏠 — ArtCraft 团队 — Pure Rust clean-room vector-art editor, dual `LICENSE-MIT` / `LICENSE-APACHE`; README badge states **"in active development"** (not GA) — clean permissive alternative worth piloting for non-critical internal vector illustrations, not replacing production print assets without proof tests.
- **[PhotoCraft](https://github.com/storytold/photocraft)** (`storytold`) 🌍 👀 🟢 🏠 — ArtCraft 团队 — Pure Rust clean-room photo editor (dual MIT / Apache-2.0). Tagged `👀` Watch despite huge community interest because the README explicitly warns **"Status: early alpha"** and details unfinished areas — do not standardize creative teams on alpha image editors without a GIMP/Krita fallback.

> 📚 **Other ArtCraft sibling creative apps (untagged — same dual MIT/Apache code licenses, early stage):** [ArtCraft engine](https://github.com/storytold/artcraft), [LightCraft](https://github.com/storytold/lightcraft) (non-destructive photo), [EffectCraft](https://github.com/storytold/effectcraft) (motion graphics/compositing), [FigCraft](https://github.com/storytold/figcraft) (UI/prototyping), [DesignCraft](https://github.com/storytold/designcraft) (page layout), [TextureCraft](https://github.com/storytold/texturecraft) and [MaterialCraft](https://github.com/storytold/materialcraft) (3D textures/materials), [SoundCraft](https://github.com/storytold/soundcraft) (audio) and [AniCraft](https://github.com/storytold/anicraft) (2D animation). Each carries its own `LICENSE-MIT`/`LICENSE-APACHE` plus separate brand/asset attribution notices — evaluate individually for specific pilot tasks, never assume feature parity with Adobe suites from star counts.

**2D design, UI, vector & collaborative graphics · 平面、UI、矢量与协作白板**
- **[Penpot](https://github.com/penpot/penpot)** (`penpot`) 🌍 ⭐ 🟡 🏠 — Open-source UI/product design and prototyping platform (Figma alternative) with self-hosted deployment (`2.19` release line Dec 29, active) — **Mozilla Public License 2.0** (`🟡` file-level copyleft — modifications to MPL-covered files require source disclosure on distribution, internal enterprise design work is fine). Standardize on Penpot for clean vendor-neutral design-system collaboration without per-seat closed SaaS.
- **[draw.io / diagrams.net](https://github.com/jgraph/drawio)** (`jgraph`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 browser/desktop diagramming editor (`v33` line Dec 23) — flowcharts, network topologies and architecture diagrams that can be self-hosted internally so confidential system diagrams never touch external diagram SaaS.
- **[Excalidraw](https://github.com/excalidraw/excalidraw)** (`excalidraw`) 🌍 ⭐ 🟢 🏠 — MIT hand-drawn-style collaborative whiteboard — fast workshop sketching, system design whiteboards and internal runbook diagrams; run locally/self-hosted for confidential whiteboard content.
- **[GIMP](https://github.com/GNOME/gimp)** (`GNOME`) 🌍 ⭐ 🔴 🏠 — 官方 GitLab 的只读镜像，活跃至 2027-01: Raster image editing, retouching and graphic production (`LICENSE` covers GPL application core **plus an explicit script/plugin interface exemption** that prevents scripts using `libgimp` from being forced under GPL — verified). `🔴` applies to redistributing modified GIMP binaries, not to internal graphic design or the images you produce.
- **[Krita](https://github.com/KDE/krita)** (`KDE`) 🌍 ⭐ 🔴 🏠 — 官方 GitHub 镜像 — GPL-3.0 digital painting, concept art, comic and texture-painting studio (active Jan 1) — strong free internal illustration/matte-painting tool for creative teams; internal artwork output unrestricted by GPL.
- **[Inkscape](https://gitlab.com/inkscape/inkscape)** (`inkscape`) 🌍 ⭐ 🔴 🏠 — 官方 GitLab 仓库 — GPL-licensed vector graphics / SVG editor for logos, technical illustrations and signage — links to **official GitLab repository** (the GitHub `inkscape/inkscape` mirror stopped receiving commits in March 2022 — do not clone that stale mirror for builds). Internal graphics output unrestricted.

**Audio/video & internal training media · 音视频与企业培训内容制作**
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** (`FFmpeg`) 🌍 ⭐ 🟡 🏠 ⚠️ — 官方镜像 — The core media transcode/mux/decode engine behind most video/audio pipelines (`LICENSE` verified: default is **LGPL-2.1+**, `🟡` tag reflects LGPL terms). ⚠️ Passing `--enable-gpl` (or combining GPL-3 components with `--enable-version3`) **changes the entire binary's license to GPL** — for redistributable enterprise appliances use a clean LGPL-configured build (and check external codec patents for commercial distribution; internal corporate transcoding is low risk).
- **[OBS Studio](https://github.com/obsproject/obs-studio)** (`obsproject`) 🌍 ⭐ 🔴 🏠 — GPL-2.0 live scene switching, screen recording and streaming studio (`33.1.0` Dec 29, 2026) — standard open tool for recording software demos, internal training courses and town-hall broadcasts offline.
- **[Kdenlive](https://github.com/KDE/kdenlive)** (`KDE`) 🌍 ⭐ 🔴 🏠 — 官方镜像 — GPL-3.0 non-linear video editor (MLT-based, active Jan 1) — multi-track video editing and captioning for internal training and marketing teams without seat-license subscriptions.
- **[Audacity](https://github.com/audacity/audacity)** (`audacity`) 🌍 ⭐ 🔴 🏠 — Audio recording/editing editor (`Audacity-4.0.2` Nov 2026 release, active Dec 31; `LICENSE` states GPL-3.0/GPL-2+ mix under GPL-3 -> `🔴`) — clean up voiceovers, narration and meeting audio for training assets.
- **[HandBrake](https://github.com/HandBrake/HandBrake)** (`HandBrake`) 🌍 ⭐ 🔴 🏠 — Batch video transcoding (`1.12.0` Dec 2026 release) — `LICENSE` states compiled HandBrake builds are **GPLv2**, and explicitly warns about fdk-aac/GPL incompatibility for distributed binaries — safe for local internal batch encoding, legal review before bundling into redistributed software.

---

## 23 · Industrial Design, CAD, CAE & Factory Systems

> **Adoption logic:** engineering and shop-floor software has a stricter bar than office tools — **dimensional accuracy, geometric kernel correctness and drawing/file fidelity come before star counts or AI demos**.
> 引入逻辑：工业软件核心不是「能不能画图/生成 3D」，而是**几何精度、参数约束与文件往返保真**。CADCraft 这类新工具因原生 MCP 和宽松许可非常适合 AI 辅助制图试点，但绝不未经验证覆盖主工程图；机械精密建模优先 FreeCAD/CadQuery/build123d/OCCT 这些经过长期验证的几何内核；产线控制优先确定性 PLC/SCADA 安全回路，Web HMI 只做监控与非安全联锁辅助。

> 🧱 **Quick stack · 快速选型**：脚本化参数机械零件 CadQuery / build123d（纯 Apache，最适合 AI 生成可测试代码）→ 桌面交互 FreeCAD（固定正式 release，不追 weekly 快照）；2D DXF 与 Agent 制图试点 CADCraft（MCP + 目录沙箱）；CAE 流体仿真 OpenFOAM / SU2 + ParaView 后处理；自研电路板 KiCad；工厂数据采集/看板 Node-RED + FUXA（HMI 监控只读隔离）。

**Clean-room software study & CADCraft · ArtCraft / Craft Anything 源流与 CADCraft**
- **[CADCraft](https://github.com/storytold/cadcraft)** (`storytold`) 🌍 🧪 🟢 🏠 ⚠️ — ArtCraft 团队，即 Craft Anything 同一家族的 CAD 应用: Pure Rust 2D drafting & 3D-capable CAD desktop + WebAssembly app (`LICENSE-MIT` OR `LICENSE-APACHE` dual — 宽松许可无 copyleft). **Key strength for AI integration:** ships a native **MCP stdio server** (`cadcraft-cli mcp`) plus `cadcraft-cli` (`info`/`convert`/`run`) and explicit `--automation-read-root` / `--automation-write-root` directory sandbox flags — an agent can inspect drawings, run command-line CAD operations and export SVG/PNG/DXF inside allowlisted folders. ⚠️ **Why `🧪` and not `⭐`:** upstream README badge states **"Status: early development"** — DXF read (R12–2018) / write (2000–2018) is the strongest path, but **DWG round-trip support is partial** (DWG 2018 write tested only on synthetic files per roadmap) and README explicitly warns **entities CADCraft does not model yet are NOT kept on save**. Never overwrite master DWGs from production vaults without testing on copies and diffing geometry/annotations in a proven CAD viewer.
- **[Craft Anything](https://github.com/storytold/craft-anything)** (`storytold`) 🌍 👀 🟢 🏠 ⚠️ — ArtCraft / CADCraft 同源工程: Pure Rust clean-room **software study and rebuild** engine: inspects how a target website, app or game behaves with real inspection tools, then drives a coding agent to build a fresh implementation and refine it against observations (dual `LICENSE-MIT` / `LICENSE-APACHE`). README explicitly tags it **"early alpha"** -> `👀` Watch. ⚠️ **IP / legal boundary:** CADCraft itself is built with clean-room principles and original assets, which is legitimate; pointing a rebuild engine at third-party commercial software can still trigger **EULA reverse-engineering bans, trade-secret contract claims, patent/design rights on UI/look-and-feel, copyright on non-functional expressive elements and trademark law** — use it on your own proprietary legacy tools or permissively licensed targets, never against commercial vendors without written legal sign-off.

**Parametric & mechanical CAD, kernels & scripted modeling · 参数化机械 CAD 与几何内核**
- **[FreeCAD](https://github.com/FreeCAD/FreeCAD)** (`FreeCAD`) 🌍 ⭐ 🟡 🏠 — De-facto open-source parametric 3D mechanical CAD (Sketcher constraints, PartDesign, assemblies, FEM paths — `LICENSE` LGPL-2.1 -> `🟡`). ⚠️ Production deployment rule: repository publishes frequent **`weekly-*` prerelease** tags alongside non-prerelease stable releases (`26.3` released Dec 3, 2026 in non-prerelease tags) — pin a **non-prerelease release** version across engineering workstations rather than weekly builds, and run template/STEP round-trip tests before upgrading.
- **[CadQuery](https://github.com/CadQuery/cadquery)** (`CadQuery`) 🌍 ⭐ 🟢 🏠 — Python parametric CAD scripting framework on OpenCascade (`LICENSE` Apache-2.0 verified, `v2.8` release line, active Dec 20) — build precise B-rep mechanical parts and export STEP/STL from plain Python code. **Best fit for LLM-generated CAD:** scripts are diffable, unit-testable and deterministic — ask a model to write/modify CadQuery code, then run geometric assertions (volume, bounding box, interference checks) in CI before any human sees a STEP file.
- **[build123d](https://github.com/build123d/build123d)** (`build123d`) 🌍 ⭐ 🟢 🏠 — 规范主仓由 `gumyr/build123d` 迁入: Apache-2.0 modern Python B-rep CAD modeling library on OpenCascade (`v0.15.0` Dec 18, active Dec 31) — clean builder/algebra API for sketches, extrusions, fillets and assemblies — strong second choice alongside CadQuery for code-first mechanical design and automated part families.
- **[OpenCascade OCCT](https://github.com/Open-Cascade-SAS/OCCT)** (`Open-Cascade-SAS`) 🌍 ⭐ 🟡 🏠 — Industrial-grade C++ 3D geometry kernel (`V8_0_2` Nov 2026 tag, active Dec 23; LGPL-2.1 terms in `LICENSE` -> `🟡`) — B-rep topology, boolean ops, fillets and STEP/IGES exchange underlying FreeCAD, CadQuery and build123d — choose directly only if building a custom C++ CAD/CAM or CAE geometry module.
- **[OpenSCAD](https://github.com/openscad/openscad)** (`openscad`) 🌍 ⭐ 🔴 🏠 — Declarative code-based solid 3D modeling (`GPL-2.0` with CGAL linking exception in `LICENSE` -> `🔴` for binary redistribution). Note GitHub's last non-prerelease tag is `openscad-2021.01` while commits run through Jan 2027 — official site publishes active snapshot builds, so pin a tested snapshot or self-build release commit internally.

**CAE, CFD, simulation & post-processing · 工程仿真与后处理**
- **[OpenFOAM (Foundation repo)](https://github.com/OpenFOAM/OpenFOAM-dev)** (`OpenFOAM`) 🌍 ⭐ 🔴 🏠 — OpenFOAM Foundation 仓库，官网 `openfoam.org`: De-facto open-source computational fluid dynamics (CFD) suite for heat transfer, fluid flow and multiphysics engineering (`COPYING` GNU GPL -> `🔴` software tag, main commits active Dec 31). Simulation result data is yours; GPL matters when redistributing modified solver binaries to customers. Keep solver clusters isolated on-prem with documented version images.
- **[SU2](https://github.com/su2code/SU2)** (`su2code`) 🌍 ⭐ 🟡 🏠 — Multiphysics and computational fluid dynamics simulation suite (`v8.6.0` Oct 2026 tag, active Dec 26; LGPL-2.1 `LICENSE` -> `🟡`) — strong aerodynamic analysis and shape-optimization tooling; LGPL gives easier linking boundary than GPL for custom pre/post-processors (review static vs dynamic linking with legal).
- **[ParaView](https://github.com/Kitware/ParaView)** (`Kitware`) 🌍 ⭐ 🟢 🏠 — BSD-3-Clause large-scale scientific visualization and simulation post-processing application — standard viewer for OpenFOAM, SU2, FEA and CAE field datasets; scriptable via `pvpython` so batch report images/animations can be generated in CI pipelines (Python automation counterpart: `PyVista` in §22).

**Electronics design automation (EDA) · 电路与 PCB 设计**
- **[KiCad](https://github.com/KiCad/kicad-source-mirror)** (`KiCad`) 🌍 ⭐ 🔴 🏠 — 官方活跃 GitHub 镜像 — Full electronic schematic capture and PCB layout suite (`10.0.9` release tag Dec 15, active Jan 1; **GPL** software -> `🔴`). Internal PCB/hardware product design has no copyleft cost on your boards or gerbers; note KiCad's symbol/footprint libraries carry permissive library exceptions — read library licensing terms only when redistributing or commercializing libraries themselves.

**Factory floor: SCADA, HMI, IoT & industrial integration · 工厂监控、HMI 与工业物联网**
- **[Node-RED](https://github.com/node-red/node-red)** (`node-red`) 🌍 ⭐ 🟢 🏠 — OpenJS Foundation: Apache-2.0 flow-based event-driven integration (`5.0.12` Dec 18) — cleanest permissive hub for wiring MQTT/Modbus/OPC-UA nodes into factory telemetry pipelines toward Kafka/§21 lakehouse or alerting — lock down the flow editor with authentication and treat third-party npm flow nodes as code dependencies with SBOM review.
- **[FUXA](https://github.com/frangoteam/FUXA)** (`frangoteam`) 🌍 🧪 🟢 🏠 ⚠️ — MIT web-based SCADA/HMI/Dashboard visualization (`v1.3.7` Dec 29, active Dec 30) — browser-based plant floor dashboards over Modbus TCP/RTU, OPC-UA, MQTT and Siemens S7 etc. Tag `🧪` and `⚠️`: use for **monitoring, OEE dashboards and non-safety supervisory views** — never let an unvalidated web HMI or an LLM agent sit directly inside emergency-stop, interlock or safety-critical closed-loop PLC logic.
- **[ThingsBoard](https://github.com/thingsboard/thingsboard)** (`thingsboard`) 🌍 ⭐ 🔴 🏠 ⚠️ — Feature-rich IoT platform (device registry, telemetry ingestion, rule chains and dashboards, `v4.4.2` line Dec 23). ⚠️ **Major license change — do not assume Apache-2.0**: root `LICENSE` shows **BSL (Business Source License)** for **version 4.4.0 or later** (older 4.3/earlier lines were Apache-2.0). Free production grant is restricted: commercial-purpose use capped at **≤100 total devices org-wide and no more than one server**, requiring a **free license key issued by ThingsBoard** and unmodified UI attribution (non-commercial ≤1,000 devices). Production beyond that requires commercial ThingsBoard licensing — hence `🔴` tag; prefer Node-RED/FUXA or MQTT brokers above for unencumbered industrial builds.

---

## 24 · ERP, CRM & Enterprise Management Systems

> **Adoption logic:** ERP/CRM licenses work differently from developer tools — **running GPL/LGPL/AGPL ERP internally inside your company is normally fine and costs $0 in license fees**; copyleft and commercial license fees bite when you **redistribute/sell modified software, operate a multi-tenant SaaS for external customers, white-label, or rely on proprietary Enterprise add-ons**. Choose by functional depth first, then verify `Community vs Enterprise` boundaries and country accounting/payroll localization.
> 引入逻辑：开源 ERP 在企业内部自用，GPL/LGPL 本身不产生授权费，真正的坑在于 ① Community 与 Enterprise 模块混用（Odoo 的部分核心功能只在付费版）；② 用 BSL/ELv2 工具替代财务系统却忽略用户数/托管限制；③ 财税/薪资本地化不合规；④ 让 AI Agent 直接过账或付款无人审。把开源 ERP 当「单据与账本底座」，把 §20/§08 Agent 当「带权限与审批的办事助手」。

> 🧱 **Quick stack · 快速选型**：追求免商业授权争议的一体化 ERP ERPNext (GPL-3) 或 Odoo Community (LGPL-3，注意只用社区模块则不加 EE)；需要嵌进自家商业产品、避开 copyleft 的 ERP 内核 Apache OFBiz（纯 Apache）；小微/服务团队轻量 ERP Dolibarr；CRM 看许可证洁癖选 Krayin (MIT)、AI 原生交互选 Twenty (`🔴` AGPL+EE)；HR 用 Frappe HRMS 或 OrangeHRM。财税科目表与法定报表必须按所在国准则验收。

**ERP, finance & supply-chain cores · 核心 ERP、财务与进销存**
- **[Odoo (Community)](https://github.com/odoo/odoo)** (`odoo`) 🌍 ⭐ 🟡 🏠 — Broad modular ERP suite (CRM, sales, purchase, inventory, manufacturing/MRP, accounting — Community repository `LICENSE` is **LGPL-3.0**, `🟡` verified). Tag `🟡` reflects LGPL + the ecosystem boundary: many advanced localization/manufacturing/accounting features and official upgrades ship only in the **proprietary Odoo Enterprise** tree — audit which installed addons are LGPL community vs proprietary EE before budgeting a "free Odoo" rollout. Active `main` development through Jan 1, 2027.
- **[ERPNext](https://github.com/frappe/erpnext)** (`frappe`) 🌍 ⭐ 🔴 🏠 — 印度团队，全球开源社区: Integrated open-source ERP (accounting, stock, manufacturing BOM/MRP, buying/selling, CRM, projects, asset management — built on the MIT Frappe framework; ERPNext app itself **`GPL-3.0`**, `🔴`) — single-license GPL model avoids Odoo's CE/EE feature split (`v16.64` Dec 30, daily commits). Internal company ERP usage carries no license fee; review GPL-3 only for external SaaS/redistribution.
- **[Apache OFBiz](https://github.com/apache/ofbiz-framework)** (`apache`) 🌍 ⭐ 🟢 🏠 — Pure **Apache-2.0** Java ERP framework plus ready business applications (accounting, manufacturing, order/party management — Apache TLP, active Dec 24) — the rare permissively licensed ERP base that can be embedded and extended inside **proprietary commercial enterprise products** without copyleft obligations; accept that building a tailored UX on OFBiz requires more Java engineering than turnkey ERPNext/Odoo.
- **[Dolibarr](https://github.com/Dolibarr/dolibarr)** (`Dolibarr`) 🌍 ⭐ 🔴 🏠 — Lightweight modular ERP & CRM (`24.0` release line Nov 2026, **GPL-3.0** `🔴`) — clean low-complexity option for SMEs, agencies and nonprofits needing invoicing, quotes, stock, contracts and supplier tracking without a multi-month SAP/Odoo implementation; PHP/MySQL stack easy to host on-prem.
- **[iDempiere](https://github.com/idempiere/idempiere)** (`idempiere`) 🌍 ⭐ 🔴 🏠 — `LICENSE.md` GPLv2: Community ERP built on OSGi modular Java and the Compiere/ADempiere lineage (`GPL-2.0` verified `LICENSE.md`, active Dec 23) — strong core financials, material management and multi-org accounting model; higher Java/OSGi administration overhead and smaller modern plugin marketplace than Odoo.

**Invoicing & service billing · 开票与账单**
- **[Invoice Ninja](https://github.com/invoiceninja/invoiceninja)** (`invoiceninja`) 🌍 ⭐ 🟡 🏠 ⚠️ — Invoicing, quotes, recurring billing, payments and project time tracking for service businesses (`v5.14` line Dec 2026). ⚠️ Root `LICENSE` is **Elastic License 2.0 (ELv2)** — source-available and **not OSI open source**: internal self-hosting for your business billing is allowed, but you may not offer it to third parties as a competing hosted/managed service or strip licensing notices (`🟡` per list Legend for ELv2; `⚠️` non-OSI).

> ⛔ **Finance license trap (untagged):** [Akaunting](https://github.com/Akaunting/akaunting) is not MIT — its current `LICENSE` is **Business Source License 1.1**, whose Additional Use Grant permits free production use only within tight limits (text restricts production to **no more than two users or one company / 1,000-invoice cap tiers**, plus bars operating an "Accounting Service"). Budget a commercial Akaunting license or use Dolibarr/ERPNext/Odoo Community instead of deploying Akaunting free in a finance department.

**CRM & customer relationships · 客户关系管理**
- **[Krayin](https://github.com/krayin/laravel-crm)** (`krayin`) 🌍 ⭐ 🟢 🏠 — Pure **MIT** CRM built on Laravel (`v2.2.9` Dec 28, active Dec 31; raw `LICENSE` plain MIT verified) — leads, organizations, persons, quotes and activities — the cleanest permissive-license CRM for deep customization or embedding into proprietary internal workflows without GPL/AGPL review.
- **[Twenty](https://github.com/twentyhq/twenty)** (`twentyhq`) 🌍 🧪 🔴 🏠 ⚠️ — Modern open CRM positioned as a Salesforce alternative designed for AI (custom objects, extensible API, `v2.77` release line Dec 30). License in root `LICENSE`: **mostly AGPLv3** with **commercial Enterprise files marked `/* @license Enterprise */`**, some MIT packages and a §7 additional permission tied to commercial subscriptions -> tag `🔴` and `🧪` — test self-hosted core against your sales process and have legal review any network-exposed modified deployment or Enterprise features before rollout.
- **[EspoCRM](https://github.com/espocrm/espocrm)** (`espocrm`) 🌍 ⭐ 🔴 🏠 — Lightweight modern CRM in PHP (leads, accounts, opportunities, cases — `10.1` line Dec 30, **AGPL-3.0** `🔴`) — fast to deploy and simpler to administer than full ERP; internal sales team use is unaffected by AGPL copyleft.
- **[SuiteCRM](https://github.com/SuiteCRM/SuiteCRM)** (`SuiteCRM`) 🌍 ⭐ 🔴 🏠 — Long-established open-source CRM for sales, marketing and support workflows (`AGPL-3.0` `🔴`, active commits through Dec 2026; official releases/tags on repository branches) — broad installed base for teams migrating off closed CRM suites that want classic CRM workflows (pin the major version branch explicitly — SuiteCRM 7 vs 8 architectures differ).

**Human resources & payroll · 人力资源与薪酬**
- **[Frappe HRMS](https://github.com/frappe/hrms)** (`frappe`) 🌍 ⭐ 🔴 🏠 — Open-source HR and payroll app on the Frappe framework (`GPL-3.0` `🔴`, `v16.62` Dec 30 active) — pairs naturally with ERPNext or runs standalone: employee records, onboarding, attendance, leave, appraisals and payroll runs. ⚠️ Payroll tax/statutory deductions depend on country-specific localization rules — pilot with your payroll provider/accountant before trusting statutory filings.
- **[OrangeHRM](https://github.com/orangehrm/orangehrm)** (`orangehrm`) 🌍 ⭐ 🔴 🏠 — Established HR management suite (employee information, leave, time, recruitment — open-source Starter/core under **`GPL-3.0`**, `🔴`; `v5.9.1` Nov 20 release) — good standalone HR information system for teams already running a separate ERP or accounting package; verify feature split with paid Advanced/Enterprise tiers.

---

## 25 · Office, Collaboration, Workflow & IT Operations

> **Adoption logic:** per-seat office, chat, PM, wiki and ITSM subscriptions are often the **largest silent SaaS line items** a CAIO/CIO can cut. Open self-hosted replacements are abundant, but 2025–2026 vendor pivots concentrated traps here: **BSL wikis restricting "document services" (Outline), office wikis whose backend needs paid EE seats in production (AFFiNE), PDF engines requiring paid production user licenses (Stirling-PDF), scheduling repos marked personal/non-production (`cal.diy`), and Camunda 7 reaching EoL / Camunda 8 moving to non-OSI engine license**. Always read the full LICENSE of the directories your deployment actually executes.
> 引入逻辑：内部办公、审批、文档和 IT 工单是省钱最直观的层面，但「免费开源」标签最常藏四件事：BSL 禁对外服务、后端目录单独 EE 收费、生产引擎要 license key、以及旧版本 EOL 归档。把 **BPMN 流程引擎（纯 Apache Flowable/Activiti）+ 开源文档/IM/工单** 组合成内部效率底座，比买「全能 AI 办公套件」更可控。

> 🧱 **Quick stack · 快速选型**：桌面办公 LibreOffice (MPL) + 服务端无头转换隔离容器；网页协同文档 OnlyOffice (`🔴` AGPL 自用)；企业 IM 首选 Zulip (纯 Apache) 或 Rocket.Chat (open-core)；文件协作 Nextcloud (`🔴`)；内部 SOP Wiki BookStack (纯 MIT，官方仓在 Codeberg)；项目工单 OpenProject (`🔴`) / Plane (`🔴`)；跨部门审批流 Flowable 或 Activiti (纯 Apache BPMN) 承载 AI 节点；IT 资产与 ITSM GLPI + Snipe-IT；内部小系统低代码 Appsmith (Apache) 或 JeecgBoot (Apache)。业务系统 Agent 接入规则见 [业务系统引入卡](docs/adoption-cards/07-business-systems-of-record.md)。

**Office suites, documents & PDF · 办公套件与 PDF 处理**
- **[LibreOffice](https://github.com/LibreOffice/core)** (`LibreOffice`) 🌍 ⭐ 🟡 🏠 — 官方只读镜像，不接收 GitHub PR: Complete desktop office suite (Writer, Calc, Impress, Draw — **Mozilla Public License 2.0** confirmed by official LibreOffice license page and `COPYING.MPL`; GitHub API's `GPL-3.0` SPDX label reflects secondary-license boilerplate, tag corrected to `🟡` MPL-2.0). Beyond desktops, `soffice --headless` is a standard server-side Office→PDF converter — run it in an isolated, network-less conversion sandbox with **macros disabled** so untrusted `.docm` files cannot execute code on document servers.
- **[ONLYOFFICE Docs (DocumentServer)](https://github.com/ONLYOFFICE/DocumentServer)** (`ONLYOFFICE`) 🌍 ⭐ 🔴 🏠 — Browser-based collaborative editing of Word/Excel/PowerPoint-compatible documents (`v10.0` release line Oct 2026; `LICENSE` is **AGPL-3.0 with trademark/branding terms** -> `🔴`) — strong web-office integration option for Nextcloud/Seafile or custom intranet portals; internal company editing fine, review AGPL/trademark policy before white-labeling or offering external hosted access.
- **[PdfCraft](https://github.com/storytold/pdfcraft)** (`storytold`) 🌍 🧪 🟢 🏠 — ArtCraft 家族 PDF 工具: Pure Rust PDF reader/editor with dual `LICENSE-MIT` / `LICENSE-APACHE`. **Built for safe agent driving:** opt-in stdio MCP server (`pdfcraft-cli mcp --headless`) that opens **no network port**, requires explicit user consent to control a live window, and enforces `--automation-read-root` / `--automation-write-root` directory allowlists. README lists working support today for viewing/search, merge/split, annotations, forms, passwords/redaction/sanitizing and basic signatures — tag `🧪` (young project) for internal PDF assembly/redaction pilots with human visual verification of redacted pages.
- **[Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF)** (`Stirling-Tools`) 🌍 ⭐ 🔴 🏠 ⚠️ — Popular web PDF toolbox for merging, splitting, OCR and conversion (`v3.6` line Dec 24). ⚠️ **License correction to common belief:** it is not plain free MIT for production — root `LICENSE` is MIT **except** `app/proprietary/`, `app/saas/` and `engine/`, and `engine/LICENSE` (**"Stirling PDF User License"**) explicitly states **production use is only permitted with a valid Stirling PDF User License**. Check the exact edition and license terms before planning a "free MIT" internal document service — tag `🔴` pending commercial license confirmation.

> 📚 **Early clean-room office siblings (untagged — track, not enterprise office standards):** ArtCraft's [WordCraft](https://github.com/storytold/wordcraft) (word processing), [GridCraft](https://github.com/storytold/gridcraft) (spreadsheets) and [DeckCraft](https://github.com/storytold/deckcraft) (presentations) carry `LICENSE-MIT`/`LICENSE-APACHE`, with upstream marking early development stages. Good R&D sandbox subjects, not ready to replace LibreOffice/OnlyOffice for company-wide office work.

**Team chat & file collaboration · 团队沟通与文件协作**
- **[Zulip](https://github.com/zulip/zulip)** (`zulip`) 🌍 ⭐ 🟢 🏠 — Team chat with stream + topic threading designed to keep asynchronous engineering/ops discussions readable (`13.5` release Dec 11, **Apache-2.0** verified `🟢`) — cleanest permissive-license self-hosted Slack alternative, with an official bot API well suited for internal AI assistants and incident notifications.
- **[Rocket.Chat](https://github.com/RocketChat/Rocket.Chat)** (`RocketChat`) 🌍 ⭐ 🟡 🏠 — Widely deployed in government, defense and private-cloud environments (`v9.1` release line Dec 31) — **open-core `🟡`**: `LICENSE` puts MIT outside `ee/` and `apps/meteor/ee/`, while those enterprise directories use a separate commercial license — check whether your SSO, audit, retention or compliance needs live in EE before assuming free deployment.
- **[Mattermost](https://github.com/mattermost/mattermost)** (`mattermost`) 🌍 ⭐ 🔴 🏠 ⚠️ — Channel-based team chat (`v11.7` line Dec 24). ⚠️ `LICENSE` has an unusual dual-path rule: **Mattermost-produced pre-compiled binaries are under MIT**, whereas **compiling from source requires AGPLv3 (with listed plugin/interface exceptions) or a commercial license**. Tagged `🔴` for source-build deployments — if you self-compile internal images, follow the AGPL exceptions or buy the commercial license rather than assuming all builds are MIT.
- **[Nextcloud](https://github.com/nextcloud/server)** (`nextcloud`) 🌍 ⭐ 🔴 🏠 — Self-hosted file sync, sharing and collaboration hub (Nextcloud Hub — **`AGPL-3.0`** `🔴`, `v35` release line Dec 2026) — the standard open self-hosted Google-Drive/Dropbox replacement for internal employee collaboration (internal file hosting is fine; legal review before offering hosted cloud storage to external customers).
- **[Seafile](https://github.com/haiwen/seafile)** (`haiwen`) 🌍 ⭐ 🔴 🏠 — High-performance file sync and sharing server (`LICENSE` **GPL-2.0** with OpenSSL linking permission -> `🔴` community core; proprietary Pro Server is a separate commercial product). Note default-branch commits run to Dec 2026 while GitHub release tags lag far behind (`releases/latest` tag is from 2024) — install only from official Seafile release downloads and verify version licenses, not GitHub tag pages.

**Wikis & documentation collaboration · Wiki 与内部文档协作**
- **[BookStack](https://codeberg.org/bookstack/bookstack)** (`bookstack`) 🌍 ⭐ 🟢 🏠 — 官方已迁至 Codeberg，GitHub 为旧镜像说明: Clean, opinionated **MIT** wiki organized as Shelves → Books → Chapters → Pages — ideal internal SOP, policy and engineering-runbook wiki with simple permissions and API — links to the **official Codeberg repository** because GitHub `BookStackApp/BookStack` now states management has moved to Codeberg.
- **[Docmost](https://github.com/docmost/docmost)** (`docmost`) 🌍 🧪 🔴 🏠 — Real-time collaborative wiki and documentation platform (Notion/Confluence-style — **AGPL-3.0**, `🔴`). Tag `🧪` because the release line is just at **`v0.99.0`** (Dec 31, 2026 — pre-1.0) despite rapid growth: good pilot candidate for internal knowledge bases (and pages can feed §15 RAG), verify enterprise permission/sync needs and 1.0 upgrade stability before org-wide rollout.
- **[Wiki.js](https://github.com/Requarks/wiki)** (`Requarks`) 🌍 ⭐ 🔴 🏠 — Extensible wiki engine with pluggable authentication and storage backends (**AGPL-3.0**, `🔴`, `3.15` release line Dec 31) — self-host internal technical documentation with fine-grained groups and LDAP/OIDC integration; pin a major version branch (`2.x` vs `3.x` have different stack/deployment models).

> ⚠️ **Notion / Confluence / Airtable-style license traps (untagged — why not tagged above):** [AFFiNE](https://github.com/toeverything/AFFiNE) has MIT code outside `packages/backend` and `packages/common/native`, **but its backend `packages/backend/server/LICENSE` is an Enterprise (EE) license requiring a valid paid AFFiNE Enterprise subscription for production seats**. [Outline](https://github.com/outline/outline) uses **BSL 1.1** prohibiting use as a commercial "Document Service" for third parties. [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) is **AGPL-3.0** desktop/workspace client (active `0.16` releases). Choose BookStack (MIT) or accept and budget AGPL/EE terms knowingly.

**Project & portfolio management · 项目与研发协作**
- **[OpenProject](https://github.com/opf/openproject)** (`opf`) 🌍 ⭐ 🔴 🏠 — Comprehensive project management with Gantt charts, work packages, agile boards, budgets and time tracking (`GPL-3.0` `🔴`, `v18.0` release line Dec 21) — enterprise delivery office (PMO) and engineering cross-team planning on-prem (some Enterprise token UI features paid, core remains GPL).
- **[Plane](https://github.com/makeplane/plane)** (`makeplane`) 🌍 ⭐ 🔴 🏠 — Modern issue, cycle and module tracker (Jira/Linear-style — **`AGPL-3.0`** verified root `LICENSE`, `v1.5` release line Dec 21) — fast developer experience and includes an **`apps/mcp`** MCP server application directory in the monorepo for connecting AI tools to project items (audit tool scopes before enabling write tools from agents; review commercial cloud/enterprise terms if using paid features).
- **[Redmine](https://github.com/redmine/redmine)** (`redmine`) 🌍 ⭐ 🔴 🏠 — 官方 SVN 的只读镜像 — Battle-tested Ruby on Rails project management, issue tracking, Gantt and wiki (`LICENSE` GPL-2.0-or-later -> `🔴`, active mirror Jan 2027; official tarballs on redmine.org) — predictable self-hosted PM workhorse with mature plugin ecosystem and low ops surprise.

**BPMN & business process workflow engines · 审批流与业务流程引擎**
- **[Flowable](https://github.com/flowable/flowable-engine)** (`flowable`) 🌍 ⭐ 🟢 🏠 — Pure **Apache-2.0** Java BPMN 2.0 / CMMN / DMN engine (`flowable-8.0.0` tag verified, main commits through Dec 29) — embeddable or standalone REST process engine for procurement, contract, HR and finance approvals. **Strongest permissive default to pair with agents:** keep the deterministic process, SLA timers and audit trail in BPMN, and call LLM agents only inside bounded service tasks for extraction/drafting (§08 deterministic-chain doctrine).
- **[Activiti](https://github.com/Activiti/Activiti)** (`Activiti`) 🌍 ⭐ 🟢 🏠 — Pure **Apache-2.0** BPMN workflow engine (`8.8.2` release Nov 16, active Dec 23; Flowable forked from Activiti historically) — clean permissive alternative when your Java stack is already standardized on Activiti APIs; don't run both Flowable and Activiti for the same workflows.
- **[Camunda (Camunda 8 monorepo)](https://github.com/camunda/camunda)** (`camunda`) 🌍 🧪 🟡 🏠 ⚠️ — Process and "agentic orchestration" platform repo (active `8.10` release line Dec 28). ⚠️ Root README License section states code is **under Camunda License 1.0 by default** (source-available, **not OSI open source**; non-compliance requires a commercial license) except for explicitly listed Apache-2.0 components — hence `🟡` non-OSI conditional tag rather than Apache `🟢` (legacy Camunda Platform 7 had a much wider Apache-2.0 core, but see below).

> ⛔ **Camunda 7 EOL warning (untagged):** [Camunda 7 community repo `camunda/camunda-bpm-platform`](https://github.com/camunda/camunda-bpm-platform) is **archived and explicitly marked "Camunda 7 CE is End of Life (EoL)"** in its README. Enterprises still running Camunda 7 CE must plan migration (to supported commercial Camunda, Flowable or a supported BPMN fork) — never treat an archived EOL process engine as a security-supported default for new agent workflows.

**IT service management, IT assets & time tracking · IT 运维工单、资产与工时**
- **[GLPI](https://github.com/glpi-project/glpi)** (`glpi-project`) 🌍 ⭐ 🔴 🏠 — Open ITIL-aligned helpdesk and IT asset management (inventory agents, software license tracking, racks/CMDB-lite — **GPL-3.0** `🔴`, `12.0.3` Dec 2) — proven ITSM backbone for internal IT departments that AI triage agents can query or enrich via REST API.
- **[iTop](https://github.com/Combodo/iTop)** (`Combodo`) 🌍 ⭐ 🔴 🏠 — CMDB and IT service management tool with rich **configuration-item (CI) relationship graphs** (**AGPL-3.0** `🔴`, `3.3.0` Nov 2026 release, active Dec 23) — CI dependency maps help incident-response agents understand blast radius of an infrastructure or AI-serving outage (cross-ref §11 Keep/bk-lite for alert correlation and §12 for security telemetry).
- **[Snipe-IT](https://github.com/grokability/snipe-it)** (`grokability`) 🌍 ⭐ 🔴 🏠 — 主仓已由 `snipe/snipe-it` 迁来: IT asset, peripheral and software-seat checkout management (**AGPL-3.0** `🔴`, `v8.8` line Dec 31 active) — simple canonical asset ledger for laptops, licenses and accessories; link to HR/HRMS joiner-leaver workflows so agents only draft assignments while humans approve custody changes.
- **[Zammad](https://github.com/zammad/zammad)** (`zammad`) 🌍 ⭐ 🔴 🏠 — Web-based ticketing and helpdesk with email/chat/social channels (**AGPL-3.0** `🔴`, `7.3` release line Dec 2026) — clean internal employee IT/HR support desk option; for external customer after-sales AI desks see [§20 Chatwoot / Frappe Helpdesk](#20--department--vertical-agent-applications).
- **[Kimai](https://github.com/kimai/kimai)** (`kimai`) 🌍 ⭐ 🔴 🏠 — Time tracking and timesheet application for teams, projects and invoicing exports (**AGPL-3.0** `🔴`, `2.79` Dec 31) — clean internal hour/cost tracking feeding service billing in §24 (export to ERP via API).

**Internal low-code apps, admin backends & business forms · 内部低代码与业务表单**
- **[Appsmith](https://github.com/appsmithorg/appsmith)** (`appsmithorg`) 🌍 ⭐ 🟢 🏠 — Platform to build internal admin panels, CRUD dashboards and approval tools over SQL databases, REST/GraphQL APIs and §24 ERP backends — repository `LICENSE` is **pure Apache-2.0** (`🟢`, `v2.8` release line Dec 23) and README confirms Apache-2.0 licensing (paid enterprise add-ons live outside this OSS repo — verify required SSO/audit features). Top permissive pick for internal ops tooling.
- **[JeecgBoot](https://github.com/jeecgboot/JeecgBoot)** (`jeecgboot`) 🇨🇳 ⭐ 🟢 🏠 — China-ecosystem AI low-code business application platform (`v3.9.6` Nov 2026, active Dec 2; `LICENSE` standard **Apache-2.0** and README explicitly states free commercial use) — Spring Boot + Vue role/menu/data permissions, multi-tenant, online forms, workflow, reports and dashboards. Great for rapid departmental CRUD/workflow apps — **not** a pre-certified statutory ERP, so keep general ledger/statutory books in §24 systems and integrate via APIs.
- **[RuoYi-Vue](https://github.com/yangzongzhuan/RuoYi-Vue)** (`yangzongzhuan`) 🇨🇳 ⭐ 🟢 🏠 — MIT Spring Boot + Vue admin-management scaffold (`v3.9.3` Dec 11) — de-facto starting skeleton for Chinese enterprise internal admin systems (RBAC, menu/data permissions, code generator) — a developer scaffold rather than ready-made ERP software; pair with Flowable for serious BPMN approvals.
- **[ToolJet](https://github.com/ToolJet/ToolJet)** (`ToolJet`) 🌍 ⭐ 🔴 🏠 — Low-code internal tool and AI-app builder (`v4.0` LTS release line Dec 30, `AGPL-3.0` `🔴` verified full `LICENSE`) — Retool-style drag-and-drop internal apps connected to databases and APIs; internal enterprise use fine, legal review before offering as a hosted tool-builder service (paid commercial add-ons separate from AGPL core).
- **[NocoDB](https://github.com/nocodb/nocodb)** (`nocodb`) 🌍 ⭐ 🟡 🏠 ⚠️ — Airtable-style spreadsheet web UI over Postgres/MySQL databases — `LICENSE.md` (updated Jan 29, 2026) puts content on `master` and `develop` branches under the **Sustainable Use License** (fair-code, **not OSI open source**: internal use allowed, commercial external service restrictions apply; text explicitly states branches other than `master`/`develop` are not licensed) — tag `🟡` `⚠️` non-OSI, restrict clones to licensed branches.
- **[NocoBase](https://github.com/nocobase/nocobase)** (`nocobase`) 🌍 ⭐ 🟡 🏠 ⚠️ — Plugin-driven no-code business application builder (active `v2.x` tag line) — ⚠️ Custom `LICENSE.txt` (updated Nov 16, 2026, explicitly applying to **NocoBase 3 and later**): incorporates **Apache-2.0** for Community Edition **with custom §5 conditions** — may not remove/change branding statements or IP notices, and **bars publicly releasing plugins, skills or templates substantially similar to paid Commercial Edition features** — hence `🟡` custom conditional license, not plain Apache. Older NocoBase 2 stays under its previous license — check exact major version deployed.
- **[Formbricks](https://github.com/formbricks/formbricks)** (`formbricks`) 🌍 ⭐ 🔴 🏠 — Open-source experience and survey management (Qualtrics-style internal employee pulse surveys, customer NPS/feedback) — `LICENSE` is **AGPL outside specified MIT client/SDK packages** and marks `apps/web/modules/ee` under commercial terms -> tag `🔴` AGPL core (`6.3` release line Dec 23 active); self-host internal feedback surveys cleanly.

> ⛔ **Scheduling & other vendor-pivot warnings (untagged):** Cal.com's former `calcom/cal.com` repo now redirects to [`calcom/cal.diy`](https://github.com/calcom/cal.diy) (MIT code, but upstream README explicitly warns it is **"strictly recommended for personal, non-production use"** and steers commercial/enterprise deployments to paid Cal.com) — do not treat it as a supported enterprise scheduling backend without vendor contract or heavy in-house ownership.


## 26 · Frontend Engineering, UI Primitives & Design Taste

> **Adoption logic:** frontend is where AI capability becomes visible to employees and customers — and where teams waste the most money chasing slogans. Four durable CAIO rules govern this layer:
> 1. **Start from the business workflow and rendering needs, not a framework religion.** React/Next and Vue/Nuxt are both mature; what matters in 2026–2027 is **per-route hybrid rendering** (SSG for docs/marketing, SSR/PPR for personalized portals, SPA-like interactivity where stateful, and **streaming rendering** for AI token/tool streams) rather than "all CSR" or "all SSR".
> 2. **Headless primitives ≠ universal replacement for component suites.** Headless libraries (Base UI, Radix, React Aria, Reka UI, Ark UI) own **interaction state and accessibility** while you own styling. Copy-in component distributions (`shadcn/ui`) sit on top of them. For comboboxes, menus, dialogs and popovers headless wins; for **Excel-grade grids, complex date ranges and dense ERP forms**, an Ant Design / Element Plus / MUI-style batteries-included screen often ships faster and with lower maintenance cost. Mix deliberately **per screen type**, and decide explicitly who owns upgrades (copied source in your repo vs versioned package dependency).
> 3. **"Design taste" for coding agents is an engineered input + verification loop, not magic words.** Standardize brand tokens (`DTCG` / CSS variables) + `DESIGN.md` + component primitives, give the agent a taste/critique skill pack, then **verify with browser screenshots (Playwright) and automated accessibility checks (axe-core)**. Skill packs are executable prompt/script supply chain — vendor and pin them internally per [§12 skill security](#12--security-red-teaming--aiagent-defense).
> 4. **AI frontend's real hard problem is the interaction contract with models.** Streaming tokens, partial tool calls, human-in-the-loop approvals, session cancellation and optimistic UI state — never expose model API keys in the browser (go through §06 gateway/backend routes), sanitize model-generated HTML (`DOMPurify`), and patch server framework/RSC dependencies continuously.
> 引入逻辑：前端是企业员工和客户感知 AI 的地方，也是最容易被口号带偏的地方。① 元框架 + 按路由混合渲染（SSG/SSR/SPA/流式各取所需）是默认起点，但选型先看业务与团队：小团队快速交付偏 Vue+Nuxt 更省事，AI 交互与流式生态厚度偏 React+Next 更稳；② 2026 年无样式原语（headless）崛起，但它擅长交互与无障碍而非万能替代复杂表格表单 —— **按页面类型混用「headless 自绘」与「企业级成套组件」性价比最高**；③ `taste-skill` 这类审美技能包本质是提示词/规则资产，必须配合设计规范（如 `DESIGN.md`）+ 浏览器截图闭环 + 无障碍测试才能落地，且要防技能供应链投毒；④ AI 前端核心竞争力在模型调用链路（流式、工具调用状态、HITL 审批与 XSS 安全输出），并把密钥放在服务端网关后。

> 🧱 **Scenario-based reference stacks · 按业务场景的起步组合（均可自托管/内网构建）**
>
> | 业务场景 | 推荐组合（React 线 / Vue 线） | 选型理由与主要边界 |
> | --- | --- | --- |
> | **AI 交互产品 / Agent 工作台（流式 + 工具审批）** | **React**: Next.js (App Router) + TypeScript + Tailwind CSS + `shadcn/ui`（新项默认 Base UI）+ TanStack Query + Vercel AI SDK + Streamdown/DOMPurify；Agent 事件协议按需加 AG-UI / CopilotKit。组件可控需求高也可换 Ant Design 复杂表格页混用。 | 流式渲染与 AI SDK 生态最厚；模型调用走 §06 网关；RSC 版本必须持续补丁（见下方 React2Shell 警告）。自托管用 Node standalone Docker 镜像部署到内网 K8s |
> | **Vue 系 AI 应用 / 中后台兼顾** | **Vue**: Nuxt 4（混合渲染 routeRules）+ Tailwind CSS + `shadcn-vue`（copy-in 可控）或 **Nuxt UI**（开箱即用）；复杂表单表格重的页面直接用 Element Plus / Naive UI；AI 流式接 Vercel AI SDK（支持 Vue）或自写 SSE 消费 | 模板开发效率高、Nuxt 4 自带服务端与渲染规则；headless 用 Reka UI（Vue 版原语） |
> | **传统业务中后台 / ERP 前端（表单表格极密）** | **React**: Vite 8 + Ant Design 6 + TanStack Table（自定义表格逻辑补充）；**Vue**: Vite 8 + Element Plus / Naive UI / Arco Design Vue；内网离线构建配 Verdaccio 私有 npm 代理仓 | 表单校验、复杂表格、弹窗反馈开箱即用远快于从零封装 headless；若用 MUI X 注意 DataGrid Pro/Premium 商业许可 |
> | **内容门户 / 医疗科普 / 文档与官网（SEO + 首屏）** | Astro（Islands 最小 JS）或 Next.js（SSG/PPR）或 Nuxt（routeRules 将内容路由设为 prerender） | 不要把纯内容页做成纯 CSR 大包 SPA；个性化部分再按需开 SSR 并加缓存策略 |
> | **多团队共享设计系统（跨业务线统一品牌）** | DTCG/JSON tokens → Style Dictionary 产出多平台 token + Headless 底座（Base UI / React Aria / Reka UI）封装企业自有组件 + Storybook 目录 + Playwright 视觉回归 + axe-core 无障碍门禁 + `DESIGN.md` 写给编码 Agent | 先统一 token 与组件契约，再谈跨团队复用；只装一个 `taste-skill` 不会自动长出企业设计系统 |

> ⚠️ **Server framework security is a runtime patching problem (React2Shell lesson)：** 2025-12 披露的 **React Server Components 预认证远程代码执行漏洞 [CVE-2025-55182](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components)（CVSS 10.0，波及 React 19 部分版本）及 Next.js 对应集成漏洞 [CVE-2025-66478 / GHSA-9qr9-h5gf-34mp](https://github.com/vercel/next.js/security/advisories/GHSA-9qr9-h5gf-34mp)** 直接影响所有使用 App Router/RSC 的 Next.js 服务。教训：React Server Components 不只是前端打包代码，而是**跑在服务器上的攻击面**。生产要求：① 锁定 Next.js/React 在**官方已修复版本**以上并订阅 [Next.js 安全公告](https://github.com/vercel/next.js/security/advisories)，遇安全公告按小时/天级而非季度升级；② 持续用 [OSV-Scanner / Trivy](#12--security-red-teaming--aiagent-defense)（§12）扫 `package-lock/pnpm-lock`；③ 所有 Server Actions / 接口入口都要做服务端鉴权与输入校验，不能靠前端隐藏按钮；④ 不要为一劳永逸而"永远钉死旧版本"。

**Design taste, `DESIGN.md` & agent design skills · 审美、设计规范与 Agent 设计技能包**
- **[DESIGN.md (Google Stitch spec)](https://github.com/google-labs-code/design.md)** (`google-labs-code`) 🌍 🧪 🟢 🏠 — Google Stitch 开源的 `DESIGN.md` 规范与参考 CLI/linter（Apache-2.0，规范文件 `spec` + CLI `@google/design.md` `0.4` 线）——用 **YAML frontmatter 存结构化设计 token（色板、字体、间距、圆角等）+ Markdown 正文写品牌意图、组件风格与设计禁忌**，给编码 Agent 一个和 `AGENTS.md` 配套的风格锚点。⚠️ 官方规范目前明确标 **alpha**，字段可能变动 —— 适合在试点项目提交一份受 Git 版本控制的 `DESIGN.md` 并钉死 linter 版本，暂不要写深度绑定某版解析器的定制代码。
- **[Taste Skill](https://github.com/Leonxlnx/taste-skill)** (`Leonxlnx`) 🌍 🧪 🟢 — 你提到的热门审美技能包：MIT（`v2.6` 线，2026-12 仍在更新）——为编码 Agent 提供艺术方向（art direction）、排版/布局审美指导与参考图/浏览器检查流程，也附带文案写作技能包；跨主流编码 Agent 工具分发。⚠️ 它属于**规则与流程技能包**（非设计系统代码库）：项目内自带的部分字体与图库素材在 README 中单独列了各自字体/图片许可，商用分发模板前核查素材授权；内部 vendor 时钉死版本/commit 并人工审查 `SKILL.md` 指令。
- **[Impeccable](https://github.com/pbakaus/impeccable)** (`pbakaus`) 🌍 🧪 🟢 🏠 — Apache-2.0 设计词汇与 Agent 设计工作流（起源自 Anthropic `frontend-design` 思路并扩展出 `init`/`critique`/`audit` 审查闭环与风格参数调整）——比普通"提示词审美"更进一步的是把**做完之后的挑刺（critique）与合规审查（audit）**做成固定命令；`engine-v0.1` 工具版本迭代极快，钉住版本做团队内测，把审查结果回流到组件规范中。
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** (`nextlevelbuilder`) 🌍 🧪 🟢 — MIT 技能包，内置可搜索的 UI 风格/配色/字体与推理规则数据集（README 标示 `80` 种可搜索 UI 风格、`194` 条推理规则，通过 Python 检索脚本给 Agent 输出方案建议）——适合做快速原型时的风格候选与配色约束参考；注意它的检索脚本会在 Agent 会话内执行本地 Python 代码，vendor 后应代码审阅并固定脚本哈希。
- **[Anthropic `frontend-design` skill](https://github.com/anthropics/skills/tree/main/skills/frontend-design)** (`anthropics`) 🌍 🧪 🟢 — （— 官方 skills 仓内子目录）Anthropic 官方技能库中的前端审美 Skill：强调像设计工作室主理人一样做**独特的视觉识别、字体排印与非模板化选择**，避免千篇一律的"AI 默认蓝紫卡片风"。该子目录内 `LICENSE.txt` 已核实为 **Apache-2.0**（注意仓库没有统一根 LICENSE，其他技能需各自看 `LICENSE.txt`）；作为内部设计基线技能 vendor 很合适。
- **[Vercel `agent-skills`](https://github.com/vercel-labs/agent-skills)** (`vercel-labs`) 🌍 🧪 🟢 — Vercel 官方工程与前端技能集：`web-design-guidelines`（按 Web Interface Guidelines 审查 UI 代码的无障碍/交互/UX 合规）、`react-best-practices`（React/Next 性能与反模式规范）和 `composition-patterns`（组件组合模式）——适合作为**代码审查型 Skill** 放在 CI/PR 环节。README 的 License 段声明 **MIT**，但仓库根目录**没有独立 `LICENSE` 文件**：内部复制分发时请自行附带该 MIT 声明文本。

> ⚠️ **Skill & brand guardrails · 审美技能包的三条底线：** ① 技能会驱动 Agent 执行 Bash/浏览器操作 —— 只从内部白名单技能仓分发固定哈希的版本（§09 SkillHub、§12 SkillSpector），禁止全员在线拉最新；② 风格参考 ≠ 商标授权 —— 像 `DESIGN.md` 社区样例合集（见下方参考链接）里仿照知名品牌的设计语言，内部做竞品研究可以，对外产品直接照搬他人 Logo/字体/商标视觉识别有侵权风险；③ 统一规范优先级：**企业 token 与组件库代码 > `DESIGN.md` > 审美 Skill** —— Skill 不许覆盖对比度、字号和表单可访问性底线。

> 🔗 **Design spec & example references (untagged):** W3C 设计 token 标准社区组规范仓库 [design-tokens/community-group](https://github.com/design-tokens/community-group)（DTCG 标准跟踪）；社区收集的大量品牌风格 `DESIGN.md` 样例 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（MIT 仓库，作为写法参考，别直接抄品牌商标元素做自家官网）。注意：网上流传的部分"AI 技能榜单星数"极高且上涨极快，本模块按**实际文件许可 + 自带资产条款 + 可执行脚本风险**评级，不按星数评级。

**Meta-frameworks & hybrid rendering · 元框架与混合渲染**
- **[Next.js](https://github.com/vercel/next.js)** (`vercel`) 🌍 ⭐ 🟢 🏠 — React 元框架主流默认（`v16.5` release 线 Dec 2026；App Router、RSC、Streaming SSR、Server Actions、路由内缓存/渲染控制；内置 **Turbopack** 代码在 `vercel/next.js` 仓内而非独立仓库）——适合 AI 对话/Agent 工作台、需要流式服务端渲染与复杂数据交互的企业产品；`next build` 自托管 Node standalone 模式可部署在内网 Docker/K8s，不必绑定 Vercel 云平台（用 Vercel 特色边缘/部署服务需另做适配）。生产务必执行上方 React2Shell 安全补丁纪律。
- **[Nuxt](https://github.com/nuxt/nuxt)** (`nuxt`) 🌍 ⭐ 🟢 🏠 — Vue 全栈元框架（`v4.7` release 线，MIT；内置 Nitro 服务端引擎和文件路由）——支持官方文档明确的 **routeRules 按路由混合渲染**（内容页 `prerender` 静态化、个人中心 CSR/SPA 或 SSR、API 服务端代理），团队偏 Java/后端或前端人手精简时上手和交付速度很好；官方文档 [Hybrid rendering](https://nuxt.com/docs/guide/concepts/rendering)。
- **[SvelteKit](https://github.com/sveltejs/kit)** (`sveltejs`) 🌍 ⭐ 🟢 🏠 — MIT Svelte 元框架（adapter-node / adapter-static 灵活部署，服务端/客户端按路由开关渲染）——小团队做轻量高性能内部工具或嵌入式管理界面时客户端运行时开销小；选型约束是企业内是否已有 Svelte 人才储备（不要为大平台硬上冷门栈）。
- **[Astro](https://github.com/withastro/astro)** (`withastro`) 🌍 ⭐ 🟢 🏠 — MIT 内容驱动网站框架（`LICENSE` 纯 MIT 已核实；Islands 群岛架构，默认零客户端 JS，按需给局部组件"浇水"）——企业官网、文档中心、医学科普门户、产品营销页首选之一，比把整站做成 Next/Nuxt SPA 首屏更轻；高度状态化的后台工作台不是它的主场。
- **[React Router](https://github.com/remix-run/react-router)** (`remix-run`) 🌍 ⭐ 🟢 🏠 — React 路由与框架标准（npm/release tag 已到 `8.x` 线，MIT，active Dec 2026）——SPA 模式用于纯前端中后台/网关后微前端子应用，framework 模式提供 SSR/路由加载数据能力；老 Remix 用户注意当前演进主线在 React Router，需阅读官方升级说明区分版本代际。
- **[Remix](https://github.com/remix-run/remix)** (`remix-run`) 🌍 👀 🟢 — 当前 `remix-run/remix` 仓库是 `remix@3.x` 线（`remix@3.5.0` Dec 16，MIT），与 React Router v8 框架模式已分化，是全新的 TypeScript 全栈框架探索 —— 适合技术预研观察（`👀`），不建议未经过团队评估就替代现有 React Router/Next 生产栈。
- **[TanStack Router](https://github.com/TanStack/router)** (`TanStack`) 🌍 🧪 🟢 — 类型安全优先的 React 路由/客户端与服务端工具集（`TanStack` 生态路由、搜索参数类型校验、嵌套路由状态，以及 TanStack Start 全栈方向，MIT，active Jan 1）——对 URL 状态（表格筛选、分页、多条件搜索同步到地址栏）要求极高的数据密集型 React 应用非常好用；全栈框架部分仍在快速演进，生产优先用于路由层。

**Build toolchain, monorepos & offline packages · 构建链、Monorepo 与离线包源**
- **[Vite](https://github.com/vitejs/vite)** (`vitejs`) 🌍 ⭐ 🟢 — MIT 构建工具新默认（`v8.4.6` 稳定版 2026-12-24，官方公告 [Announcing Vite 8](https://vite.dev/blog/announcing-vite8)）——**Vite 8 官方确认已把原先开发用 esbuild + 生产用 Rollup 的双打包器统一为单一 Rust 打包器 Rolldown**（官方宣称构建提速 10–30× 并保持插件兼容），并有官方插件检索站 `registry.vite.dev`。绿地 SPA、组件库与 Vue/React 中后台构建首选；存量自定义 Rollup 插件升级大版本前在测试分支跑完整构建回归。
- **[Rolldown](https://github.com/rolldown/rolldown)** (`rolldown`) 🌍 ⭐ 🟢 — (— VoidZero) MIT Rust 打包器（`v1.6.0` release 线 Dec 2026，active Jan 1），兼容 Rollup 插件 API 并配套 Rust Oxc 解析/转换链 —— 是 Vite 8 的底层统一打包器；需要脱离 Vite 直接封装组件库构建管线时也可直接使用。
- **[Rspack](https://github.com/web-infra-dev/rspack)** (`web-infra-dev`) 🇨🇳 ⭐ 🟢 🏠 — (— ByteDance) MIT Rust 高性能打包器（`v2.4` release 线 Dec 2026，webpack 配置生态兼容路线）——适合**已有大量 Webpack loader/plugin 配置、微前端 Module Federation 或大型复杂单体前端**的企业做平滑提速迁移，不用推倒重写插件配置。
- **[Rsbuild](https://github.com/web-infra-dev/rsbuild)** (`web-infra-dev`) 🇨🇳 ⭐ 🟢 🏠 — MIT 基于 Rspack 的上层构建工具（`v2.4` line Dec 2026，active Jan 1）——比手写底层 Rspack/Webpack 配置省心，提供开箱路由/静态资源/多页应用与模块联邦集成；适合走 ByteDance/Rs 系工程链的团队替代自维护 Webpack 配置。
- **[SWC](https://github.com/swc-project/swc)** (`swc-project`) 🌍 ⭐ 🟢 — Apache-2.0 Rust Web 编译平台（TypeScript/JS 转译与压缩，Next.js 等工具的底层转译引擎之一）——需要高速 TS 转译 CLI 或嵌入 Node/Rust 工具链时使用；多数业务团队经由 Vite/Next 间接使用即可，不必单配底层编译参数。
- **[Oxc](https://github.com/oxc-project/oxc)** (`oxc-project`) 🌍 ⭐ 🟢 — MIT Rust 前端工具链集合（解析器、`oxlint` 超快 linter、transformer、minifier —— `oxlint` 已发布 `1.x` 线）——在大型 monorepo 中把 ESLint 全量规则跑不动的问题换成增量 Rust lint（先跑 Oxlint 快筛，再保留少量必须用 JS 插件的 ESLint 规则）是 2026 年性价比很高的工程化收敛。
- **[Webpack](https://github.com/webpack/webpack)** (`webpack`) 🌍 ⭐ 🟢 — 仍在积极维护（`v5.114.5` Dec 29，active Jan 1，MIT）——用来校准一句流行误传"Webpack 时代已经结束"：绿地项目大多直接选 Vite 8 或 Rsbuild，但**存量巨型前端和依赖 Webpack Module Federation 生态的旧系统仍大量运行 Webpack 5**，它有维护版本和安全修复，属于"维护存量"而非"凭空消亡"。
- **[Turborepo](https://github.com/vercel/turborepo)** (`vercel`) 🌍 ⭐ 🟢 🏠 — MIT Monorepo 任务编排与缓存系统（`v2.11` line Dec 31）——适合多前端应用 + 共享组件包的设计系统仓库：只构建变更包、远程缓存产物（自建内部缓存服务器避免缓存源码产物泄露到外部 SaaS）；注意它是**任务编排器**，不是微前端运行时。
- **[Nx](https://github.com/nrwl/nx)** (`nrwl`) 🌍 ⭐ 🟢 🏠 — MIT Monorepo 平台（依赖图、受影响包测试/构建、模块边界 lint 约束）——比 Turborepo 内置更多代码生成与边界规则（可用 lint 禁止跨业务域直接 import 内部文件，正好落实"先按业务域拆分再谈微前端"的治理要求）；商业 Nx Cloud 属可选服务，本地离线构建不需要它。
- **[Bun](https://github.com/oven-sh/bun)** (`oven-sh`) 🌍 🧪 🟡 🏠 ⚠️ — 高速 JS 运行时/包管理器/测试运行器（`bun-v1.5` line）——⚠️ 许可证不是纯 MIT：`LICENSE.md` 写明 Bun 自身 MIT，但**静态链接了 LGPL-2 的 JavaScriptCore/WebKit** 并列出 LGPL 静态链接再链接义务 -> 标 `🟡`。内部开发构建/测试提速好用；把编译后的 Bun 二进制对外分发或嵌入商业产品前务必让法务评审 LGPL 静态链接条款。
- **[Verdaccio](https://github.com/verdaccio/verdaccio)** (`verdaccio`) 🌍 ⭐ 🟢 🏠 — MIT 轻量私有 npm 代理与私有包注册中心（`v7.2` release 线 Dec 28）——气隙/内网前端工程必备底座：在连网 staging 主机缓存 npm 包与 tarball 哈希，把内部设计系统包/组件库发布到内网 Verdaccio，CI 只从内网源拉依赖（配合 `package-lock.json` / `pnpm-lock.yaml` 与离线缓存）。

**CSS & icons · 样式引擎与图标**
- **[Tailwind CSS](https://github.com/tailwindlabs/tailwindcss)** (`tailwindlabs`) 🌍 ⭐ 🟢 — MIT 实用优先 CSS 框架（`v4.3` release 线）——v4 起采用 CSS-first 配置（在 CSS 文件里声明 `@theme` 主题变量）和更快的底层引擎，也是 `shadcn/ui` / `Nuxt UI` / `HeroUI` 等的事实样式底座。注意边界：**Tailwind CSS 框架本身是 MIT，官方 Tailwind Plus/UI 成品组件包是付费商业产品**，不要把付费组件包当免费开源组件库预期。
- **[Lucide](https://github.com/lucide-icons/lucide)** (`lucide-icons`) 🌍 ⭐ 🟢 — ISC 许可证开源图标库（`LICENSE` 原文为 ISC，MIT 兼容宽松；`shadcn/ui` 默认图标来源）——纯 SVG 组件多框架分发，内网部署零外链 CDN 请求，满足数据不出域与 CSP 安全策略。

**Headless primitives · 无样式原语（2026 年组件架构主战场）**
- **[Base UI](https://github.com/mui/base-ui)** (`mui`) 🌍 ⭐ 🟢 — MIT 无样式可访问 React 原语（`v1.10.0` Dec 18 stable 1.x release line，active Jan 1）——MUI 团队打造、且官方资料指出由 Radix 原班核心成员参与的新一代原语；Combobox、多选、Menu、Dialog 等复杂交互 API 比老一代更清晰。它在 **2026-07-02 起成为 `shadcn/ui` 新建项目的默认底座**（官方 changelog 核实），应用面广、维护活跃 —— 新 React 项目选 headless 原语优先评估它。
- **[Radix Primitives](https://github.com/radix-ui/primitives)** (`radix-ui`) 🌍 ⭐ 🟢 — MIT 经典无样式 React 原语（`@radix-ui/react-dialog` 等 npm 包 MIT，主干 active Dec 2026）——焦点管理、键盘导航与无障碍属性成熟，存量 shadcn/Radix 应用庞大；新起项目可以在 CLI 里显式选择 Radix，但要知道 shadcn 官方新项目默认已切向 Base UI（两套并存长期维护意味着选型时先定一套标准，别在一个产品里混用两套 Dialog 体系）。
- **[React Aria / React Spectrum](https://github.com/adobe/react-spectrum)** (`adobe`) 🌍 ⭐ 🟢 🏠 — Adobe 的 **Apache-2.0** 组件库集合（`react-aria` 交互/无障碍 hooks + `react-aria-components` 无样式组件）——在**复杂键盘导航、屏幕阅读器兼容、DatePicker/Calendar/RangeCalendar、国际 locale 与可访问性要求高的企业/医疗/公共部门应用**中专业度极高（WCAG 合规硬需求场景优先于纯颜值选型）。
- **[Reka UI](https://github.com/unovue/reka-ui)** (`unovue`) 🌍 ⭐ 🟢 — MIT Vue 无样式原语库（`v2.13` line，active Jan 1；Radix 思想的 Vue 对应实现，也是 Nuxt UI / shadcn-vue 的底层原语）——Vue 3 团队想用 Tailwind 自建设计系统时的首选 headless 底座（替代 Vue 版稀缺原语的问题）。
- **[Ark UI](https://github.com/chakra-ui/ark)** (`chakra-ui`) 🌍 🧪 🟢 — MIT 无样式可访问组件（基于 Zag.js 状态机，覆盖 React / Vue / Solid / Svelte —— npm tag 显示多框架同步发版）——同一交互逻辑跨框架共享的设计思路适合**同时维护 React 与 Vue 技术栈的大型集团**统一交互规范；封装层较新，固定 major 版本试点。
- **[Zag.js](https://github.com/chakra-ui/zag)** (`chakra-ui`) 🌍 ⭐ 🟢 — MIT 框架无关的组件交互状态机库（用状态机精确描述 Dialog、Select、Tabs 等组件的所有状态转移和事件，再绑定到 React/Vue/Solid/Svelte）——给自研设计系统团队做底层交互内核比手写一堆 `useEffect` 可靠得多；普通业务团队用封装好的 Ark UI 即可，不必直接写状态机。
- **[Headless UI](https://github.com/tailwindlabs/headlessui)** (`tailwindlabs`) 🌍 👀 🟢 — Tailwind 团队的 React/Vue 无样式可访问组件（MIT）——⚠️ **维护活跃度已明显放缓：默认分支最后提交为 2026-04-13**（距核验约 8.5 个月无新提交），因此从常见的"⭐ 生产首选"降为 **`👀` Watch**：存量项目继续用没问题，新项目优先对比 Base UI / Reka UI 的维护节奏。
- **[bits-ui](https://github.com/huntabyte/bits-ui)** (`huntabyte`) 🌍 🧪 🟢 — MIT Svelte（Svelte 5 runes 体系）无样式组件库（`2.24` release 线 Dec 30）——SvelteKit 项目构建自研 Tailwind 组件时的主力 headless 选项（Svelte 生态对应 Base UI/Reka UI 的位置）。

> 🔗 **React headless ecosystem 备查（无标签 — 许可待确认项）：** [Ariakit](https://github.com/ariakit/ariakit)（可访问 React/Solid 组件工具包）代码质量与口碑不错，但本次核验在仓库根目录未找到独立 LICENSE 文件，且 `packages/ariakit/package.json` 的 `license` 字段为空 —— 按本清单收录规则（许可证须明确）不放带标签推荐位；若团队已在使用，请在内部 SBOM 中向上游确认所用具体发布包的许可条款后再继续分发。

**Copy-in & batteries-included UI libraries · Copy-in 组件与成套设计体系（用什么搭界面）**

> **一句话取舍**：`shadcn/ui` 解决"界面源码完全属于我、样式随改随创"的问题；`Ant Design / Element Plus` 解决"复杂表单表格下周就要上线、别让我自己造日期控件和数据网格"的问题。**同一家公司最常见的健康架构是：对外产品/AI 工作台用 copy-in + headless 自绘，内部重型后台页用 AntD/Element Plus —— 通过统一设计 token（主色、圆角、字体、间距）把两套视觉语言拉齐**，而不是强求全公司只允许一种组件库。

- **[shadcn/ui](https://github.com/shadcn-ui/ui)** (`shadcn-ui`) 🌍 ⭐ 🟢 🏠 — （— CLI 与组件分发体系）MIT（CLI `shadcn@4.24` 线），Tailwind + 原语组合的可复制组件注册中心，源码通过 CLI 写入你的 `@/components/ui` 完全可控 —— **2026 年 React + AI 编程起新项目的默认起点**。⚠️ **重要更新（2026-07-02 官方 changelog）：新建项目默认底座已从 Radix 切换为 Base UI，Radix 仍完整支持**（你在 prompt 里看到的"shadcn 基于 Radix"是 2026-07 之前的描述；可在 `shadcn create/init` 时显式选择 Radix）。采购/架构注意两点：① 复制进仓库的代码归你维护，上游修 bug 不会自动 `npm update` 进来，要有团队定期同步或改造归属规则；② 它**不包含**开箱即用的重型 DataGrid/复杂日期区间选择器 —— 表格配 TanStack Table，极复杂企业表单/网格页混用 AntD 或付费表格方案。
- **[Ant Design](https://github.com/ant-design/ant-design)** (`ant-design`) 🇨🇳 ⭐ 🟢 🏠 — （— 阿里）企业级 React UI 设计体系（当前 `antd` 6.x 线，npm 最新 `6.7.5` MIT 已核实；主干 Jan 1 持续提交）——表单校验、复杂表格、级联/树选择、反馈提示等中后台组件完整度极高，国内 React 中后台事实标准之一；缺点是设计倾向强、默认包体较重、改出高度差异化品牌视觉比 copy-in 费劲 —— 适合重业务逻辑后台，不适合强品牌定制的 C 端门面首页。
- **[Element Plus](https://github.com/element-plus/element-plus)** (`element-plus`) 🇨🇳 ⭐ 🟢 🏠 — Vue 3 最主流的企业中后台组件库（MIT，`2.14` release 线 Dec 18）——表单、表格、弹窗、日期和上传控件生态最齐全、中文资料与社区案例最多；团队偏 Java 后端 + Vue 外包/自研 CRUD 系统时的稳妥默认。
- **[Naive UI](https://github.com/tusen-ai/naive-ui)** (`tusen-ai`) 🇨🇳 ⭐ 🟢 — Vue 3 + TypeScript 体验出色的组件库（MIT，`v2.45.3` 最新 tag；GitHub `releases/latest` 接口未标发布对象但 git tag 在更新）。注：默认分支最后提交为 **2026-11-14**（仍在半年活跃线内，但提交节奏不如 Element Plus 密集）—— TS 类型推导和主题定制很优雅，适合重代码类型安全的 Vue 团队；选型时把维护节奏纳入团队评估。
- **[Arco Design Vue](https://github.com/arco-design/arco-design-vue)** (`arco-design`) 🇨🇳 ⭐ 🟢 — （— 字节跳动）字节 Arco 体系的 Vue 3 企业组件库（MIT，`2.59` tag 线，默认分支 active 至 Jan 1）——主题配置能力强、视觉风格现代，配套字节系工程链（Rsbuild/Rspack）顺畅；React 团队对应下面独立的 React 版仓库。
- **[Arco Design (React)](https://github.com/arco-design/arco-design)** (`arco-design`) 🇨🇳 ⭐ 🟢 — （— 字节跳动）字节 Arco 的 React 组件库（MIT，`2.66` release tag 线，active Dec 2026）——作为 Ant Design 之外的国内企业级 React 备选，主题和设计资产生态完整；注意与 `Arco Design Vue` 是分开独立维护的两个仓库。
- **[Semi Design](https://github.com/DouyinFE/semi-design)** (`DouyinFE`) 🇨🇳 ⭐ 🟢 🏠 — （— 抖音）字节抖音体系 React 设计系统（`LICENSE` 已核实纯 MIT；GitHub release tag 最新显示 `v2.88.2` 而主干提交持续到 Dec 22）——组件丰富、设计变量定制灵活，适合需要现代视觉质感的企业 React 应用；同样注意从官方发布渠道确认稳定构建产物版本。
- **[Material UI (MUI Core)](https://github.com/mui/material-ui)** (`mui`) 🌍 ⭐ 🟢 🏠 — Google Material Design 的 React 实现（Core 包 `@mui/material` 当前 v9.6 线，npm 核实 MIT 许可）——组件数量多、设计规范与国际化/无障碍文档完整，适合面向国际市场的 SaaS/企业产品与已有 Material 风格的应用；⚠️ 高级 DataGrid / Pro 组件不在此 MIT 核心里，见下面的 MUI X 许可边界。
- **[MUI X](https://github.com/mui/mui-x)** (`mui`) 🌍 ⭐ 🟡 🏠 ⚠️ — React 高级数据组件套件（DataGrid、Date Pickers、Charts、Tree View —— `v9.20` tag 线活跃）——⚠️ **同仓混合许可证，极易踩预算坑**：本次直接核读了子包 LICENSE，`packages/x-data-grid/LICENSE` 是 **MIT**，但 `packages/x-data-grid-pro/LICENSE` 是 **Commercial License（必须同意 EULA 并购买订阅）**。分组行、聚合、Excel 导出等高级网格能力在 Pro/Premium 付费层 —— 因此标 `🟡`。财务/供应链报表界面若重度依赖高级网格，先按所需功能列报价，或用下方 MIT 的 TanStack Table 自绘网格。
- **[TanStack Table](https://github.com/TanStack/table)** (`TanStack`) 🌍 ⭐ 🟢 — MIT **headless 表格/数据网格逻辑库**（支持 React/Vue/Solid/Svelte 等多框架，排序、筛选、列显隐、行选择、分组、虚拟滚动对接状态管理）——不输出固定 DOM/CSS，与 `shadcn/ui` + Tailwind 搭配可自研企业数据网格，规避 MUI X Pro 的按席位商业许可；代价是复杂单元格编辑、拖拽列宽、Excel 级交互需要自己的前端工程投入。
- **[TanStack Virtual](https://github.com/TanStack/virtual)** (`TanStack`) 🌍 ⭐ 🟢 — MIT 虚拟列表核心库 —— 渲染长对话流、成千上万行工具调用日志或大表格行时只挂载可视窗口 DOM，避免 AI 流式长会话把浏览器主线程卡死（AI 聊天 UI 性能关键件）。
- **[Mantine](https://github.com/mantinedev/mantine)** (`mantinedev`) 🌍 ⭐ 🟢 — MIT 全功能 React 组件库与 hooks 集合（`9.9` release 线 Dec 29）——风格现代、开发体验顺、内置 hooks（表单、剪贴板、快捷键、通知）很全，介于"全套成品组件"与"轻定制"之间的均衡选择，适合内部 SaaS 与 AI 工具快速交付。
- **[Chakra UI](https://github.com/chakra-ui/chakra-ui)** (`chakra-ui`) 🌍 ⭐ 🟢 — MIT token 驱动的 React 组件系统，强调 props 组合样式与主题定制 —— 适合设计团队希望用设计 token 统一约束、又希望组件开箱可组合的 React 项目（引入前确认团队习惯的样式方案，与 Tailwind 混用时需统一 class/token 优先级）。
- **[HeroUI](https://github.com/heroui-inc/heroui)** (`heroui-inc`) 🌍 ⭐ 🟢 — （— 原 NextUI 更名演进）Apache-2.0 现代 React UI 组件库（`v3.2` line，active Dec 2026）——默认视觉精致、基于 Tailwind 且强调可访问交互，适合对外客户门户、AI 应用界面和不想从 `shadcn/ui` 裸源码开始调样式的团队。
- **[Nuxt UI](https://github.com/nuxt/ui)** (`nuxt`) 🌍 ⭐ 🟢 — MIT Vue/Nuxt 官方生态 UI 库（底层由 **Reka UI + Tailwind** 驱动，`v4.13` release 线 Dec 16）——与 Nuxt 4 集成顺滑、组件比纯 headless 开箱即用度高 —— Vue/Nuxt 团队想要"开箱组件多 + Tailwind 好改主题"时的官方路线选择（与第三方 copy-in 的 `shadcn-vue` 二选一作为主力即可）。
- **[shadcn-vue](https://github.com/unovue/shadcn-vue)** (`unovue`) 🌍 ⭐ 🟢 — （— 社区 Vue 移植，非 shadcn 官方仓）MIT `shadcn/ui` 的 Vue 移植版（底层用 Reka UI，`v2.9` release 线，active Dec 31）——Vue 3 + Tailwind 项目想要 shadcn 式"源码复制进项目"模式的对应选择；维护在社区 `unovue` 组织，与上方 React 官方 `shadcn/ui` 的升级节奏不同步，升级需各自评估。

> ⛔ **PrimeVue / PrimeReact 许可与归属变动警告（无标签参考）：** 旧仓库 [PrimeVue](https://github.com/primefaces/primevue)（最新 v4.5.x 线）和 [PrimeReact](https://github.com/primefaces/primereact) README 顶部均已挂上官方警告：**"本仓库不再处于积极开发状态，仅接收安全修复，Issues 只读"**；已发布的旧 MIT 版本永久保持 MIT 且官方继续提供安全补丁，但后续主力开发已迁往新的统一许可体系 **[PrimeUI / PrimeUI PRO](https://primeui.dev/nextchapter)**（官方公告引入统一许可模型与高级 PRO 付费组件线）。因此不把旧仓按"持续增量开发的免费 MIT 组件库"放进 `⭐ 🟢` 推荐：存量用户继续吃旧 MIT 线的安全补丁即可；新企业项目若看重纯 OSI 开源路线图，优先上面 AntD / Element Plus / MUI Core / shadcn / Mantine 等许可与开发归属清晰的选项。

**Micro-frontends & module federation · 微前端与模块联邦（组织治理工具，不是技术装饰品）**

> **CAIO 什么时候批准微前端？** 满足"**多个团队（通常 >5–10 人长期并行）+ 不同发布节奏/独立上线需求 + 明确的业务域边界**"才用。小团队单应用拆微前端只会凭空多出跨应用状态同步、样式隔离、公共依赖版本冲突和本地联调复杂度。**先定功能域与模块边界（配合 Turborepo/Nx 边界检查），确需独立部署再选集成机制**：构建期模块共享用 **Module Federation（Vite/Rspack 官方路线）**，异构遗留子系统运行时整合才考虑 `qiankun` 类沙箱框架。你贴的参考个人博客中把"5 人并行就优先微前端"写得很绝对 —— 实际我们修订为"**优先做功能域模块拆分，只有在需要独立发布时才升级为微前端运行时**"。

- **[Module Federation Core](https://github.com/module-federation/core)** (`module-federation`) 🌍 ⭐ 🟢 🏠 — 官方 Module Federation 2.x 实现与运行时（MIT，`v2.9` line，active Dec 2026）——解决跨构建器模块共享、依赖单例（shared singletons）、类型提示（`dts-plugin` 包做跨远程类型同步）与运行时插件治理；大型多团队前端做模块联邦时优先基于官方 2.x 运行时协议而非过时的自研拼接。
- **[@module-federation/vite](https://github.com/module-federation/vite)** (`module-federation`) 🌍 🧪 🟢 🏠 — （— Vite 专用 MF 插件仓）面向 Vite 的 Module Federation 插件包（npm `@module-federation/vite` 当前 `1.26` 线，MIT；仓库 active Dec 31）——让 Vite 应用参与模块联邦。**生产验证重点**：① Vite 8 切到 Rolldown 后必须用你们锁定的 Vite 8.x 小版本做构建与加载实测；② `react` / `react-dom` 必须配置为 singleton 共享并严格对齐版本（否则运行时 hooks 报错是 MF 最常见故障）。
- **[vite-plugin-federation](https://github.com/originjs/vite-plugin-federation)** (`originjs`) 🌍 🧪 🟢 — Vite/Rollup 社区 Module Federation 插件（active Dec 2026）——许可证经核原文为 **木兰宽松许可证第 2 版（MulanPSL-2.0，OSI 批准的宽松许可证）**，不是 GitHub 猜不出的普通 MIT；对信创/国内开源许可兼容性友好的场景可纳入候选，与上方官方插件评估其一并做版本兼容测试。
- **[qiankun](https://github.com/umijs/qiankun)** (`umijs`) 🇨🇳 ⭐ 🟢 🏠 — （— 蚂蚁集团生态）微前端框架（`v3.1.0` release 2026-12-20，主干 active Jan 2027，MIT）——基于主应用 HTML Entry 加载与 JS 沙箱隔离编排多个独立构建的子应用，适合**把多个不同年代、不同技术栈（Vue2/Vue3/React）的存量内部系统拼进统一门户**（国内企业中后台集成老系统常见路径）；注意沙箱与样式隔离不是绝对安全边界（子应用在同源权限下仍可互访 DOM/存储，敏感权限按 SSO/OAuth 后端隔离，不要把微前端沙箱当安全沙箱！）。
- **[Garfish](https://github.com/web-infra-dev/garfish)** (`web-infra-dev`) 🇨🇳 🧪 🟢 🏠 — （— 字节跳动，原 `bytedance/garfish` 已迁移组织）字节系微前端框架（`LICENSE` 核实为 MIT）——字节生态微前端治理方案；注意主分支最后提交为 **2026-08-04**（仍在半年线边缘内但节奏明显放缓），更适合已有 Garfish 体系存量继续维护，新立项优先评估 Module Federation 或 qiankun。

> ⚠️ **Micro-frontend maintenance watch (untagged — 存量可用、新项目慎入):** [single-spa](https://github.com/single-spa/single-spa)（MIT 路由式微前端经典框架）默认分支最后提交已停在 **2025-06-19**（超过 18 个月），新组合不建议从它起步；京东 [micro-app](https://github.com/jd-opensource/micro-app)（Web Components 思路）活跃但最新标签仍是 `v1.0.0-rc.33` 候选版序列，引入前固定经过验证的具体 RC 版本。所有微前端项目的安全基线：子应用独立构建仍要独立过漏洞扫描，因为任一子应用 XSS 都会污染主门户会话。

**AI-native UI & streaming interaction · AI 原生交互与流式前端（比选框架更关键的竞争力）**

> **参考协议分工（一句话给团队统一认知）**：**MCP** 负责 Agent 调外部工具；**A2A** 负责 Agent 与 Agent 协作；**AG-UI / 流式事件协议** 负责 Agent 把思考过程、工具调用、中间状态和待审批动作实时推给用户界面。前端把这三者混成一个自研 WebSocket 协议，后期接不同后端 Agent 框架时就会反复重写 UI。

- **[Vercel AI SDK](https://github.com/vercel/ai)** (`vercel`) 🌍 ⭐ 🟢 🏠 — TypeScript AI 应用工具包（`LICENSE` 原文为 **Apache-2.0** 已核实，`🟢`；React/Next/Vue/Svelte 等 UI hooks + 统一模型接口 + 结构化对象流式 + 工具调用状态）——构建流式聊天、部分 JSON 对象流式渲染（表单草稿实时生成）和工具调用确认 UI 的默认开源库。**企业接入铁律**：浏览器端只调自己后端的 API 路由（或经 §06 AI 网关），模型厂商 API key 永远留在服务端；后端模型路由指向内部 vLLM/Ollama 兼容端点或企业采购的模型服务，前端无需感知具体供应商。
- **[AG-UI (Agent-User Interaction Protocol)](https://github.com/ag-ui-protocol/ag-ui)** (`ag-ui-protocol`) 🌍 🧪 🟢 🏠 — MIT 开放的 **Agent-to-User 事件交互协议**（主干 Jan 1 活跃发布）——用标准化事件流把后端 Agent 运行时（与 LangGraph、Microsoft Agent Framework 等生态有对接）的 token 消息、工具调用生命周期、共享状态同步、生成式 UI 指令和人工中断/审批（human-in-the-loop）传给前端 —— 避免每换一个后端 Agent 框架就重写一套聊天状态协议；标 `🧪` 因为协议与对接包在 2026 年仍高速演进，需前后端锁定兼容版本。
- **[CopilotKit](https://github.com/CopilotKit/CopilotKit)** (`CopilotKit`) 🌍 🧪 🟢 🏠 — MIT 应用内 Copilot 与生成式 UI 前端栈（`v1.93` line Dec 26，主干活跃）——把 AI 助手直接嵌入现有业务页面，让模型读取受控的应用上下文（当前选中的订单/病例/报表 ID）并在页面里渲染可操作组件卡片 —— 适合给存量业务系统"加一层 AI 操作助手"而不是另开一个独立聊天网站。务必让其在 UI 内提出的敏感操作（改单、退款、导出）走显式审批按钮和后端权限校验。
- **[assistant-ui](https://github.com/assistant-ui/assistant-ui)** (`assistant-ui`) 🌍 🧪 🟢 — MIT TypeScript/React AI 聊天界面组件库（active Jan 1）——与 `shadcn/ui` 风格契合的可组合消息线程、流式状态、分支重生成、附件和工具调用展示原语 —— 不想从零手写消息列表状态机、又希望界面源码可改的团队很实用；与企业自研后端配合时写好流协议适配层。
- **[Streamdown](https://github.com/vercel/streamdown)** (`vercel`) 🌍 🧪 🟢 — Vercel 面向 **LLM token 流式输出设计**的 Markdown 渲染器（`LICENSE` 原文 Apache-2.0，`streamdown@2.8` tag 线，active Dec 22）——解决模型逐字吐出内容时 Markdown 代码围栏/表格尚未闭合导致的闪烁和排版乱跳，作为 `react-markdown` 的流式替代场景使用；生产静态安全笔记仍需配合 DOMPurify 处理富文本/SVG。
- **[DOMPurify](https://github.com/cure53/DOMPurify)** (`cure53`) 🌍 ⭐ 🟢 🏠 — **Apache-2.0** XSS 消毒库（`LICENSE` 原文 Apache-2.0）——**所有渲染模型生成 HTML、富文本或 SVG 的前端组件都必须在 DOM 挂载前过 DOMPurify（或在 Markdown 渲染器禁用原生 HTML + 白名单标签）**。LLM 输出是不可信输入：攻击者在文档/RAG 语料里埋提示注入让模型输出恶意 `<img onerror>` / 恶意链接，一旦原样 `dangerouslySetInnerHTML` 渲染就会窃取用户会话和内网 Token（对应 §12 OWASP LLM Top 10 "不当输出处理"）。
- **[Shiki](https://github.com/shikijs/shiki)** (`shikijs`) 🌍 ⭐ 🟢 — MIT 基于 TextMate 文法的高质量语法高亮器（`v4.8` release 线 Dec 29）——用于 AI 代码助手/IDE 界面中代码块高亮；流式场景只在完整代码块或节流后高亮（或配合 Shiki 的流式转换工具），避免每个 token 重跑全量文法解析卡 UI 线程。
- **[TanStack Query](https://github.com/TanStack/query)** (`TanStack`) 🌍 ⭐ 🟢 — MIT 服务端状态管理库 —— 负责 AI 任务的请求缓存、取消（abort）、重试、乐观更新和后台轮询。**架构分工建议**：把"单次运行任务/资源状态"放 TanStack Query，把"逐 token 高频 delta"放在局部流缓冲或 `requestAnimationFrame` 节流渲染，别每来一个 token 就更新全局 store 触发整棵组件树重渲染（这是流式 AI 前端卡顿最常见根因）。

**Design tokens, component workshop & verification · 设计令牌、组件工坊与质量验证（让审美闭环可验收）**
- **[Style Dictionary](https://github.com/style-dictionary/style-dictionary)** (`style-dictionary`) 🌍 ⭐ 🟢 — （— 规范主仓由 `amzn/style-dictionary` 迁入）Apache-2.0 跨平台设计令牌（Design Token）构建系统（`v5.8` release 线 Dec 16）——一份 JSON token 源文件自动编译成 CSS 变量、Tailwind 主题配置、TypeScript 常量以及 iOS/Android 原生常量 —— 让 Web 组件库、移动端、Figma 导出值共用同一套真源，AI 改主题只改 token 不改散落各处的颜色值。
- **[Storybook](https://github.com/storybookjs/storybook)** (`storybookjs`) 🌍 ⭐ 🟢 🏠 — MIT 组件开发与文档工坊（`v11` release 线 Dec 2026）——把每个按钮、弹窗、空状态、错误态、加载骨架屏做成独立可点开的 Story —— 用于企业自研组件目录验收和 `DESIGN.md`/Skill 产出后的组件级走查，不用每次启动整套带权限的业务系统。
- **[Playwright](https://github.com/microsoft/playwright)** (`microsoft`) 🌍 ⭐ 🟢 🏠 — Apache-2.0 跨浏览器 E2E 与截图测试框架（`v1.66` line Dec 18）——**审美 Skill 闭环里不可替代的"眼睛"**：Agent 改完页面后自动在桌面/移动端宽度截图，让视觉模型审查布局溢出/对齐/配色问题，再把关键页面纳入视觉快照回归测试（也可配合 §09 的 Chrome DevTools MCP / Playwright MCP 做交互式调试）。
- **[axe-core](https://github.com/dequelabs/axe-core)** (`dequelabs`) 🌍 ⭐ 🟡 🏠 — MPL-2.0 自动化 Web 无障碍测试引擎（`v4.14` release 线 Nov 2026；`🟡` 文件级 copyleft —— 作为测试工具调用不影响业务代码，修改分发引擎本身需守 MPL）——嵌入 Storybook 测试或 Playwright CI 自动检查对比度不足、按钮无文本标签、表单控件无 label、键盘焦点缺失等问题。医疗、金融、政务或出海面向公共部门的应用，WCAG 无障碍合规往往比"看起来炫"更硬。

> 🔗 **与清单其他层联动：** 页面里直接对话的后端编排看 [§08 LangGraph / Microsoft Agent Framework](#08--orchestration-frameworks--agents)，Agent 工具接入看 [§09 MCP](#09--mcp--tools--skills)，模型入口与限流审计统一走 [§06 Gateway](#06--gateway--routing--api--cost-governance)，上线前模型与界面红队测试看 [§11 promptfoo](#11--evaluation--observability--guardrails--governance) 与 [§12 AI 安全](#12--security-red-teaming--aiagent-defense)，代码评审和技能包看 [§14](#14--vibe-coding--enterprise-rd-enablement)。前端选型配套的数据分级、补丁与退出条件已整理进 [前端引入卡](docs/adoption-cards/08-frontend-and-ai-ui.md)。

---

## Contributing

PRs welcome — see **[CONTRIBUTING.md](CONTRIBUTING.md)**. The short version:

1. **One project per PR**, in the right section and thematic subgroup (then maturity `⭐` → `🧪` → `👀` and alphabetical order within a flat list); never place archived/sunset projects in tagged adoption lists.
2. **License + maturity tags are mandatory on adoption entries** (reference links and untagged sunset notes intentionally omit them); use one license tag and state checkpoint/open-core exceptions in prose.
3. **Every entry must link to its first-party source** (official org repo or official HF model card for weights).
4. **Maintainer review before merge:** link validity, full LICENSE text (not just SPDX — check `ee/`/`enterprise/` and weight commercial/MaaS terms), active maintenance in the last ~6 months, and no archive/EOL notice. `scripts/audit.py` fails tagged lines that link to archived repos.
5. **One sentence** on *which layer it fits and what problem it solves*, plus decisive caveats — no marketing fluff or volatile star counts.
6. Closed/commercial products don't go into tagged OSS lists; if there's an OSS core, link the core (`🟡` for open-core). Closed frontier models or proprietary clients appear only in explicitly labeled **untagged comparison/reference blocks**.

> 🤖 A [GitHub Action](.github/workflows/links.yml) checks every link on each PR, and the [`scripts/audit.py`](scripts/audit.py) helper cross-checks stars + license against the GitHub API.

## Disclaimer

This list is a **decision aid**, not legal, compliance, or procurement advice. Final license, compliance, and security judgments rest with your company's legal, compliance, and security teams. Tags can go stale as projects evolve — always confirm against the project's current upstream state before adoption.

本清单为引入决策的**辅助参考**，不构成法律、合规或采购建议。引入前请以项目官方仓库的当前状态为准。

---

<div align="center">

### ⭐ Star history

[![Star History Chart](https://api.star-history.com/svg?repos=caiohome/awesome-caio&type=Date)](https://star-history.com/#caiohome/awesome-caio&Date)

**Maintained with ☕ by [CAIO之家 · caiohome.com](https://www.caiohome.com)** — the home for Chief AI Officers.
Content licensed under [CC BY 4.0](LICENSE). *Attribution: "Awesome CAIO — caiohome.com".*

<sub>If this saved you one bad procurement decision, give it a ⭐ and pass it to your AI lead.</sub>

</div>
