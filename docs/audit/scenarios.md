# Scenario stress-test: can four buyers build a stack from the CAIO List alone?

Reviewed 2027-01-02 against `README.md` (1,423 lines), `docs/adoption-cards/01–08` and `bundle/`. This was read-only: no repo files were edited. Line numbers refer to `README.md` unless another file is named. I read it as a skeptical enterprise architect. Where outside knowledge was needed to close a gap, it is labelled **[outside]**.

Breakpoint types: **A** no default for a layer · **B** options with no way to choose · **C** the list contradicts itself · **D** a procurement, security or legal question it doesn't answer · **E** navigation failure.
Confidence shows how well the list supports the pick: **H** clear default plus a card · **M** an entry exists but the choice is my inference · **L** I chose it myself or the list barely covers it.

Mechanical check: every `#anchor` link in README, cards and bundle resolves (a script check found no broken anchors). All the **E** findings below are *semantic*: the link works but lands somewhere that doesn't help with the decision.

---

## P1 — Regulated bank (EU + CN), on-prem RAG over internal policies, PII, audit trail, EU AI Act, no egress

### Stack

| Layer | Pick | README lines | Conf. |
|---|---|---|---|
| Open-weight model | Two residency builds. **EU:** Gemma 4 / gpt-oss / Mistral Small 4 (Apache). **CN:** Qwen4-35B-A3B / DeepSeek-V4.1-Flash | 167, 284–285, 293, 295, 297; card 01 | M — the starter stack puts Chinese-origin models first and never covers origin risk for an EU bank |
| Inference | vLLM (SGLang as warm failover) | 168, 370, 372; card 02 | H |
| Serving orchestration | KServe or Ray Serve (llm-d is only 🧪) | 169, 387, 390–391 | M |
| LLM gateway + audit | Higress (pure Apache; card 02 prefers it for air-gap) | 170, 413; card 02 | M — the starter table lists LiteLLM first |
| PII redaction | Presidio + OpenAI Privacy Filter, wrapped by `bundle/skills/pii-redaction-gate` (fail-closed) | 587, 589, 643; bundle skill | H (EN) / L (CN IDs, Chinese names) |
| RAG engine | RAGFlow | 172, 528 | M — the entry is one line |
| Parsing | Docling (clean license) plus Nemotron 3.5 Parse as a pilot; MinerU only after a terms review | 534–536 | M |
| Embeddings + serving | BGE-M3 / BGE-Reranker on TEI | 523, 525 | H |
| Vector store | Milvus (scale) or pgvector (lean) | 516, 518 | L — no threshold for choosing |
| Chat / assistant UI | Onyx (the only entry claiming document-level permissions, 🟡 `ee/`) vs Open WebUI (in the bundle, 🟡 custom) vs AnythingLLM (🟢) | 757–758, 796; bundle compose | L |
| Agent runtime | LangGraph; MCP through ContextForge | 445, 491; cards 03 and bundle | H |
| Observability / eval | Langfuse self-hosted (MIT core, no `ee/`) + promptfoo + Ragas | 566–567, 573 | H |
| Guardrails | NeMo Guardrails + gpt-oss-safeguard | 584–585 | M — the NeMo entry is three words |
| Immutable audit store | Not named. WORM is mentioned only for SOC (610); gateway logs go "to SIEM" (card 02) | 610 | L |
| Identity / SSO / ACL-aware retrieval | **none** | — | — |
| Security baseline | Trivy, garak/PyRIT, SkillSpector/MCP Scanner, nono, cosign + `stage_gate.py` | 175, 604–610; card 05; bundle | H |
| Data plane | PostgreSQL + SeaweedFS | 173, 950, 974 | H |
| Regulation mapping | One EU AI Act link + one CAC agent-regulation link | 680–681 | L |

### Breakpoints

| # | Type | Description | Refs | Sev. |
|---|---|---|---|---|
| P1-1 | D | **The EU AI Act is one link.** Nothing on risk classification (is a policy RAG assistant limited-risk or transparency-only?), deployer duties, logging/record-keeping, AI literacy, or how GPAI model provenance affects the deployer. No mapping from listed tools to obligations. | 680 | high |
| P1-2 | D | **Nothing on data protection law.** GDPR and PIPL are absent, as are cross-border transfer (EU↔CN), DPIA/PIA and retention policy. The list never says a bank operating in both regions needs two isolated deployments. | — (grep: no GDPR/PIPL/DPIA/cross-border) | high |
| P1-3 | D | **Model origin risk is ignored.** The default models are 🇨🇳 Qwen/DeepSeek. An EU bank's model-risk/procurement team will ask about origin, training-data provenance and sanctions screening. The 🇨🇳/🌍 tag exists but no guidance is attached. The Western backup differs between the starter stack (Gemma 4 / Muse Glimmer) and card 01 (Gemma 4 / gpt-oss); see C-1. | 167, 284–285; card 01 | high |
| P1-4 | A | **No identity/ACL layer.** A policy assistant must enforce who can retrieve which document. There is no IdP (Keycloak is absent) and no guidance on permission-aware retrieval. Only Onyx mentions "document-level permissions", and it's 🟡 open-core with no proof that feature is in the MIT core. | 757–758 | high |
| P1-5 | B | **Chat front-end: no default.** Open WebUI (bundle; custom license with a branding clause above 50 users), AnythingLLM (MIT), Onyx (open-core), MaxKB (GPL), WeKnora, Dify, or the RAGFlow UI. No criteria are given. | 757–762, 796; bundle/stack | high |
| P1-6 | C | **The bundle contradicts the starter stack.** The bundle compose runs Ollama + pgvector + ContextForge + Open WebUI. It has no gateway, no Langfuse, no RAG engine and no parser. Yet `enterprise-rag-query` / `kb-researcher` assume RAGFlow/Milvus at `kb.internal`, and nothing deploys them. A "no-egress" reviewer gets two different reference architectures. | 165–176 vs bundle/stack/docker-compose.air-gap.yml, bundle/mcp/servers.json | high |
| P1-7 | C | **RAGFlow's default compose ships Silo (🔴 AGPL)** as its `minio` service (stated at 973). The starter stack's RAG row says "same (all 🏠)" with no license warning, while the data-plane row says to use SeaweedFS. The default RAG pick silently drags in a 🔴 component. | 172–173, 528, 973 | med-high |
| P1-8 | A | **No tamper-evident audit store is named** for prompts, retrievals and answers, which a banking auditor will demand. WORM appears only in the SOC table. Langfuse isn't positioned as a system of record, and its retention and deletion (right to erasure) aren't discussed. | 610, 573; card 02 | med |
| P1-9 | D | **Chinese-language PII is unaddressed.** Nothing says whether Presidio or Privacy Filter handles Chinese ID numbers, names or bank-card formats. The bundle skill says "plus your custom recognizers" without guidance. | 587, 589; bundle skill | med |
| P1-10 | D | **No vendor-support or SLA answer** for any default (vLLM, RAGFlow, Milvus, Higress). A bank's third-party risk process will require one. The phrases "commercial support" and "vendor support" never appear. | — | med |
| P1-11 | D | **SBOM format and model provenance are undefined.** SBOM is required in prose (613, 813) but no format (CycloneDX/SPDX) or weight-provenance attestation is named. | 619, 661, 813 | med |
| P1-12 | B | **Parser choice is ambiguous.** The starter row lists "MinerU (🟡) / Docling" and in the same cell says Docling avoids MinerU's terms. Which is the default? | 172, 535–536 | low-med |
| P1-13 | B | **Milvus vs pgvector has no scale trigger.** Starter = Milvus, bundle = pgvector, §21 = pgvector for the lean case. | 172, 516–518, 941; bundle | low |
| P1-14 | E | Every starter-stack link goes to a **section top** (for example `#10--rag…`), not to the entry. Finding "RAGFlow" means scanning a ~40-line section. | 165–176 | low |

**Time to decision:** about **8–12 weeks**. Technical stack selection takes roughly 1 week. Most of the time goes to legal, DPO and model-risk work that the list doesn't support: EU AI Act classification, GDPR/PIPL transfer, model origin, and vendor-support sourcing.

---

## P2 — Chinese SOE, 信创: Ascend, domestic OS/DB, internal workflow agent, air-gapped

### Stack

| Layer | Pick | README lines | Conf. |
|---|---|---|---|
| Chips / base stack | Ascend + CANN / MindSpore | 176, 790, 852–856 | M — the entry is one line |
| Domestic OS | **none** (no openEuler or Kylin) | — | — |
| Domestic DB | OceanBase or TiDB (🇨🇳, Apache). No 🛡️ tag, no 信创 catalog statement, no 达梦/openGauss/GaussDB | 951–952 | L |
| Models | Qwen4-35B-A3B / DeepSeek-V4.1-Flash / GLM-5.3-Flash (MIT). openPangu 2.0-Flash (🟡, Ascend-native) as the domestic-silicon-native option | 167, 284–286, 792 | M |
| Inference | vllm-ascend (🛡️). Alternatives: MindIE (mentioned, no entry), xLLM, LMDeploy | 168, 371, 374, 378, 792 | M |
| Cluster control | GPUStack (explicitly Ascend/MindIE) vs starter "Ray Serve" | 169, 390, 400 | L |
| Gateway | Higress (🇨🇳, Apache; content-safety plugins) | 170, 413 | H |
| Agent / workflow | Bisheng (Apache, low-code) or LangGraph. Deterministic approvals in Flowable; JeecgBoot/RuoYi for forms | 171, 445, 458, 1237, 1252–1253 | M |
| MCP / skills | ContextForge (air-gapped build) + SkillHub (🇨🇳) | 491, 498, 808–809 | M |
| RAG | RAGFlow + Milvus + BGE + MinerU (domestic default; check its terms) | 172, 516, 523, 528, 535 | M |
| Observability / guardrails | Langfuse + promptfoo + gpt-oss-safeguard / Higress content-safety | 174, 413, 573, 585 | L — no domestic or CN-regulatory content-safety default |
| Air-gap staging | `bundle/` + `stage_gate.py --mode production`, with ModelScope as the weight source | 801–813; bundle/README; 824 | H |
| Regulation | CAC agent regulation link; 等保 only inside a skill-pack description | 599, 658, 681 | L |

### Breakpoints

| # | Type | Description | Refs | Sev. |
|---|---|---|---|---|
| P2-1 | A | **No domestic OS layer at all** (openEuler, Kylin/麒麟, UOS), and no statement of which defaults build or run on them or on ARM/Kunpeng. 信创 is defined only as silicon (🛡️ = "adapted to Ascend / domestic silicon"). | 89; grep: no openEuler/Kylin/Kunpeng | high |
| P2-2 | A | **No domestic DB in the 信创 sense.** OceanBase and TiDB are listed as generic distributed SQL with no 🛡️ tag and no catalog or certification note. 达梦, openGauss, GaussDB and KingbaseES are absent. The starter "Data plane" Xinchuang column just says "same". | 173, 951–952 | high |
| P2-3 | D | **Model-to-Ascend compatibility isn't stated.** vllm-ascend says to "validate exact model-card op support per release", but nothing says whether Qwen4-35B-A3B or DeepSeek-V4.1-Flash (the defaults) run on vllm-ascend v0.30. That is the single most important P2 fact. | 168, 371; card 02 | high |
| P2-4 | B | **Ascend serving has no selection rule.** The options are vllm-ascend, MindIE (no entry), omni-infer (mentioned once), xLLM, LMDeploy, GPUStack and Xinference. The starter stack picks "Ray Serve" as the Xinchuang orchestration swap, yet GPUStack is the only entry that claims Ascend scheduling. | 169, 371–378, 400, 792 | high |
| P2-5 | D | **China GenAI compliance is missing.** Nothing on generative-AI service filing or algorithm registration (备案), content-safety obligations, 等保 2.0 level mapping for the AI platform, or commercial cryptography (商用密码/SM2/SM4). The only pointers are one CAC link and 等保 mentions inside a skill pack. | 599, 658, 681; grep: no 备案/密码 | high |
| P2-6 | C | **The 🛡️ tag is inconsistent.** Higress is described as having a "good Xinchuang story" and Bisheng is the starter-stack Xinchuang swap, but neither carries 🛡️. The Legend defines 🛡️ narrowly, so readers can't tell whether untagged items were tested on Ascend or domestic OS. | 89, 171, 413, 458 | med |
| P2-7 | C | **The starter "Base" row** puts MindSpore/CANN in the *default* column with "—" as the Xinchuang swap, so the stack has no NVIDIA/CUDA base row. MindSpore is a training framework, while inference is vllm-ascend, and the row blurs the two. | 176 | med |
| P2-8 | A | **Guardrails and observability are all Western** (NeMo = NVIDIA, gpt-oss-safeguard = OpenAI, Langfuse = ClickHouse). There is no CN-origin content-safety or LLM-observability default, though SOE procurement commonly asks for a domestic supplier **[outside]**. | 573, 584–585 | med |
| P2-9 | D | **Foreign-vendor and supply-chain questions go unanswered.** Several 🌍 defaults (LangGraph, MAF, Langfuse, ContextForge) have US vendors. The list doesn't address SOE rules on foreign components, or whether those should be mirrored and forked internally. | 171, 174, 491 | med |
| P2-10 | C | **The bundle's default runtime is Ollama** (no Ascend support claimed). The Xinchuang path is only a comment ("swap for vLLM or Xinference") and doesn't name vllm-ascend. | bundle/stack/docker-compose.air-gap.yml | med |
| P2-11 | E | **The starter "Base" link goes to §16**, whose MindSpore entry is one line ("Ascend training/inference stack") with no versions, no model matrix and no ops notes. Domestic accelerators other than Ascend (Cambricon, Hygon, Moore Threads, Biren) are listed as websites only, with no software-stack entries. | 176, 790, 856 | med |
| P2-12 | D | openPangu Ultra is **EU-disallowed and gated**; its "export/territory check" is noted but never explained. Fine for a CN SOE, but its license terms aren't summarised. | 792 | low |

**Time to decision:** about **10–16 weeks**. Air-gap staging is well covered by the bundle and `stage_gate`. The OS, DB and certification layers, the Ascend model-support matrix and China compliance all have to come from outside the list: vendor PoCs on Ascend plus the 信创 catalog **[outside]**.

---

## P3 — Discrete manufacturer: ERP/MES/CAD data into an engineer copilot and a shop-floor assistant; OT/IT security

### Stack

| Layer | Pick | README lines | Conf. |
|---|---|---|---|
| ERP (system of record) | If buying open: Odoo CE / ERPNext / OFBiz. **Brownfield SAP or Kingdee is the realistic case**, where only SAP Cloud SDK for AI and Kingdee Skill Publisher (👀) are covered | 469, 505, 1179–1181; card 07 | L |
| MES | **none** | — | — |
| PLM / BOM master | **none** (BOM is mentioned only inside card 07 rules) | card 07 | — |
| CAD data access | CadQuery / build123d for generated parts. OCCT for STEP. CADCraft MCP (🧪, DXF only; DWG partial and lossy) | 1146, 1150–1153 | M for generated CAD, L for reading proprietary native CAD |
| OT ingestion | Node-RED (MQTT/Modbus/OPC-UA) → Kafka | 1025, 1165 | M |
| MQTT broker / OPC-UA server | **none** (1167 says "MQTT brokers above", but none are listed) | 1167 | — |
| Time-series store | QuestDB / VictoriaMetrics / GreptimeDB / TimescaleDB | 963–968 | L |
| HMI / dashboards | FUXA (read-only supervisory) + Superset | 1166, 1021 | M |
| Engineer copilot | LangGraph + RAGFlow over manuals and specs; MCP to CAD/ERP APIs; card 07 draft-write scopes | 445, 528; card 07 | M |
| Shop-floor assistant (edge) | Gemma 4 E2B/E4B or Nemotron 3.5 Bolt on llama.cpp/Ollama | 293, 298, 375, 795 | L — no edge deployment guidance |
| OT security | Wazuh / Falco / Trivy. Nothing OT-specific | 662–663 | L |
| Data plane | PostgreSQL + Iceberg + Flink CDC / SeaTunnel + Debezium | 173, 1027–1029 | H |

### Breakpoints

| # | Type | Description | Refs | Sev. |
|---|---|---|---|---|
| P3-1 | A | **No MES layer.** No open MES, no ISA-95 model, and no guidance on connecting an AI copilot to an existing MES. §20 itself says manufacturing returned "effectively zero" OSS cores, but offers no bridge pattern. | 897; grep: no MES/ISA-95 | high |
| P3-2 | A | **No PLM / engineering-BOM master.** Card 07 forbids agents from "overwriting master CAD/BOM files", but the list never names where that master lives. | card 07 exit triggers | high |
| P3-3 | D | **No OT/IT security framework.** IEC 62443, the Purdue/zone model, data diodes, OT network monitoring (no Zeek/Suricata-class entry) and the IT/OT DMZ for an agent reaching Node-RED are all missing. The only safeguard is FUXA's "never in safety loops". | 1165–1167; grep: no 62443/Zeek | high |
| P3-4 | C/E | **Dangling cross-reference.** ThingsBoard says "prefer Node-RED/FUXA or **MQTT brokers above**", but no MQTT broker (Mosquitto, EMQX, …) appears anywhere. | 1167 | med |
| P3-5 | A | **Brownfield ERP is uncovered.** The business-system sections assume you adopt an *open* ERP. Most manufacturers run SAP, Kingdee or Oracle. Connector and RFC/OData access patterns, data extraction and licensing (indirect-access fees **[outside]**) are missing. | 1171–1200; 469, 504 | high |
| P3-6 | D | **Native CAD formats are unsolved.** The real corpus is SolidWorks, CATIA, NX, Creo and DWG. The list covers DXF (CADCraft 🧪, with an entity-loss warning) and STEP via OCCT, and says nothing on extracting metadata or geometry from proprietary native files for RAG. | 1146, 1153 | high |
| P3-7 | B | **Time-series store: no default.** Four engines (QuestDB, VictoriaMetrics, GreptimeDB, TimescaleDB 🟡) with no "plant telemetry → pick X" rule, even though §21 has a "pick one" habit elsewhere. | 963–968 | med |
| P3-8 | A | **No edge-assistant pattern.** The shop floor needs offline, rugged, voice or noisy-environment support. The list gives 📱 model tags but no edge runtime plus device-management default, and no speech (ASR/TTS) layer at all **[outside]**. | 293, 298, 375, 795 | med |
| P3-9 | D | **Machine-data ownership and IP are unaddressed.** Nothing covers OEM machine-data licensing or the export-control classification of engineering drawings (dual-use CAD) **[outside]**. | — | med |
| P3-10 | C | **The §20 bridge table** points manufacturing to §23 "Node-RED flow API" and CADCraft "原生 MCP". But CADCraft is 🧪 early development, and Node-RED has no MCP or agent guidance, so the bridge overstates readiness. | 924–929, 1146, 1165 | low-med |
| P3-11 | E | The top nav "🏢 Business Apps" jumps to **§22 3D/Media**, not to §23 Industrial or §24 ERP. | 20 | low |

**Time to decision:** about **12–20 weeks**. MES, PLM, brownfield ERP integration and OT security must be designed almost entirely from outside knowledge. The list only helps with the AI layer and the data plane.

---

## P4 — 2,000-engineer software company: AI coding agents + internal AI-streaming UI, two-vendor hedge, exit plan

### Stack

| Layer | Pick | README lines | Conf. |
|---|---|---|---|
| IDE agent | Cline (primary) + Kilo Code (alternative) | 705–706; card 04 | H |
| CLI agent | OpenCode + Qwen Code (the two-harness rule) | 717, 719; card 04 | H |
| Models — vendor A / B (closed lane) | Anthropic Opus/Sonnet 5.6 + OpenAI GPT-6.2 Sol / 6.3 Astra, pinned IDs through the gateway | 303–311; card 01 | M (non-OSS, untagged) |
| Models — open fallback | Qwen4-35B-A3B / DeepSeek-V4.1-Flash on vLLM | 167–168, 284–285 | H |
| Gateway (keys, budgets, per-user quota) | LiteLLM (needs SSO/RBAC, which sit in `enterprise/`) vs Higress vs Bifrost vs Envoy AI GW vs Kong vs Portkey | 170, 408–416; card 02 | L |
| Token efficiency | rtk / Headroom (measure pass rate) | 432–433 | M |
| Sandbox + secrets | nono (laptops/CI) + agent-sandbox (K8s) + OneCLI / Infisical + Gitleaks | 462, 626–629, 665; cards 03/05 | H |
| Skills supply chain | SkillHub (🧪) + SkillSpector + MCP Scanner; pin Superpowers | 498, 621–622, 731 | M |
| Code review / SAST | open-code-review + Semgrep + OSV-Scanner | 664, 668, 733 | M |
| Agent telemetry / shadow-AI inventory | uber/ADR | 627 | M |
| Agent eval (pass rate, cost per merged PR) | **no harness named.** SWE-agent, WorkBuddy Bench (🔴, EU-excluded), ADR-Bench | 569, 730, 627 | L |
| Extension distribution | "Internal allowlisted extension feed" (card 04), **no product named**. Verdaccio for npm | 1315; card 04 | L |
| Streaming UI | Next.js 16 + shadcn/ui (Base UI) + TanStack Query + Vercel AI SDK + Streamdown + DOMPurify | 1275, 1296, 1372–1380; card 08 | H |
| Agent↔UI protocol | AG-UI (🧪) vs CopilotKit vs assistant-ui | 1373–1375 | M |
| UI backend agents | LangGraph / Microsoft Agent Framework | 445–446 | H |
| Observability | Langfuse + OpenInference | 573, 576 | M |

### Breakpoints

| # | Type | Description | Refs | Sev. |
|---|---|---|---|---|
| P4-1 | D | **At 2,000 seats the gateway features you need sit in LiteLLM's commercial `enterprise/` tree** (SSO/RBAC/admin, per card 02). The list says to "confirm which features come from MIT paths" but doesn't say which ones do, or whether Higress, Bifrost or Envoy provide per-user virtual keys, budgets and SSO. | 170, 408; card 02 | high |
| P4-2 | B | **Gateway: nine options, no decision rule.** LiteLLM, Higress, Bifrost, Envoy AI GW, Kong, Portkey (🧪, slowing), Helicone, New-API (🔴) and Plano. The starter stack and card 02 order them differently (LiteLLM first vs Higress first). | 170, 406–416; card 02 | high |
| P4-3 | D | **The two-vendor hedge ignores commercial coding clients.** A realistic 2,000-engineer rollout includes a bought seat product (Copilot, Cursor or Claude Code) **[outside]**. The list keeps these as untagged field notes, with no contract, data-retention, IP-indemnity or exit comparison. The hedge is framed only as "open harness + gateway". | 699–701, 736; card 04 | high |
| P4-4 | A | **No coding-agent eval harness.** Card 04's exit trigger ("pass-rate regression on repository-level SWE evals") can't be measured with anything the list names. WorkBuddy Bench is 🔴 and excludes the EU; SWE-agent is an agent, not an eval default. | 569, 730; card 04 | med-high |
| P4-5 | D | **Cost model is missing.** Closed list prices exist (303–311), but there's no per-engineer TCO, no guidance on GPU sizing for an open-weight coding fallback at 2,000 users (only `llmfit`, 🧪), and no cost-per-merged-PR baseline method. | 303–311, 799; card 04 | med |
| P4-6 | A | **No private extension marketplace** (for example Open VSX **[outside]**), although card 04 requires "distribution only through an internal allowlisted extension feed pinned by hash". | card 04 | med |
| P4-7 | D | **IP and code-licensing risk of AI output** (licence contamination and attribution in generated code, model-vendor indemnity) isn't covered anywhere. A legal reviewer will ask about it. | — | med |
| P4-8 | B | **Agent↔UI protocol is ambiguous.** AG-UI (🧪), CopilotKit and assistant-ui overlap. Card 08 names the AI SDK only and omits AG-UI from its baseline, while the §26 scenario table says "AG-UI / CopilotKit as needed". | 1275, 1373–1375; card 08 | low-med |
| P4-9 | C | **Maintenance bar is applied unevenly.** Portkey (last commit May 2026, about 7.5 months) stays tagged 🧪 while the ~6-month rule moved others (Aider, One-API) to untagged notes. The same applies to ModelScan (Feb 2026, 🧪) and rerankers (Dec 2025, 🧪). | 409, 524, 623, 423, 727 | low |
| P4-10 | E | **The open-core details a procurement reviewer needs** (what's in `ee/` for Langfuse, LiteLLM, Onyx) are only in prose, and cards 02 and 04 link to section tops. There's no per-entry anchor or comparison table. | 170, 408, 573 | low |

**Time to decision:** about **4–6 weeks**. The coding-agent and frontend layers are the best-supported in the list: cards 04 and 08 have baselines, exit triggers and fallbacks. What remains is gateway feature verification, the commercial-client contract, and building an eval harness.

---

## Contradictions and weak points found during the pass (not persona-specific)

| # | Type | Description | Refs | Sev. |
|---|---|---|---|---|
| C-1 | C | **The Western backup model differs by source.** Starter stack: Gemma 4 / **Muse Glimmer 1.5** (🧪, and its own entry warns that serving-engine support is "still rolling out"). Card 01 and the card index: Gemma 4 / **gpt-oss**. | 167, 291; card 01; cards/README | med |
| C-2 | C | **The bundle's reference stack isn't the starter stack** (Ollama/pgvector/ContextForge/Open WebUI vs vLLM/Milvus/RAGFlow/Higress/Langfuse). The bundle also has no gateway and no observability. | 165–176 vs bundle/stack | high |
| C-3 | C | **Outdated Presidio link.** The bundle `pii-redaction-gate` links `github.com/microsoft/presidio`; README now says `data-privacy-stack/presidio` (ex-microsoft). | 587; bundle/skills/pii-redaction-gate | low |
| C-4 | C | **Llama is tagged ⭐** though its entry says there has been no new generation since 2025 and it is "not a new 2027 strategic default". The Legend defines ⭐ as "actively maintained". | 86, 294 | low |
| C-5 | C | **Repos with no license are tagged.** DAPO and autoresearch carry 👀🔴 although the inclusion criteria exclude "unclear licensing" (and autoresearch says it "cannot be adopted"). | 346, 694, 104–107 | low |
| C-6 | C | **Thin defaults.** RAGFlow (528), Milvus (516) and NeMo Guardrails (584) are starter-stack defaults with one-line entries: no version, no license nuance, no ops notes. Meanwhile 👀 watch items get paragraphs. | 516, 528, 584 | med |
| C-7 | D | **Cards don't cover half the starter stack.** There are no adoption cards for §05 orchestration, §09 MCP gateway, §10 RAG, §11 Govern or §16 Xinchuang, so those rows have no exit plan. | cards/README index | med |

---

## Cross-persona synthesis

### Top 10 breakpoints, ranked by decision impact (how many personas are blocked × how severe)

| Rank | Breakpoint | Type | Personas | Why it matters |
|---|---|---|---|---|
| 1 | **No regulatory-obligation mapping** (EU AI Act is one link; no GDPR/PIPL/cross-border; no China GenAI filing, 等保 or crypto) | D | P1, P2 (P3, P4 partly) | Legal review blocks go-live; the list's core promise ("what will legal/security say") isn't met for the two regulated personas. |
| 2 | **Bundle ≠ starter stack** (different runtime, vector DB and UI; no gateway or observability in the bundle) | C | P1, P2 | The air-gap buyer gets two incompatible reference architectures. |
| 3 | **No vendor-support / SLA / TCO answers** for any default | D | all | Third-party-risk and budget approval need this for every component. |
| 4 | **信创 is defined as silicon only** (no domestic OS/DB; no Ascend model-support matrix; inconsistent 🛡️) | A/C | P2 | The whole SOE persona is blocked on its defining constraint. |
| 5 | **Gateway: nine options, inconsistent ordering, critical features in paid trees** | B/D | P1, P2, P4 | The list calls the gateway the "first piece of enterprise AI infrastructure", and it's the least decidable section. |
| 6 | **No identity / ACL-aware retrieval layer** (no IdP; document permissions mentioned only in open-core Onyx) | A | P1, P3, P4 | Enterprise RAG over policies or engineering data isn't deployable without it. |
| 7 | **No MES/PLM, brownfield ERP (SAP/Kingdee) or OT-security framework** | A/D | P3 | The manufacturing persona is essentially unsupported beyond the AI layer. |
| 8 | **Model origin and provenance risk is unaddressed** despite 🇨🇳/🌍 tags, and backup models are inconsistent (C-1) | D/C | P1 (P2 reversed) | Model-risk committees will ask first. |
| 9 | **Chat/assistant front-end has no default** (Open WebUI vs AnythingLLM vs Onyx vs Dify vs RAGFlow UI vs MaxKB) | B | P1, P2, P3 | This is what end users see; licenses range from 🟢 to 🔴. |
| 10 | **Cards cover only 8 of the layers; no eval harness for the exit triggers the cards themselves define** | D/A | all (P4 acutely) | Exit plans can't be run without measurable triggers, and RAG/Govern/MCP have no exit plan. |

Honourable mentions: RAGFlow bundling Silo (AGPL) without a warning (C); dangling "MQTT brokers above" (C/E); starter links land on section tops (E).

### Sections that would benefit most from a "default pick + switch trigger" rewrite

Proposed format per section: one **Default** line, one **Switch to X when…** line per alternative, and a one-line exit trigger linking to a card.

1. **§06 Gateway** (406–425): nine flat options. Default Higress (clean, air-gap). Switch to LiteLLM for widest adapters *only if* the required features are verified in MIT paths; to Envoy AI GW if you already run Envoy; to Kong if you already run Kong. State the per-user key/budget/SSO feature matrix.
2. **§10 RAG** (510–556): vector DB (pgvector → Milvus at a stated scale), parsers (Docling default → MinerU or Nemotron Parse for CN scans or tables after a ParseBench run), memory (six options → one default).
3. **§15 KB front-ends** (755–762): choose one assistant UI per license posture, add permission-awareness as the switch criterion, and reconcile with the bundle's Open WebUI.
4. **§04 / §05 / §16 Xinchuang serving** (365–400, 784–799): add an explicit Ascend row (vllm-ascend vs MindIE vs xLLM, with a model-support matrix) and fix the starter "Base" row.
5. **§08 Agents** (440–479): 25 flat entries. Group them as code-first default / low-code default / runtime substrate / vendor SDKs, with switch triggers.
6. **§14 CLI agents** (715–725): nine CLIs; card 04 already picks two, so mirror that in the section header.
7. **§21 time-series and OLAP** (941–968): extend §21's "pick one" rule to time-series (plant/GPU telemetry).
8. **§26 component libraries** (1335–1352): 13 libraries. The scenario table is a good start; add explicit switch triggers to the entry list.

### Sections to cut, merge or move

- **Move out of the main README:** §00 Canon (~55 lines of essays), §18 Orgs, §19 Meta-lists and §17 clouds/aggregators. They're reference material with no adoption judgment and push the decision content down by about 150 lines. An appendix file would keep them.
- **Cut or spin off §22 3D/Media/Creative** (1087–1136): GIMP, Krita, Audacity and HandBrake are far from the "AI adoption" thesis, and none of the personas needed it. Keep only items with an agent or API angle (Blender `bpy`, OpenUSD, three.js) inside §23.
- **Merge §13 Autonomous Research into §08/§15.** It's mostly 👀 or unlicensed (AI Scientist 🔴, autoresearch with no license), which adds noise.
- **Merge §15 into §10** (same RAG stack; §15 already says it "sits on §10"), or make §15 only the front-end/UI decision.
- **Merge §20 with §24–§25.** §20 says departments have no OSS cores, and its bridge table already points to §24–§25.
- **Split §16** into (a) a **Xinchuang profile** (chips, OS, DB, models, serving, compliance, currently mostly missing) and (b) an **Air-gap profile** (the bundle). Each should be a full alternative column of the starter stack rather than a one-line "same".
- **Add rather than cut:** a "Regulatory & procurement" section (EU AI Act, GDPR/PIPL transfer, CN filing/等保/crypto, SBOM format, vendor-support availability per default) and an "Identity & access" layer row in the starter stack.
