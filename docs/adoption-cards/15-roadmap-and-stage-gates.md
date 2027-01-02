# Adoption card 15: Roadmap, starter profiles & business stage gates (decision playbook D4 + D5)

> 决策手册 15：实施顺序、三档起步栈与业务上线门槛 —— 以及 AI 系统清单与注册要求。

List sections: [Reference Starter Stack](../../README.md#reference-starter-stack), [§06 Gateway](../../README.md#06--gateway--routing--api--cost-governance), [§11 Evaluation / Observability / Governance](../../README.md#11--evaluation--observability--guardrails--governance), [§12 Security](../../README.md#12--security-red-teaming--aiagent-defense), [§16 Private / Xinchuang](../../README.md#16--private--xinchuang--edge-deployment), [`stage_gate.py`](../../bundle/scripts/stage_gate.py)

## Decision record · 决策记录

- **Status:** Playbook. It sequences the Starter Stack instead of treating it as a static bill of materials.
- **Accountable owner (role):** CAIO (sequence and gates) + platform owner (technical gate) + AI risk officer (risk sign-off and inventory)
- **Last review:** 2027-01-02

## Sequencing · 实施顺序

| Horizon | Build | Why first | Exit criteria to next phase |
| --- | --- | --- | --- |
| **0–90 days** | [§06 gateway](../../README.md#06--gateway--routing--api--cost-governance) (keys, budgets, audit) + sanctioned chat front door ([§16 Open WebUI](../../README.md#16--private--xinchuang--edge-deployment) / [§15 AnythingLLM](../../README.md#15--internal-knowledge-base--research-docs--web-collection)) + coding-agent pilot ([card 04](04-coding-assistant-migration.md)) + eval & observability ([§11](../../README.md#11--evaluation--observability--guardrails--governance) Langfuse + promptfoo) + AI inventory v0 | Cost and audit control from the first token. A better sanctioned lane is the answer to shadow AI. Coding is the highest-verifiability pilot | All traffic goes through the gateway; showback per BU live; coding pilot reaches its day-90 readout ([card 13](13-value-portfolio-and-measurement.md)); inventory covers every live system |
| **3–9 months** | Permission-aware knowledge retrieval ([§10](../../README.md#10--rag--knowledge-base--data-processing) + identity/ACL) + 1–2 high-verifiability use cases (ticket deflection, document extraction) | Reuses the platform. Outcomes can be measured against a control | One use case passes the business gate below with a positive unit metric |
| **9–18 months** | Agents on systems of record at **L1–L2** ([§08](../../README.md#08--orchestration-frameworks--agents) + [§09](../../README.md#09--mcp--tools--skills) + [card 07](07-business-systems-of-record.md)); vertical use cases ([§20](../../README.md#20--department--vertical-agent-applications)); suite-vs-compose renewals ([card 14](14-sourcing-suite-vs-compose.md)) | Highest value, highest risk. Needs the eval, audit and inventory built earlier | Rollback drills on record; no L3 without a continuous eval threshold |

## Autonomy ladder · 自主度阶梯

| Level | Agent may | Allowed risk tier | Required controls |
| --- | --- | --- | --- |
| L0 | Read and suggest | All | Logging |
| L1 | Draft; a human submits | Medium | Logging + sampled review |
| L2 | Execute within limits (e.g. refunds under a cap) | Medium | Limits, rollback, daily reconciliation |
| L3 | Execute, reviewed after the fact | Low-risk, high-volume | Eval threshold + real-time monitoring |
| L4 | Fully autonomous | Not recommended on business systems | — |

## Three starter-stack profiles · 三档起步栈

| Layer | **A · Multinational regulated** (EU/US bank, pharma) | **B · China Xinchuang / SOE** (央国企, government, CII) | **C · Mid-market fast start** (200–2,000 staff) |
| --- | --- | --- | --- |
| Models | Western open weights (Gemma 4 / gpt-oss, [§01](../../README.md#01--foundation-models--open-weights)) + [closed escalation](../../README.md#closed-frontier-models--comparison-reference-non-oss-no-adoption-tags) via gateway; origin decided per data class | Qwen / DeepSeek / GLM; openPangu on Ascend ([§16](../../README.md#16--private--xinchuang--edge-deployment)) | API-first via gateway; one small open-weight model for sensitive data |
| Inference | vLLM ([§04](../../README.md#04--inference-engines)) | `vllm-ascend` + MindSpore / CANN | Hosted APIs; optional vLLM on 1–2 nodes |
| Gateway | Higress / Agent Router (ex-Envoy AI Gateway, AAIF/LF, pure Apache) or LiteLLM core | Higress | LiteLLM (MIT core) |
| Apps | LangGraph / Microsoft Agent Framework | Bisheng / LangGraph ([§08](../../README.md#08--orchestration-frameworks--agents)) | Dify or Open WebUI |
| Govern | Langfuse + promptfoo + NeMo Guardrails + Presidio | Langfuse self-host + promptfoo + gpt-oss-safeguard | Langfuse + promptfoo |
| Deployment | Separate EU / other-region deployments where transfer rules require | Full Xinchuang stack (OS, DB, middleware, crypto); air-gap [bundle](../../bundle/README.md) | Managed services over self-operated |
| Regulatory overlay | EU AI Act, GDPR, model-risk management, IP indemnity | Generative-AI measures, filing (备案), content labelling, 等保 | Vendor DPAs; EU AI Act if serving EU users |
| Typical selection time | 8–12 weeks (legal is the long pole) | 10–20 weeks | 4–6 weeks |

## Business stage gate checklist · 业务上线门槛

[`stage_gate.py`](../../bundle/scripts/stage_gate.py) is the **technical** gate: `@sha256` pins, internal registry, placeholder secrets, MCP endpoint and scope hygiene, `SHA256SUMS`, no pickle, staged `LICENSE` files. Pilot → production needs **both** gates green.
技术门槛由 `stage_gate.py` 把关；试点转生产必须技术门槛与下表业务门槛同时通过。

| # | Gate item | Evidence required | Signs off |
| --- | --- | --- | --- |
| 1 | **Eval threshold** | Agreed task-level suite ([§11](../../README.md#11--evaluation--observability--guardrails--governance) promptfoo / Ragas / DeepEval) ≥ target and no regression vs baseline; red-team pass ([§12](../../README.md#12--security-red-teaming--aiagent-defense)) | Eval engineer |
| 2 | **Unit cost** | AI cost per unit from gateway showback ≤ target; budget cap configured | Finance partner |
| 3 | **Value readout** | Day-90 result vs control ([card 13](13-value-portfolio-and-measurement.md)); guardrail metrics held | Business DRI |
| 4 | **Risk sign-off** | Risk tier, autonomy level (L0–L4), DPIA/PIA where personal data is processed, license review | AI risk officer + legal |
| 5 | **Rollback drill** | Date of last executed rollback / kill-switch test and measured recovery time | Platform owner |
| 6 | **Named owner** | Business owner + platform owner + incident contact by role (not "the team") | CAIO |
| 7 | **Inventory registration** | Registry entry ID with fields below complete | AI risk officer |
| 8 | **Technical gate** | `python3 bundle/scripts/stage_gate.py --mode production --artifacts <dir>` exit 0 | Platform owner |
| 9 | **User readiness** | AI-literacy training delivered to users; runbook published (`bundle/skills/incident-runbook`) | Function lead |

## AI inventory & registry (new requirement) · AI 系统清单与注册

Regulation and audit now ask the same question: *what AI systems do we run, at what risk, and who owns each one?* The EU AI Act ([Commission framework page](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)) classifies systems by risk and puts duties on deployers. ISO/IEC 42001 requires an AI management system with lifecycle controls. Bank model-risk guidance such as the US Fed's [SR 11-7](https://www.federalreserve.gov/boarddocs/srletters/2011/sr1107.htm) expects a model inventory with independent validation. [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) "Map/Govern" points to the same artifact. For model and artifact registries, use the new [§11 AI inventory, model registry & provenance](../../README.md#11--evaluation--observability--guardrails--governance) group (`MLflow`, `Kubeflow Hub`, `KitOps`, `c2pa-rs`, plus `CycloneDX ML-BOM` / `SPDX 3.0 AI`). Because no single OSI-licensed OSS product yet replaces a full enterprise AI-system register, pair those registries with §21 metadata catalogs and keep the business-level system register as code: one YAML record per system in Git next to these adoption cards, and generate the board AI report from it.
监管与审计要求同一份清单：我们运行哪些 AI 系统、风险等级如何、谁负责。用 §11 的模型与产物注册组件（`MLflow`/`Kubeflow Hub`/`KitOps`）配合 §21 元数据目录与 Git 中的 YAML 卡片落地。

| Field | Example / source |
| --- | --- |
| System ID, name, business owner, platform owner | `AI-0007`, invoice extraction, AP lead, platform SRE |
| Use-case pattern & unit metric | Document extraction; minutes per invoice ([card 13](13-value-portfolio-and-measurement.md)) |
| Risk tier (internal) + regulatory category | Medium; EU AI Act category as assessed by legal |
| Autonomy level | L1 (draft-write) |
| Models & versions | Checkpoint hash, provider, origin (🇨🇳/🌍), weight license snapshot ([card 01](01-foundation-models-routing.md)) |
| Data classes & location | PII: yes; region; residency constraint |
| Sourcing path & vendors | Suite / compose / build ([card 14](14-sourcing-suite-vs-compose.md)); contract exit clauses on file |
| Evidence links | Latest eval run, gate checklist, rollback drill date, stage-gate log |
| Incidents & changes | Incident IDs; model-swap notices; review dates |
| Lifecycle | Pilot start, production date, next review, decommission date |
