# Playbook card 09: Regulatory overlay — obligations → controls → list sections

> 监管叠加层：把"义务"翻译成"控制"，再落到榜单章节。

List sections: [§11 Evaluation / Observability / Guardrails / Governance](../../README.md#11--evaluation--observability--guardrails--governance), [§12 Security](../../README.md#12--security-red-teaming--aiagent-defense), [§16 Private / Xinchuang / Edge](../../README.md#16--private--xinchuang--edge-deployment), [§01 Foundation Models](../../README.md#01--foundation-models--open-weights), [§06 Gateway](../../README.md#06--gateway--routing--api--cost-governance)

> [!CAUTION]
> **Not legal advice · 非法律意见.** This card is a preparation aid for your legal, compliance and DPO review. Laws, implementing acts and effective dates change. Always check the current official text for your jurisdiction before relying on any row below.

## Decision record · 决策记录

- **Status:** Playbook (cross-cutting). Re-verify quarterly and whenever a regulator publishes a new implementing act, guideline or delay.
- **Accountable owner (role):** AI risk officer + General Counsel / DPO; CAIO office owns the control mapping
- **Last review:** 2027-01-02

## Control vocabulary · 通用控制项

These short codes are used in the tables below. Each code maps to existing list sections, so a new regulation usually means re-weighting controls, not buying new tools.

| Code | Control | Where it lives in the list |
| --- | --- | --- |
| **INV** | AI system inventory: owner, purpose, risk tier, model/version, data classes | [§11 AI inventory, model registry & provenance](../../README.md#11--evaluation--observability--guardrails--governance) (`MLflow`, `Kubeflow Hub`, `KitOps`, `CycloneDX ML-BOM`) + §21 catalogs (`OpenMetadata`, `DataHub`, `Unity Catalog`) + Git YAML [adoption cards](15-roadmap-and-stage-gates.md) |
| **IA** | Impact / risk assessment (FRIA, DPIA, AIIA) before go-live | §11 governance + card `_TEMPLATE.md` decision record |
| **LOG** | Tamper-evident logs of prompts, tool calls and outputs, with a retention schedule | §06 gateway audit + §11 Langfuse / OpenInference traces |
| **EVAL** | Pre-release and continuous evaluation against a golden set; independent validation | §11 promptfoo / LangWatch; §12 garak / PyRIT |
| **HITL** | Human oversight, override and escalation | [Card 10 autonomy ladder](10-agent-autonomy-policy.md) |
| **LBL** | Disclosure that users are talking to AI; labeling of AI-generated content (visible notice + metadata / watermark) | App layer §20 / §26; provenance metadata in generation pipelines |
| **DATA** | Data classification, PII redaction, residency routing, cross-border transfer basis | §11 Presidio; bundle [`pii-redaction-gate`](../../bundle/skills/pii-redaction-gate/SKILL.md); §16 on-prem |
| **PIN** | Version lock and change control (checkpoint SHA, image digest, prompt version) | [`stage_gate.py`](../../bundle/scripts/stage_gate.py); card "Baseline pinned" |
| **SEC** | AI-specific security: prompt injection, supply chain, sandboxing | §12 Trivy / SkillSpector / nono; §09 MCP gateways |
| **LIT** | Role-based AI literacy training with attendance records | [Card 12 operating model](12-operating-model.md) |

## Obligations by jurisdiction & industry · 按法域与行业的义务

| Jurisdiction / sector | Key obligations (verify current version) | Controls | List sections |
| --- | --- | --- | --- |
| **EU — [AI Act (Reg. 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)** | Four risk tiers: prohibited, high-risk (Annex I products / Annex III uses), transparency-risk, minimal. **Deployer** duties for high-risk systems: use the system per its instructions, assign human oversight, monitor it, keep logs, and run a FRIA where required. **Art. 4** AI literacy for staff. **Art. 50** transparency: tell users they are interacting with AI, and mark synthetic or deepfake content. **GPAI** model obligations apply to providers; a deployer that fine-tunes or rebrands a model may become a provider. | INV · IA · LOG · HITL · LBL · LIT | §11, §12, §01 (GPAI weights), §20 |
| **EU — timeline risk** | The application dates have moved. The Commission's **Digital Omnibus on AI** ([proposal page](https://digital-strategy.ec.europa.eu/en/library/digital-omnibus-ai-regulation-proposal)) has been reported as adopted. It defers the high-risk dates: roughly Dec 2027 for Annex III and Aug 2028 for Annex I. Art. 4 and Art. 50 were also adjusted. **Check the [official implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)** before you plan around any date. | Plan controls now; do not plan around dates | — |
| **EU — [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj)** | Each processing purpose needs a lawful basis. DPIA for high-risk processing. Art. 22 limits solely automated decisions. Data-subject rights apply, including to data held in prompts and RAG stores. Transfers outside the EU need a mechanism such as SCCs or an adequacy decision. | DATA · IA · LOG · HITL | §06 residency routing, §10 RAG deletion path, §16 |
| **China — [生成式人工智能服务管理暂行办法](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)** | Applies to generative AI services **offered to the public in China**. Purely internal R&D and use is outside its scope; decide carefully where the internal/external line sits. Requires lawful training data, content-safety controls and user complaint channels. | DATA · EVAL · SEC | §01, §11 guardrails, Higress content-safety (§06) |
| **China — 备案 (filing)** | Public-facing services with public-opinion or mobilization attributes need **algorithm filing (算法备案)**. Generative services need a **large-model service filing (大模型/生成式服务备案)** and a security assessment. Applications that call an already-filed model through an API are typically handled by local registration (登记) rather than a full filing. Confirm the route with the provincial CAC. | INV · EVAL · LOG | §01, §16 |
| **China — [人工智能生成合成内容标识办法](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)** (effective **2025-09-01**) | Explicit labels (visible text, audio prompts or icons) plus implicit labels (file metadata) on AI-generated content. Distribution platforms must detect and keep labels. Paired with a mandatory national standard. | LBL · LOG | App layer §20 / §22 / §26 |
| **China — 等保 2.0 / 密评 / PIPL** | Classified cyber protection (等级保护) for the hosting system. Commercial cryptography assessment where applicable. Under **PIPL**, cross-border transfer needs a security assessment, standard contract or certification; thresholds and exemptions were relaxed by the [2024 cross-border data flow provisions](https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm). Separate consent for sensitive PI. | DATA · SEC · LOG | §16 (🛡️), §12 (等保 mapping), §21 residency |
| **US — [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) + [GenAI Profile (AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)** | Voluntary framework with four functions: Govern, Map, Measure, Manage. The GenAI profile lists 12 GenAI risks with suggested actions. It is often the contractual or board-level reference in the absence of a federal statute. | INV · IA · EVAL · SEC | §11, §12 (NIST mapping) |
| **US — state laws** | Colorado's AI Act ([SB 24-205](https://leg.colorado.gov/bills/sb24-205)) was repealed and re-enacted by [SB 26-189](https://leg.colorado.gov/bills/sb26-189). It targets automated decisions with consequential effects (employment, lending, housing, insurance and similar), with notice, correction and risk-program duties. Its reported effective date is 2027-01-01; confirm. Also watch other states' ADMT, chatbot-disclosure and deepfake laws. | IA · HITL · LBL · INV | §11, §20 HR / finance agents |
| **US banking — model risk** | SR 11-7 has been superseded by **[SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm)** (Fed / OCC / FDIC, 2026). It is materiality-based, and it places GenAI and agentic AI under broader enterprise risk governance rather than the core model definition. Practical controls are unchanged: model inventory, independent validation, ongoing monitoring and vendor-model oversight. Similar regimes exist elsewhere, for example PRA SS1/23 in the UK. | INV · EVAL · PIN · LOG | §11, card 01 routing record |
| **Pharma — GxP / CSV** | Computerized system validation (GAMP 5 risk-based approach). Audit trails and e-signatures under [21 CFR Part 11](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11) and EU GMP Annex 11. Validated state plus change control: an unpinned model or prompt update breaks validation. | PIN · LOG · EVAL · HITL | §11, `stage_gate.py`, card "Baseline pinned" |
| **Medical devices** | FDA [AI-enabled device software functions](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-software-medical-device), including a Predetermined Change Control Plan (PCCP) for model updates. EU MDR/IVDR together with AI Act Annex I high-risk rules. China NMPA AI medical-device registration review guidance. Dynamic agents conflict with "deterministic, auditable" expectations, so freeze chains per §08. | PIN · EVAL · HITL · INV | §08 medical note, §11, §16 |
| **Public sector / critical infrastructure** | Procurement rules, approved-vendor and 信创 catalogs, agency AI-use policies and inventories, model-origin restrictions (some governments restrict specific model apps on official devices), and data sovereignty. | INV · DATA · SEC | §16 (🛡️), card 01 model-origin decision |

## Framework crosswalk · 框架映射

| Framework | Structure | Maps to controls |
| --- | --- | --- |
| **[ISO/IEC 42001:2023](https://www.iso.org/standard/42001)** (AI management system, certifiable) | Clauses 4–10 (context, leadership, planning, support, operation, evaluation, improvement) plus Annex A. Annex A covers A.2 policies, A.3 internal organization, A.4 resources, A.5 impact assessment, A.6 AI system life cycle, A.7 data, A.8 information for interested parties, A.9 use of AI, A.10 third parties. | A.5→IA · A.6→PIN/EVAL · A.7→DATA · A.8→LBL · A.9→HITL/LOG · A.10→card exit triggers · A.3/A.4→[card 12](12-operating-model.md) |
| **Gartner AI TRiSM** (analyst framework, no public standard text) | Commonly cited pillars: explainability and model monitoring; ModelOps; AI application security; privacy and data protection. | Monitoring→LOG/EVAL · ModelOps→PIN/INV · AppSec→SEC · Privacy→DATA |
| **NIST AI RMF** | Govern / Map / Measure / Manage | Govern→INV/LIT · Map→IA · Measure→EVAL · Manage→HITL/SEC |

## Questions to bring to legal · 带给法务的问题

1. For each use case, are we a **provider, deployer, importer or distributor** under the EU AI Act? Does fine-tuning or rebranding an open-weight model make us a GPAI provider?
2. Which use cases fall into **Annex III**, for example HR screening, credit or insurance pricing, or access to essential services? Which deadline applies to us after the Digital Omnibus?
3. Where exactly is the **internal-use vs public-service line** for China filing? Does an employee-only assistant used by contractors or customers' staff cross it?
4. What **lawful basis and transfer mechanism** covers prompts sent to the closed escalation lane (§06)? What deletion SLA applies to RAG indexes and traces?
5. What **labeling method** satisfies both EU Art. 50 and China's 标识办法 for the same generated asset, covering both the visible notice and the metadata?
6. What **log retention period** does each regime require, and what is the minimum that privacy law permits? Who may access the logs?
7. Do our vendor contracts give **IP indemnity, model-change notice, and audit rights**? See [card 11](11-tco-build-vs-api-finops.md) on the indemnity trade-off.
8. Which validation or conformity evidence must be produced **before** go-live rather than retrofitted (GxP, device PCCP, bank model validation)?
