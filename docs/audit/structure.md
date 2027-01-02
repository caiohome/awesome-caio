# awesome-caio — Structural Review (read-only, as of 2027-01-02)

Scope: `README.md` (1423 lines, 607 parsed list entries, **504 tagged**), `awesome.md` (1077 lines), `docs/adoption-cards/01–08`, `bundle/`, `CONTRIBUTING.md`, `.github/*`, `scripts/audit.py`. Every number below comes from the scripts in the Appendix. An "entry" means a line matching `- **[Name](url)**…`. It is "tagged" if it has a maturity or license emoji.

---

## 0. Executive summary (highest-impact findings)

1. **Leaked assistant text in published content.** `README.md:1285` and `awesome.md:983` describe Taste Skill as "你提到的热门审美技能包" ("the popular skill pack *you mentioned*"). This is conversational residue from an AI drafting session. Fix it first.
2. **§26 breaks the bilingual rule, and so does the "English-only" mirror.** All **67/67** tagged §26 entries have Chinese-dominant descriptions (e.g. `README.md:1296`, `1337`, `1372`). `awesome.md` is supposed to be English-only but has **131 CJK lines** (78 in Frontend, 19 in Data, 11 in 3D). §22/§23 entries also start with Chinese prefixes ("ArtCraft 团队 —", "官方 GitLab 仓库 —", `README.md:1116`, `1127`).
3. **The taxonomy is an append log, not a decision chain.** §00–§20 follow the chain. §21 (Data), §22–§25 (business systems) and §26 (Frontend) were appended so anchors would not renumber. Together §21–§26 hold **231 of 504 tagged entries (46%)**, and most of them are not AI-specific (§21 = 84 and §26 = 67 versus §04 = 11 and §07 = 7). Four conceptual overlaps cause real duplication: §10↔§15, §08↔§09↔§12 (sandboxes, MCP gateways), §05↔§21 (cluster scheduling) and §16 (a control plane that also holds products).
4. **The sorting rule in CONTRIBUTING is fiction.** 37 of 83 consecutive tagged runs break the ⭐→🧪→👀 order and 64/83 break alphabetical order. **8 of the 9 flat lists** break the maturity rule. In practice the order is editorial importance. "One project per PR" was also broken by PR #3 (hundreds of §21–§25 entries) and PR #6.
5. **README↔awesome.md entries are in excellent sync.** All **504/504** tagged entries were compared (not a 40-entry sample): 0 missing, 0 tag-word mismatches, 0 deployment-word mismatches. What *is* wrong: 4 README entries have no origin tag (`329, 330, 1006, 1007`). The awesome.md TOC lists 5 sections twice (`awesome.md:28–32`). awesome.md leaves out §18 Orgs entirely and the second links of combined entries (Dynamo, OpenLLM, CANN).
6. **Governance is thin compared with external frameworks.** Standards are linked (`README.md:671–681`: OWASP, ATLAS, NIST AI RMF, COSAiS, EU AI Act), but there is **no tooling for the AI lifecycle system of record**: MLflow, Kubeflow and any model registry all have 0 mentions. Fairness/explainability (AIF360, Fairlearn: 0), drift monitoring (Evidently: 0), content provenance (C2PA/watermark: 0) and AIBOM/CycloneDX (0) are also missing. ISO/IEC 42001 is never mentioned. The only **High** gap is the model registry / lifecycle system of record, because the platform decision has no guidance at all.
7. **Prose is time-sensitive and will rot.** **239/1423 lines** (and 196/607 entries, 32%) contain "2026"/"2027". 86 lines carry exact dates, 160 carry version strings and 47 lines exceed 600 characters. Description length is p50 202 / p90 405 / p99 689 characters, against a "one sentence" rule. Two claims expire within 30 days: MiniMax M4 "ETA Jan 4, 2027" (`README.md:42`, `288`) and DeepTeam "deprecates Jan 30, 2027" (`48`, `568`, `643`). The header line "275 repos at audit start" (`README.md:34`) no longer matches the current **482 distinct tagged GitHub-repo entries**.
8. **⭐ is inflated in the business and application layers.** ⭐ share is 92% in §24, 90% in §25 and 79% in §22/§23, against 24% in §09 and 45% in §10. Some ⭐ descriptions contradict the tag: Llama ⭐ says "not as a new 2027 strategic default" (`294`), and nanobot ⭐ says "`v0.5`, fast-moving" (`465`). A personal account (Karpathy, `350`) is tagged ⭐🟢 as an "adoption entry".

---

## 1. Taxonomy: is §00–§26 MECE?

### 1.1 Literal duplicates (same URL in more than one section)

Script `struct_analyze.py` normalizes URLs to `host/org/repo`.

| URL | Sections (line, tagged?) | Verdict |
|---|---|---|
| `github.com/deepseek-ai/open-infra-index` | §03 `357` (tagged ⭐🟢), §19 `887` (untagged) | Tagging an index repo as an adoption entry is odd. Keep it in §19 only. |
| `github.com/punkpeye/awesome-mcp-servers` | §09 `487`, §19 `890` (both untagged) | Duplicate meta-list. Keep it in §19. |
| Inline links, not entries: 7 model-org URLs (`deepseek-ai`, `QwenLM`, `zai-org`, `MoonshotAI`, `MiniMax-AI`, `meta-llama`, `mistralai`) | §01 entries **and** §18 org index | §01 "entries" are org pages, not projects, so §01 and §18 overlap by design. |
| `huggingface.co/nvidia/nemotron-3.5-decision-8b` | §01 and §06 (tagged entry `Nemotron 3.5 Decision`) | Reasonable (model used as a router), but it is the same artifact in two places. |
| `huggingface.co/nvidia/nemotron-3.5-parse` | §01 and §10 | Same pattern. |
| `bh-rat/awesome-mcp-enterprise`, `modelcontextprotocol`, `karpathy`, `datawhalechina` | §09/§18/§19/§02/§21 | Meta-lists and orgs repeated. |

Name collisions with *different* projects: **Shannon** (`KeygraphHQ/shannon` §12 vs `Kocoro-lab/shannon` §08) and **MindSpore** (GitHub §16 vs mindspore.cn §17). DeerFlow appears in §08 `449` and again as a cross-reference pseudo-entry in §13 `695` (with an origin tag but no maturity or license).

Literal duplication is low: 15 cross-section links, 2 duplicated entries. The real MECE problem is **conceptual**.

### 1.2 Conceptual overlaps (evidence = entry placement)

| Overlap | Evidence | Problem |
|---|---|---|
| **§10 RAG vs §15 Internal KB** | §10 has RAG *platforms* (RAGFlow, FastGPT, LightRAG) and web ingestion (Crawl4AI). §15 has KB *apps* (AnythingLLM, Onyx, MaxKB, WeKnora, Khoj) and crawlers (Firecrawl, Scrapy, Crawlee, Trafilatura). | Crawlers are split across two sections. "RAG platform" vs "KB app" depends on a UI distinction the reader can't predict. |
| **§13 Research vs §15 "Scientific research, documents & literature"** | §13: GPT-Researcher, AI Scientist, Tongyi DeepResearch. §15: PaperQA2, STORM, Zotero. | Deep-research agents are split. |
| **§08 Agents vs §09 MCP vs §12 Security vs §06 Gateway** | Sandboxes appear in §08 (`agent-sandbox`, OpenSandbox) **and** §12 (nono, NemoClaw). MCP gateways (Microsoft MCP Gateway, ContextForge, ToolHive, Archestra) sit in §09, while LLM gateways sit in §06 and MCP scanners in §12. | "Gateway" and "sandbox" decisions each span 2–3 sections. |
| **§07 Context vs §10 memory** | §10 "Web ingestion & memory": mem0, MemPalace, Hindsight, OpenViking, TencentDB Agent Memory. §07: LLMLingua, kvpress, Repomix. | Agent memory is context engineering, but it lives under RAG. |
| **§11 Governance vs §12 Security** | Guardrails (Llama Guard, Presidio, Agent Governance Toolkit, OpenAI Privacy Filter) in §11; red-team in §12; standards (NIST AI RMF, EU AI Act) in §12 `676–681`. | "Governance" is in the §11 title, but the governance *references* live in §12. |
| **§05 Serving orchestration vs §21 Layer-3 scheduling** | §05: K8s scheduler-plugins, llm-d, Ray. §21 `1053+`: Volcano, Kueue, YuniKorn. | GPU admission / gang scheduling is one decision split across two sections. |
| **§16 Private/Xinchuang/Edge** | The Decision Chain calls §16 a *cross-cutting control plane* (`README.md:116`), yet it holds products: Ollama, LocalAI, Jan, Open WebUI, MindSpore, openPangu. §17 also has "Domestic compute stacks". | Local runtimes belong with §04. MindSpore belongs with §02/§04. Xinchuang is already a tag (🛡️, used by only **9** entries). |
| **§20 Department apps vs §24/§25** | §20: Chatwoot, Frappe Helpdesk, frePPLe. §24: ERP/CRM. §25: Zammad, GLPI (ITSM). | Helpdesk/ITSM and supply chain are each split. |
| **§08 low-code vs §25 low-code / §21 schedulers** | Dify, n8n, Langflow (§08) vs Appsmith, ToolJet, NocoBase, NocoDB (§25) vs Airflow, Prefect (§21). | Three homes for "workflow". |
| **§09 skills vs §14 skills vs §26 taste skills** | §09: agent-skills, awesome-claude-skills. §14: Superpowers, mattpocock/skills. §26: Taste Skill, Impeccable, `frontend-design`. | Skills are sorted by the domain they target instead of by packaging/governance. |
| **§22–§26 fit** | The diagram links §22–§25 with a dotted "agent tools over API/MCP" edge and places §26 between APP and BIZ (`README.md:133–137`). | These sections are *systems agents act on* or *UI delivery*, not adoption layers of AI. |

### 1.3 Decision chain or append log?

§01→§16 roughly follow a chain: model → tune → kernels → serve → schedule → gateway → context → agents → tools → RAG → eval → security. §13–§15 are already use-case buckets. §17–§19 are reference material. §20 is outcomes. **§21–§26 are a pure append log**, acknowledged in AGENTS.md ("appended at end so §00–§20 anchors never renumber"). The diagram has to compensate with non-monotonic edges: `DAT→APP`, `SUITE→WEB→BIZ`. Section size no longer reflects decision weight. §26 alone (67 entries) is larger than §04+§05+§06+§07 combined (44).

### 1.4 Proposed target taxonomy (same scope, regrouped)

Keep the numeric anchors as stable IDs, but present them in **Parts** in Contents and the diagram. Relocate the few products that sit in the wrong section (crawlers, memory, sandboxes, MCP gateways, local runtimes, GPU schedulers). No new scope. The Parts reflect three kinds of decision: *build the AI runtime*, *feed and control it*, and *connect it to the business*. Xinchuang/air-gap becomes a tag plus a guidance section instead of a product bucket.

| Part | Sections (existing IDs) | Moves |
|---|---|---|
| A · Orientation | 00 Canon, Legend, Starter Stack | — |
| B · Model layer | 01 Models, 02 Post-training (optional), 03 Kernels | open-infra-index → 19 |
| C · Runtime | 04 Inference (+ local/desktop runtimes from 16), 05 Serving & GPU scheduling (+ Volcano/Kueue/YuniKorn cross-ref from 21) | MindSpore/CANN → 02/04 with 🛡️ |
| D · Access & context | 06 LLM **and** MCP gateways, 07 Context & memory | MCP gateways from 09; memory group from 10 |
| E · Data & knowledge | 21 Data plane, 10 Retrieval & parsing, 15 Knowledge apps & ingestion (all crawlers here) | Crawl4AI → 15; merge §15 science group into 13 |
| F · Agents & use cases | 08 Frameworks (code-first / low-code), 09 Tools & skills (all skill packs), 13 Research, 14 Coding, 20 Department outcomes | Sandboxes → 12; §14/§26 skill packs cross-listed in 09 |
| G · Control planes | 11 Evaluate & observe, 12 Security (incl. sandboxes), **16 Sovereignty & governance** (standards/regulation refs moved from 12, air-gap bundle, residency) | Turns §16 into the real cross-cutting plane |
| H · Systems agents act on | 22–25 business systems, 26 UI delivery | Reframe as "adjacent systems" with a lighter maturity/description budget |
| I · Sourcing | 17, 18, 19 | — |

---

## 2. Coverage diff against external frameworks

Severity: **High** = a CAIO decision is blocked because the list gives nothing to choose from. **Medium** = partial coverage; the gap forces work outside the list. **Low** = a reference is missing but the decision is possible.

| Framework area | Covered in | Gap | Severity |
|---|---|---|---|
| **NIST AI RMF · GOVERN** (policies, accountability, third-party risk) | License/maturity tags (Legend `76+`), adoption cards (owner by role, exit triggers: `docs/adoption-cards/README.md`), §12 standards `676` | No AI-system inventory/registry tooling; no policy templates | Medium |
| **NIST · MAP** (context, use-case categorization, impacts) | Origin/residency tags, ⚠️ caveat (34 entries), §20 department framing | No use-case risk-tiering or impact-assessment aid | Medium |
| **NIST · MEASURE** | §11 eval (lm-eval-harness, OpenCompass, promptfoo, Ragas, DeepEval); §12 red-team (garak, PyRIT, Giskard) | Fairness/bias and explainability tooling = 0 (AIF360, Fairlearn, SHAP); drift monitoring = 0 (Evidently) | Medium (High for HR/credit use cases in §24 HRMS) |
| **NIST · MANAGE** | §11 observability (Langfuse, Phoenix, OpenLLMetry), guardrails; §12 SOC; bundle `incident-runbook` skill; cards' fallback drills | No AI-incident register / reporting workflow | Low |
| **ISO 42001 A.2 AI policy** | — (42001 never mentioned) | No policy reference or template | Low–Medium |
| **A.3 Roles / internal org** | Cards: "Owner named by role" | — | Low |
| **A.4 Resources** (data, tools, compute, people) | §01–§05, §21, §17 | — | Low |
| **A.5 Impact assessment** | — | No AIIA/DPIA/FRIA aid | Medium |
| **A.6 Lifecycle** (V&V, deployment, monitoring, technical docs, event logs) | §11, §04–§05, stage gate `bundle/scripts/stage_gate.py` | **No model registry / experiment tracking / model-card tooling** (MLflow, Kubeflow, "model registry": 0 hits) | **High** (the "which model version is in production and how was it validated" platform decision has no candidates) |
| **A.7 Data for AI** (quality, provenance) | §21 metadata/lineage/quality (OpenMetadata, DataHub, OpenLineage, GX Core, Pandera), labeling (Label Studio), Feast | Dataset/model provenance BOM (CycloneDX ML-BOM: 0) | Low |
| **A.8 Information to interested parties** | — | No transparency/disclosure patterns | Low–Medium |
| **A.9 Responsible use / human oversight** | HITL notes (§12 Vigil `647`, card 07 approval scopes `:39`) | Not consolidated | Low |
| **A.10 Third-party / supplier** | License tags, raw-LICENSE policy (CONTRIBUTING), §12 supply chain (safetensors, cosign, ModelScan, SkillSpector) | — (the list's strongest area) | Low |
| **EU AI Act · Art. 4 AI literacy** | §00 Canon | — | Low |
| **Art. 26 deployer duties** (use per instructions, oversight, input-data relevance, monitoring, **log retention ≥6 months**, inform workers) | §11 observability, §21 data quality | No retention guidance for gateway/trace logs; no worker-information pattern | Medium |
| **Art. 27 FRIA** (public bodies, credit, insurance) | — | None | Medium |
| **Art. 50 transparency** (chatbot disclosure, deepfake/synthetic content marking) | — (C2PA/watermark: 0) while §22 indexes AI 3D/media generation (Hunyuan3D-2.1, TRELLIS.2) | No content-provenance tooling | Medium |
| **Fine-tuner becomes provider** (substantial modification, GPAI) | §02 lists tuners; EU AI Act link `680` says only "verify Digital-Omnibus status" | No flag that deep fine-tuning can shift provider obligations | Medium |
| **LF AI & Data · Model / Training / Serving** | §01, §02, §04–§05 | ONNX barely mentioned (1 hit) | Low |
| **LF AI & Data · MLOps platform / registry / notebooks** | — (Kubeflow, MLflow, Jupyter: 0) | Same as A.6 | **High** (same gap) |
| **LF AI & Data · Data / ETL / workflow** | §21 (very deep) | — | Low |
| **LF AI & Data · Trusted & Responsible AI** | §11 guardrails; Presidio | Fairness, explainability, adversarial-robustness libraries | Medium |
| **LF AI & Data · Security & privacy** | §12, Presidio, OpenAI Privacy Filter | Agent identity/authorization (Keycloak, OpenFGA, OPA, SPIFFE: ≈0; only Agent Governance Toolkit `588`) | Medium |
| **LF AI & Data · Edge** | llama.cpp, omlx, §16, 📱 tag | — | Low |
| **LF AI & Data · Protocols / agents** | §09 MCP, AG-UI (§26), A2A mention `1370` | A2A has no entry of its own | Low |
| **Cost / FinOps** | §06 budget/quota gateways | GPU cost attribution (OpenCost: 0) | Low |

---

## 3. Consistency

### 3.1 README ↔ awesome.md (`aw_compare.py`)
- **Presence:** 504/504 tagged README entries exist in awesome.md by normalized URL. Every awesome.md entry URL also exists in README.
- **Tag words:** 0 mismatches over all 504 (origin/maturity/license) and 0 deployment/compliance-word mismatches.
- **Untagged in awesome because the README lacks an origin tag:** ColossalAI `329`→aw `147`, TorchTitan `330`→`148`, DataFusion Comet `1006`→`743`, DataFusion Ballista `1007`→`744`.
- **Structure drift:**
  - The awesome.md TOC repeats Data, 3D, Industrial, ERP and Office (`awesome.md:28–32`).
  - "Related" is listed last in the TOC but sits between Platforms and Department (`awesome.md:630`).
  - **§18 Orgs is missing** from awesome.md (org links such as `github.com/apache`, `nvidia`, `microsoft` are absent).
  - Second links of combined entries (`ai-dynamo/dynamo`, `bentoml/OpenLLM`, `hiascend.com/cann`) are dropped.
  - The four meta-lists in awesome.md "Related" duplicate MCP/Private entries (`288/639`, `289/640`, `298/641`, `567/642`).
- **Language drift:** 131 CJK lines in the "English-only" mirror, including the leaked "你提到的" at `awesome.md:983`.

### 3.2 README ↔ adoption cards (`cross.py`)
- Every project linked in cards 01–08 that also appears in README has a consistent tag: LiteLLM 🟡, Ceph 🟡, Silo 🔴, Odoo 🟡, Camunda 🟡, Tracecat 🔴, ERPNext 🔴, and so on. No contradictions were found.
- Card-only links are intentional sunset references (Tabby, Continue, Roo Code, `minio/minio`, AFFiNE, Akaunting, Claude Code LICENSE).
- **Coverage gap:** the Starter Stack has 10 layers (`README.md:165–176`), but **there are no cards for Orchestration (Ray Serve/llm-d), RAG (RAGFlow/Milvus/BGE/MinerU), Govern (Langfuse/promptfoo/NeMo Guardrails) or Base (MindSpore/CANN)**. The layer the README calls essential ("without this layer, nothing is board-defensible", `174`) has no exit card.

### 3.3 README ↔ Starter Stack table
- Every linked pick resolves to a tagged entry: vLLM, Ray/Ray Serve `390`, llm-d `387`, LiteLLM `408`, Higress `413`, Envoy AI GW `414`, LangGraph `445`, MAF `446`, Bisheng `458`, RAGFlow `528`, Milvus `516`, BGE `523`, MinerU `535`, Docling `536`, PostgreSQL `950`, Langfuse `573`, promptfoo `566`, NeMo Guardrails `584`, Trivy `661`, garak `634`, PyRIT `635`, SkillSpector `620`, MCP Scanner `621`, nono `626`, MindSpore `790`.
- 6 "default" picks are only 🧪: llm-d, Envoy AI Gateway, PyRIT, SkillSpector, MCP Scanner, nono. The Legend defines 🧪 as a 30–90-day trial, so a "default" label should carry a pilot caveat.
- The Xinchuang swap cites `GLM-5.3-Flash` MIT, which is only inline in the GLM entry (`286`), not its own entry.

### 3.4 README ↔ bundle
- Compose images (`bundle/stack/docker-compose.air-gap.yml`) and their README tags: `ollama:0.x` (§16 ⭐🟢 `795`), `pgvector:pg16` (§10 ⭐🟢 `518`), `mcp-context-forge:latest` (§09 **🧪** `491`), `open-webui:main` (§16 ⭐**🟡** `796`, custom branding clause).
- Tags are floating (`latest`, `main`, `0.x`). The `skeleton` mode of `stage_gate.py` only warns, which is fine, but the bundle's default UI is a 🟡 component with no pure-permissive alternative named.
- `bundle/mcp/servers.json` describes the knowledge-base server as "RAGFlow/Milvus", but the compose stack ships **pgvector**, not Milvus or RAGFlow, so the bundle contradicts itself.
- The `mcp-server-filesystem` stdio command has no README entry.

### 3.5 Anchors and templates (`anchors.py`)
- 188 intra-doc anchor links across README, awesome.md, CONTRIBUTING, cards and bundle: **0 broken**. Relative files: 0 missing.
- Issue template dropdown: 26 options = headings §01–§26. §00 Canon is omitted (intentional, since it has no entries).

### 3.6 CONTRIBUTING rules vs practice (`struct_analyze.py`)
- **Sorting:** 83 consecutive tagged runs of ≥2 entries. **37** break ⭐→🧪→👀 and **64** break alphabetical-within-tier. The 9 flat (ungrouped) lists are the ones the rule targets; 8/9 break maturity order and 9/9 break alphabetical order. Example: §04 `vLLM⭐ … Xinference🧪 KTransformers⭐ xLLM🧪`. §08 (27 entries): `… DSPy🧪 DeerFlow⭐ … Symphony👀 Shannon🧪 agent-sandbox⭐ … SAP Astonish👀 Claude Agent SDK⭐`. The real convention is editorial importance plus appended new items, so either change the rule or re-sort.
- **Format:**
  - Tag order: 0 violations.
  - Em dash inside handle parens: 0.
  - Missing origin tag: 4 lines (`329, 330, 1006, 1007`).
  - Non-template compound entries (two bold links before the handle): `392` (Triton + Dynamo), `393` (BentoML / OpenLLM), `790` (MindSpore / CANN).
  - Pseudo-entry cross-reference with partial tags: `695` (DeerFlow "see §08" 🇨🇳).
  - A malformed description opener: `1337` ("（— CLI 与组件分发体系）").
- **"One sentence" description:** p50 202 characters, p90 405, p99 689. 25 entries are over 600 characters (e.g. `298` at 1101, `1146` at 1075, `288` at 935).
- **"One project per PR":** git log shows PR #3 (§21–§25 bulk) and #6 (§26 bulk).
- **"Representative anchor entries"** (`README.md:216`) versus §21's 84 entries, which read as full coverage.

---

## 4. Bias and balance

### 4.1 Per-section stats (tagged entries)

| § | all | tagged | 🇨🇳 | 🌍 | ⭐ | 🧪 | 👀 | ⭐% | 🟢 | 🟡 | 🔴 | avg line length |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 14 | 14 | 5 | 9 | 10 | 3 | 1 | 71 | 8 | 6 | 0 | 570 |
| 02 | 19 | 19 | 7 | 10 | 12 | 6 | 1 | 63 | 18 | 0 | 1 | 180 |
| 03 | 7 | 7 | 2 | 5 | 5 | 2 | 0 | 71 | 7 | 0 | 0 | 199 |
| 04 | 11 | 11 | 5 | 6 | 7 | 4 | 0 | 64 | 10 | 1 | 0 | 237 |
| 05 | 14 | 14 | 3 | 11 | 7 | 7 | 0 | 50 | 14 | 0 | 0 | 198 |
| 06 | 12 | 12 | 2 | 10 | 6 | 6 | 0 | 50 | 10 | 1 | 1 | 245 |
| 07 | 7 | 7 | 0 | 7 | 4 | 3 | 0 | 57 | 7 | 0 | 0 | 251 |
| 08 | 27 | 27 | 5 | 22 | 21 | 4 | 2 | 78 | 26 | 1 | 0 | 251 |
| 09 | 20 | 17 | 2 | 15 | 4 | 12 | 1 | 24 | 16 | 0 | 1 | 265 |
| 10 | 31 | 31 | 11 | 20 | 14 | 15 | 2 | 45 | 28 | 2 | 1 | 265 |
| 11 | 20 | 20 | 3 | 17 | 12 | 6 | 2 | 60 | 14 | 5 | 1 | 262 |
| 12 | 48 | 37 | 3 | 34 | 19 | 16 | 2 | 51 | 28 | 3 | 6 | 374 |
| 13 | 8 | 7 | 2 | 5 | 0 | 1 | 6 | 0 | 5 | 0 | 2 | 214 |
| 14 | 27 | 18 | 3 | 15 | 11 | 5 | 2 | 61 | 17 | 0 | 1 | 308 |
| 15 | 18 | 18 | 3 | 15 | 13 | 5 | 0 | 72 | 12 | 1 | 5 | 213 |
| 16 | 9 | 8 | 2 | 6 | 6 | 2 | 0 | 75 | 6 | 2 | 0 | 253 |
| 20 | 11 | 6 | 1 | 5 | 1 | 3 | 2 | 17 | 3 | 1 | 2 | 357 |
| 21 | 84 | 84 | 19 | 63 | 54 | 29 | 1 | 64 | 76 | 3 | 5 | 379 |
| 22 | 24 | 24 | 1 | 23 | 19 | 3 | 2 | 79 | 12 | 3 | 9 | 400 |
| 23 | 14 | 14 | 0 | 14 | 11 | 2 | 1 | 79 | 7 | 3 | 4 | 556 |
| 24 | 12 | 12 | 0 | 12 | 11 | 1 | 0 | **92** | 2 | 2 | 8 | 447 |
| 25 | 30 | 30 | 2 | 28 | 27 | 3 | 0 | **90** | 8 | 5 | 17 | 458 |
| 26 | 67 | 67 | 10 | 57 | 48 | 17 | 2 | 72 | 64 | 3 | 0 | 280 |
| **Σ** | 607 | 504 | 91 (18%) | 409 | 322 (64%) | 155 | 27 | — | 398 | 42 | 64 | — |

(§00, §17, §18 and §19 are untagged reference sections.)

### 4.2 Readings
- **Origin:** 18% China-led overall. **Zero** 🇨🇳 entries in §07, §23 and §24, and 1 in §22, even though the audience is China-facing and Xinchuang is a headline axis. 🛡️ Xinchuang is used by only **9** entries. Either the axis is under-applied or it is over-sold.
- **⭐ inflation:** mature legacy software (LibreOffice, Redmine, FFmpeg) explains part of the high ⭐ rate in §22–§25. The real issue is that ⭐ mixes "mature software" with "safe AI-adoption pick". Descriptions that contradict ⭐: Llama `294` ("keep for installed base… not a new default"), nanobot `465` (`v0.5`, "review code maturity"), Mistral `295` (preview), Paperclip / OpenClaw / Page Agent ⭐ in the volatile agent space (`08`), and Karpathy's personal account ⭐🟢 (`350`). §13 has 0 ⭐ and 6/7 👀, which is consistent with the Legend.
- **🔴 concentration:** 38 of the 64 🔴 tags are in §22–§25 (GPL desktop and business apps), which is appropriate. §26 has 0 🔴 / 64 🟢, which is plausible.
- **Org concentration** (tagged entries by GitHub org): apache 38 (nearly all §21), NVIDIA family 14 (nvidia 8 + HF nvidia 3 + nvidia-nemo 3), microsoft 10, **storytold 5**, then vercel, google, openai, anthropics, tanstack, vllm-project, deepseek-ai and alibaba at 4 each.
  - **storytold (ArtCraft/CADCraft) is a flag.** It has 5 tagged plus untagged sibling blocks (`1116–1119`, `1146–1147`, `1212–1215`) and 15 mentions, for self-described early-alpha projects. CADCraft is also singled out in the 2027-01 refresh summary (`README.md:56`). That is a lot of prominence for a single small org, and it reads as promotional.
- **Language:** all §00–§26 section intros are bilingual except §19. §26 entry descriptions are Chinese-first (67/67). Unpaired Chinese-only blockquotes: `921–923` (the §20 table is entirely in Chinese), `1291`, `1335`, `1358`, `1370`. Plus the leak at `1285`.

---

## 5. Maintainability

| Metric | Value |
|---|---|
| Lines with "2026"/"2027" | **239 / 1423** (17%) |
| Entries with "2026"/"2027" | **196 / 607** (32%) |
| Lines with exact dates (`Dec 25, 2026`, `2026-07-02`, …) | 86 |
| Lines with version strings (`v0.36`, `16.x` …) | 160 |
| Lines > 600 chars / entries > 600 chars | 47 / 25 |
| Star counts | 2 lines (the rule is mostly respected) |
| Claims that expire ≤ 30 days | MiniMax M4 ETA 2027-01-04 (`42`, `288`); DeepTeam deprecation 2027-01-30 (`48`, `568`, `643`); "Nemotron 4 Super early-2027 roadmap" (`43`) |
| Stale headline stat | "275 repos at audit start" (`34`) vs 482 distinct tagged GitHub repo entries (577 unique GitHub repo URLs in total) |

**As-of practice:**
- One global stamp: "Last full audit 2027-01-01" (`README.md:34`).
- A changelog-style "2027-01 refresh" block (`38–60`) that itself carries about 20 dated facts.
- Per-card "Last review: 2027-01-01".
- Scattered inline "(verified 2027-01-01)" / "active Dec 31" notes inside descriptions. "as of" appears only twice.
- **No per-entry `last_verified` field.** So a reader cannot tell which of the 196 dated claims were re-checked, and `audit.py` can only check archive status and link health. It does not check version or date claims, tag order, sorting or bilingual rules.

**Would a machine-readable source of truth help? Yes, with high ROI.**
- Two renderings are already hand-synced. That sync is currently perfect for tags but has drifted in structure and language (§3.1).
- Four artifacts mirror section headings (README Contents, awesome.md, the issue template, the Mermaid diagram).
- Cards reference README tags.

Proposed schema, in `data/entries.yaml`, one record per project:
`id, name, url, section, group, origin, maturity, license_tag, spdx, license_note, deploy[], compliance[], status (active|sunset), successor, version, last_verified, desc_en, desc_zh, starter_stack_layer?, card?`.

Then:
- (a) Generate README tables and lists, awesome.md (EN-only from `desc_en`), the issue dropdown and Contents.
- (b) Let `audit.py` lint tag order, sorting, missing origin, description length (e.g. ≤ 300 chars, with long caveats moved to a `notes` field), bilingual completeness and `last_verified` older than 90 days.
- (c) Move dated narrative (the refresh block, version/date parentheticals) into `CHANGELOG.md` / the `version` field, so entry text stays evergreen.

---

## Appendix — scripts used (all read-only against the repo; outputs in the same scratch dir)

Run order: `python3 struct_analyze.py out.json && python3 aw_compare.py && python3 cross.py > cross_out.json && python3 anchors.py`

### `struct_analyze.py`

```python
#!/usr/bin/env python3
"""Structural analysis of /data/awesome-caio README.md (read-only)."""
import re, sys, json, collections, unicodedata
R = '/data/awesome-caio/'
readme = open(R + 'README.md', encoding='utf-8').read().split('\n')
awes = open(R + 'awesome.md', encoding='utf-8').read().split('\n')

ORIG = ['🇨🇳', '🌍']; MAT = ['⭐', '🧪', '👀']; LIC = ['🟢', '🟡', '🔴']
ENTRY = re.compile(r'^\s*[-*] \*\*\[(?P<name>[^\]]+)\]\((?P<url>[^)]+)\)\*\*(?P<rest>.*)$')

def norm_url(u):
    u = u.strip().rstrip('/').lower()
    u = re.sub(r'^https?://(www\.)?', '', u)
    u = re.sub(r'\.git$', '', u)
    m = re.match(r'(github\.com/[^/#?]+/[^/#?]+)', u)
    if m: return m.group(1)
    m = re.match(r'(huggingface\.co/[^/#?]+/[^/#?]+)', u)
    if m: return m.group(1)
    return u.split('#')[0]

# ---- parse README into sections / groups / entries
sec = None; group = None; entries = []; sect_lines = {}
for i, l in enumerate(readme, 1):
    m = re.match(r'^## (\d\d) · (.*)', l)
    if m: sec = m.group(1); group = '(top)'; sect_lines[sec] = i; continue
    if l.startswith('## '): sec = None; continue
    if sec is None: continue
    if l.startswith('### '): group = l[4:].strip(); continue
    mg = re.match(r'^\*\*([^*\[]+)\*\*\s*$', l.strip())
    if mg: group = mg.group(1).strip(); continue
    m = ENTRY.match(l)
    if not m: continue
    rest = m.group('rest')
    head, sep, desc = rest.partition(' — ')
    tags = {'orig': [t for t in ORIG if t in head], 'mat': [t for t in MAT if t in head],
            'lic': [t for t in LIC if t in head]}
    tagged = bool(tags['mat'] or tags['lic'])
    entries.append(dict(line=i, sec=sec, group=group, name=m.group('name'), url=m.group('url'),
                        nurl=norm_url(m.group('url')), head=head, sep=bool(sep), desc=desc,
                        tagged=tagged, len=len(l), indent=len(l) - len(l.lstrip()), **tags))

tagged = [e for e in entries if e['tagged']]
out = collections.OrderedDict()
out['entries_total'] = len(entries); out['tagged'] = len(tagged)

# ---- 1. duplicate URLs across sections
by = collections.defaultdict(list)
for e in entries: by[e['nurl']].append(e)
dups = {u: [(x['sec'], x['line'], x['name'], 'T' if x['tagged'] else 'u') for x in v]
        for u, v in by.items() if len({x['sec'] for x in v}) > 1}
dups_same = {u: [(x['sec'], x['line']) for x in v] for u, v in by.items()
             if len(v) > 1 and len({x['sec'] for x in v}) == 1}
# also any link (inline, not only entry names) appearing in multiple sections
anyl = collections.defaultdict(set)
sec2 = None
for i, l in enumerate(readme, 1):
    m = re.match(r'^## (\d\d) · ', l)
    if m: sec2 = m.group(1)
    elif l.startswith('## '): sec2 = None
    if sec2:
        for u in re.findall(r'\]\((https?://[^)\s]+)\)', l):
            anyl[norm_url(u)].add(sec2)
anydup = {u: sorted(s) for u, s in anyl.items() if len(s) > 1 and ('github.com' in u or 'huggingface' in u)}
out['dup_entry_urls_cross_section'] = dups
out['dup_entry_urls_same_section'] = dups_same
out['dup_any_link_cross_section_count'] = len(anydup)
out['dup_any_link_cross_section'] = anydup
# same name different url
byname = collections.defaultdict(set)
for e in entries: byname[e['name'].lower()].add((e['nurl'], e['sec']))
out['same_name_multi'] = {n: sorted(v) for n, v in byname.items() if len(v) > 1}

# ---- 4. per-section stats
stats = {}
for s in sorted({e['sec'] for e in entries}):
    es = [e for e in tagged if e['sec'] == s]
    allc = [e for e in entries if e['sec'] == s]
    c = collections.Counter()
    for e in es:
        for k in ('orig', 'mat', 'lic'):
            for t in e[k]: c[t] += 1
    n = len(es) or 1
    stats[s] = dict(all=len(allc), tagged=len(es), cn=c['🇨🇳'], gl=c['🌍'], star=c['⭐'], pilot=c['🧪'],
                    watch=c['👀'], green=c['🟢'], yellow=c['🟡'], red=c['🔴'],
                    star_pct=round(100 * c['⭐'] / n), avg_len=round(sum(e['len'] for e in allc) / max(len(allc), 1)))
out['section_stats'] = stats
tot = collections.Counter()
for e in tagged:
    for k in ('orig', 'mat', 'lic'):
        for t in e[k]: tot[t] += 1
out['totals'] = dict(tot)

# top orgs
orgc = collections.Counter()
for e in tagged:
    m = re.match(r'github\.com/([^/]+)/', e['nurl'] + '/')
    if m: orgc[m.group(1)] += 1
    else:
        m = re.match(r'huggingface\.co/([^/]+)/', e['nurl'] + '/')
        orgc[('hf:' + m.group(1)) if m else e['nurl'].split('/')[0]] += 1
out['top_orgs'] = orgc.most_common(25)

# ---- 3. format violations
viol = collections.defaultdict(list)
for e in tagged:
    h = e['head']
    if not e['sep']: viol['no_em_dash_separator'].append(e['line'])
    if len(e['mat']) != 1: viol['maturity_count!=1'].append((e['line'], e['mat']))
    if len(e['lic']) != 1: viol['license_count!=1'].append((e['line'], e['lic']))
    if len(e['orig']) != 1: viol['origin_count!=1'].append((e['line'], e['orig']))
    if not re.match(r'^ \(`[^`]+`[^)]*\) ', h): viol['handle_paren_malformed'].append((e['line'], h[:60]))
    if '—' in re.sub(r'\).*', '', h): viol['em_dash_inside_handle'].append(e['line'])
    # order check
    pos = []
    for grp in (ORIG, MAT, LIC):
        p = [h.find(t) for t in grp if t in h]
        pos.append(min(p) if p else None)
    q = [p for p in pos if p is not None]
    if q != sorted(q): viol['tag_order_wrong'].append((e['line'], e['name']))
    tail = h[max([h.find(t) for t in LIC if t in h] + [0]):]
    if any(t in tail for t in ORIG + MAT) and e['lic']: viol['tag_after_license'].append(e['line'])
    if re.search(r'[A-Za-z]{4,}', re.sub(r'\([^)]*\)', '', h)): viol['prose_in_tag_block'].append((e['line'], h[:90]))
out['format_violations'] = {k: v for k, v in viol.items()}
out['format_violation_counts'] = {k: len(v) for k, v in viol.items()}

# ---- sorting: within a (sec, group, indent) consecutive run of tagged entries
runs = collections.OrderedDict()
prev = None
for e in entries:
    key = (e['sec'], e['group'], e['indent'])
    if not e['tagged']: prev = None; continue
    if prev is None or prev[0] != key or e['line'] - prev[1] > 1:
        runs[(key, e['line'])] = []
        cur = runs[(key, e['line'])]
    cur.append(e); prev = (key, e['line'])
rank = {t: i for i, t in enumerate(MAT)}
mat_bad = []; alpha_bad = []
for k, es in runs.items():
    if len(es) < 2: continue
    r = [rank[e['mat'][0]] if e['mat'] else 9 for e in es]
    if r != sorted(r): mat_bad.append((k[0][0], k[0][1][:40], k[1], len(es)))
    # alphabetical within each maturity tier
    bad = False
    for t in set(r):
        nm = [re.sub(r'[^a-z0-9]', '', es[j]['name'].lower()) for j in range(len(es)) if r[j] == t]
        if nm != sorted(nm): bad = True
    if bad: alpha_bad.append((k[0][0], k[0][1][:40], k[1], len(es)))
multi = [k for k, v in runs.items() if len(v) >= 2]
out['sort_runs_ge2'] = len(multi)
out['sort_maturity_violations'] = mat_bad
out['sort_alpha_violations'] = alpha_bad

# ---- long lines and dates
long600 = [(e['line'], e['sec'], e['len']) for e in entries if e['len'] > 600]
all_long = [(i, len(l)) for i, l in enumerate(readme, 1) if len(l) > 600]
dates = [i for i, l in enumerate(readme, 1) if re.search(r'\b202[67]\b', l)]
ver = [i for i, l in enumerate(readme, 1) if re.search(r'`?v\d+\.\d+', l)]
stars = [i for i, l in enumerate(readme, 1) if re.search(r'~?\d+(\.\d+)?k\s*(stars|⭐)|stars?\b.*\d+k', l, re.I)]
month = re.compile(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.? \d{1,2},? 20\d\d|20\d\d-\d\d(-\d\d)?')
exact = [i for i, l in enumerate(readme, 1) if month.search(l)]
out['entry_lines_gt600'] = len(long600); out['entry_lines_gt600_list'] = long600
out['any_lines_gt600'] = len(all_long)
out['lines_with_2026_2027'] = len(dates)
out['entries_with_2026_2027'] = sum(1 for e in entries if re.search(r'\b202[67]\b', readme[e['line'] - 1]))
out['lines_with_exact_dates'] = len(exact)
out['lines_with_versions'] = len(ver)
out['lines_with_star_counts'] = len(stars); out['star_count_lines'] = stars[:40]
out['desc_len_percentiles'] = (lambda L: {p: L[int(len(L) * p / 100) - 1] for p in (50, 75, 90, 99)})(sorted(len(e['desc']) for e in entries))

# ---- Chinese-only paragraphs (non-blockquote, non-heading lines that are predominantly CJK, no Latin sentence)
def cjk_ratio(s):
    c = sum(1 for ch in s if '\u4e00' <= ch <= '\u9fff'); a = sum(1 for ch in s if ch.isascii() and ch.isalpha())
    return c, a
zh_only = []; zh_in_entries = []
for i, l in enumerate(readme, 1):
    s = l.strip()
    if not s: continue
    c, a = cjk_ratio(s)
    if c > 20 and c > a:
        prevl = readme[i - 2].strip() if i > 1 else ''
        pc, pa = cjk_ratio(prevl)
        paired = pa > 40 and pa > pc  # preceded by an English line
        if ENTRY.match(l): zh_in_entries.append(i)
        elif not paired: zh_only.append((i, s[:70]))
out['zh_dominant_unpaired_lines'] = zh_only
out['zh_dominant_entry_lines'] = zh_in_entries
out['bilingual_adoption_logic'] = {
    s: (any('Adoption logic' in readme[k] or 'Why this' in readme[k] for k in range(sect_lines[s], sect_lines[s] + 6)),
        any('引入逻辑' in readme[k] for k in range(sect_lines[s], sect_lines[s] + 8)))
    for s in sect_lines}

json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else '/dev/stdout', 'w'), ensure_ascii=False, indent=1)
json.dump(entries, open('/home/paris/.gemini/antigravity-cli/brain/09d7a559-8e0b-4932-a49c-b1de7320f26e/scratch/entries.json', 'w'), ensure_ascii=False)
```

### `aw_compare.py`

```python
#!/usr/bin/env python3
"""README.md vs awesome.md consistency: presence by URL and tag-word mapping."""
import re, json, collections, sys
sys.path.insert(0, '.')
R = '/data/awesome-caio/'
S = '/home/paris/.gemini/antigravity-cli/brain/09d7a559-8e0b-4932-a49c-b1de7320f26e/scratch/'
entries = json.load(open(S + 'entries.json'))
aw = open(R + 'awesome.md', encoding='utf-8').read().split('\n')
def norm_url(u):  # same as struct_analyze.norm_url
    u = u.strip().rstrip('/').lower()
    u = re.sub(r'^https?://(www\.)?', '', u); u = re.sub(r'\.git$', '', u)
    m = re.match(r'((?:github\.com|huggingface\.co)/[^/#?]+/[^/#?]+)', u)
    return m.group(1) if m else u.split('#')[0]

ORIGW = {'China-led': '🇨🇳', 'Global': '🌍'}
MATW = {'production': '⭐', 'pilot': '🧪', 'watch': '👀'}
LICW = {'permissive': '🟢', 'conditional': '🟡', 'restricted': '🔴'}
AE = re.compile(r'^\s*- \[(?P<name>[^\]]+)\]\((?P<url>[^)]+)\)(?P<rest>.*)$')
TAIL = re.compile(r'(China-led|Global),\s*(production|pilot|watch),\s*(permissive|conditional|restricted)([^.]*)\.?\s*$')
sec = None; amap = collections.defaultdict(list); ahead = {}
for i, l in enumerate(aw, 1):
    if l.startswith('## '): sec = l[3:].strip(); continue
    m = AE.match(l)
    if not m: continue
    t = TAIL.search(m.group('rest'))
    amap[norm_url(m.group('url'))].append(dict(line=i, sec=sec, name=m.group('name'),
        tags=(ORIGW[t.group(1)], MATW[t.group(2)], LICW[t.group(3)]) if t else None,
        extra=t.group(4) if t else ''))
res = dict(readme_tagged=0, readme_tagged_in_awesome=0, missing_in_awesome=[], tag_mismatch=[],
           awesome_untagged_for_tagged=[], deploy_mismatch=[])
rurls = set()
for e in entries:
    # README entries may contain several bold links; count primary
    rurls.add(e['nurl'])
    if not e['tagged']: continue
    res['readme_tagged'] += 1
    a = amap.get(e['nurl'])
    if not a:
        res['missing_in_awesome'].append((e['line'], e['sec'], e['name'], e['nurl'])); continue
    res['readme_tagged_in_awesome'] += 1
    a = a[0]
    rt = (e['orig'][0] if e['orig'] else None, e['mat'][0] if e['mat'] else None, e['lic'][0] if e['lic'] else None)
    if a['tags'] is None:
        res['awesome_untagged_for_tagged'].append((e['line'], a['line'], e['name']))
    elif a['tags'] != rt:
        res['tag_mismatch'].append((e['line'], a['line'], e['name'], ''.join(x or '∅' for x in rt), ''.join(a['tags'])))
    else:
        h = e['head']
        for emo, word in (('🏠', 'self-hostable'), ('📱', 'edge'), ('☁️', 'cloud'), ('🛡️', 'Xinchuang'), ('⚠️', 'caveat')):
            if (emo in h) != (word in a['extra']):
                res['deploy_mismatch'].append((e['line'], a['line'], e['name'], emo)); break
# all README bold/inline github links vs awesome
readme = open(R + 'README.md', encoding='utf-8').read()
aw_txt = '\n'.join(aw)
r_all = {norm_url(u) for u in re.findall(r'\]\((https?://[^)\s]+)\)', readme)}
a_all = {norm_url(u) for u in re.findall(r'\]\((https?://[^)\s]+)\)', aw_txt)}
res['awesome_entry_urls_not_in_readme_entries'] = sorted(u for u in amap if u not in rurls and u not in r_all)[:80]
res['awesome_entry_urls_not_in_readme_entries_count'] = len([u for u in amap if u not in rurls and u not in r_all])
res['readme_links_total'] = len(r_all); res['awesome_links_total'] = len(a_all)
res['readme_links_not_in_awesome_count'] = len(r_all - a_all)
res['readme_links_not_in_awesome_sample'] = sorted(r_all - a_all)[:60]
res['awesome_dup_entries'] = {u: [x['line'] for x in v] for u, v in amap.items() if len(v) > 1}
# section order / contents duplication in awesome.md
heads = [(i, l) for i, l in enumerate(aw, 1) if l.startswith('## ')]
res['awesome_headings'] = heads
toc = [l for l in aw[:45] if l.startswith('- [')]
res['awesome_toc_dups'] = [x for x, c in collections.Counter(toc).items() if c > 1]
res['counts'] = {k: len(v) for k, v in res.items() if isinstance(v, list)}
json.dump(res, open(S + 'aw_out.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res['counts'], ensure_ascii=False))
```

### `cross.py`

```python
#!/usr/bin/env python3
"""Cross-check adoption cards, starter stack and bundle against README tagged entries."""
import re, json, glob
R = '/data/awesome-caio/'
S = '/home/paris/.gemini/antigravity-cli/brain/09d7a559-8e0b-4932-a49c-b1de7320f26e/scratch/'
E = json.load(open(S + 'entries.json'))
readme = open(R + 'README.md', encoding='utf-8').read()
def norm(u):
    u = re.sub(r'^https?://(www\.)?', '', u.strip().rstrip('/').lower())
    m = re.match(r'((?:github\.com|huggingface\.co)/[^/#?]+/[^/#?]+)', u)
    return m.group(1) if m else u.split('#')[0]
idx = {}
for e in E: idx.setdefault(e['nurl'], e)
# secondary bold links within README entry lines
for e in E:
    line = readme.split('\n')[e['line'] - 1]
    for u in re.findall(r'\*\*\[[^\]]+\]\((https?://[^)]+)\)\*\*', line):
        idx.setdefault(norm(u), e)
def tag(e): return ''.join(e['orig'] + e['mat'] + e['lic']) or 'untagged'
LICWORD = {'🟢': r'Apache|MIT|BSD|PostgreSQL License|permissive', '🟡': r'LGPL|MPL|ELv2|open-core|🟡|Conditional|custom', '🔴': r'AGPL|GPL|🔴|BSL|restricted'}
res = {'cards': {}, 'starter': [], 'bundle': []}
for f in sorted(glob.glob(R + 'docs/adoption-cards/0*.md')):
    rows = []
    for ln, l in enumerate(open(f, encoding='utf-8'), 1):
        for name, u in re.findall(r'\[([^\]]+)\]\((https://(?:github\.com|huggingface\.co)/[^)]+)\)', l):
            n = norm(u); e = idx.get(n)
            if e is None: rows.append((ln, name, n, 'NOT IN README ENTRIES')); continue
            # local license-claim conflict heuristic: card sentence claims word for another tag
            seg = l[l.find(u):l.find(u) + 160]
            flag = ''
            if e['lic']:
                t = e['lic'][0]
                if t == '🟢' and re.search(r'`🟡`|`🔴`|AGPL|open-core', seg[:120]): flag = 'card stricter than README?'
                if t != '🟢' and re.search(r'^[^;]{0,60}\((?:pure )?(Apache-2\.0|MIT)\)', seg) : flag = 'card says permissive, README ' + t
            rows.append((ln, name, tag(e), e['sec'], e['line'], flag))
    res['cards'][f.split('/')[-1]] = rows
# starter stack rows
ss = readme.split('## Reference Starter Stack')[1].split('## Contents')[0]
for name, a in re.findall(r'\[([^\]]+)\]\((#[^)]+)\)', ss):
    cand = [e for e in E if e['tagged'] and (e['name'].lower().startswith(name.lower().split(' /')[0][:6]))]
    res['starter'].append((name, a, [(c['name'], tag(c), c['sec'], c['line']) for c in cand][:3]))
# bundle images / packages
comp = open(R + 'bundle/stack/docker-compose.air-gap.yml', encoding='utf-8').read()
res['bundle_images'] = re.findall(r'image:\s*(\S+)', comp)
srv = json.load(open(R + 'bundle/mcp/servers.json'))
res['bundle_mcp'] = json.dumps(srv)[:1500]
for kw in ['ollama', 'pgvector', 'contextforge', 'mcp-context-forge', 'open-webui', 'open webui', 'presidio', 'server-filesystem']:
    hits = [(e['name'], tag(e), e['sec'], e['line']) for e in E if kw in e['nurl'] or kw in e['name'].lower()]
    res['bundle'].append((kw, hits))
print(json.dumps(res, ensure_ascii=False, indent=0))
```

### `anchors.py`

```python
#!/usr/bin/env python3
"""Anchor check (GitHub slug rules) for README/awesome/cards/bundle + issue template dropdown vs headings."""
import re, glob, json, collections, os
R = '/data/awesome-caio/'
def slug(h):
    h = re.sub(r'<[^>]+>', '', h).strip().lower()
    h = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h)
    h = h.replace('`', '')
    out = ''.join(ch for ch in h if ch.isalnum() or ch in ' -_' or ('\u4e00' <= ch <= '\u9fff'))
    return out.replace(' ', '-')
def anchors(path):
    seen = collections.Counter(); A = set(); fence = False
    for l in open(path, encoding='utf-8'):
        if l.startswith('```'): fence = not fence
        if fence: continue
        m = re.match(r'^(#{1,6}) (.*)', l)
        if m:
            s = slug(m.group(2)); n = seen[s]; seen[s] += 1
            A.add(s if n == 0 else f'{s}-{n}')
    return A
res = {}
files = ['README.md', 'awesome.md', 'CONTRIBUTING.md'] + sorted(glob.glob('docs/adoption-cards/*.md', root_dir=R)) + sorted(glob.glob('bundle/**/*.md', root_dir=R, recursive=True))
cache = {}
bad = []; total = 0
for f in files:
    txt = open(R + f, encoding='utf-8').read()
    for ln, l in enumerate(txt.split('\n'), 1):
        for tgt in re.findall(r'\]\(([^)\s]*#[^)\s]+)\)', l):
            if tgt.startswith('http'): continue
            p, _, a = tgt.partition('#')
            target = os.path.normpath(os.path.join(os.path.dirname(R + f), p)) if p else R + f
            if not os.path.exists(target): bad.append((f, ln, tgt, 'file missing')); continue
            cache.setdefault(target, anchors(target)); total += 1
            if a not in cache[target]: bad.append((f, ln, tgt, 'anchor missing'))
        for tgt in re.findall(r'\]\(((?!http|#|mailto)[^)\s#]+)\)', l):
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(R + f), tgt))):
                bad.append((f, ln, tgt, 'relative file missing'))
res['anchor_links_checked'] = total; res['bad'] = bad
# issue template
it = open(R + '.github/ISSUE_TEMPLATE/add-project.yml', encoding='utf-8').read()
opts = re.findall(r'^\s*-\s+["\']?(\d\d ·[^"\'\n]*)', it, re.M)
heads = [l[3:].strip() for l in open(R + 'README.md', encoding='utf-8') if re.match(r'^## \d\d · ', l)]
res['issue_opts'] = len(opts); res['headings'] = len(heads)
res['issue_not_heading'] = [o for o in opts if o.strip() not in heads]
res['heading_not_issue'] = [h for h in heads if h not in [o.strip() for o in opts]]
print(json.dumps(res, ensure_ascii=False, indent=1))
```
