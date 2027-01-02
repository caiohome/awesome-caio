# Adoption card 14: Sourcing — buy suite AI vs compose on OSS vs build (decision playbook D2)

> 决策手册 14：获取方式 —— 买套件内置 AI、用开源拼装，还是自建；以及如何在现有业务系统之上叠加 AI。

List sections: [§24 ERP, CRM \& Enterprise Management](../../README.md#24--erp-crm--enterprise-management-systems), [§25 Office, Collaboration, Workflow \& IT Ops](../../README.md#25--office-collaboration-workflow--it-operations), [§20 Department Agents](../../README.md#20--department--vertical-agent-applications), [§08 Orchestration](../../README.md#08--orchestration-frameworks--agents), [§09 MCP / Tools / Skills](../../README.md#09--mcp--tools--skills), [§21 Data](../../README.md#21--data--databases-warehouses-lakes--data-engineering)

## Decision record · 决策记录

- **Status:** Playbook. Most departmental AI reaches an enterprise through the incumbent suite. Replacing the ERP is rarely an AI decision.
- **Accountable owner (role):** CAIO + CIO / enterprise architect + procurement lead + function DRI. Legal signs the exit clauses.
- **Last review:** 2027-01-02
- **Repo rule:** closed suites appear **only as untagged comparison text** (no adoption tags, no links), the same way §01 handles [closed frontier models](../../README.md#closed-frontier-models--comparison-reference-non-oss-no-adoption-tags).

## Decision rules · 取舍规则

| Choose… | When most of these hold | Typical failure if misapplied |
| --- | --- | --- |
| **Buy suite-embedded AI** | Process is standard; data already lives in the suite; low differentiation; vendor roadmap covers the use case; the suite is the system of record for audit | Per-seat AI add-on bought for everyone, used by few; no unit metric ([card 13](13-value-portfolio-and-measurement.md)) |
| **Compose on OSS** | Process crosses several systems; data residency or air-gap rules apply; the workflow differentiates you; suite AI pricing is out of line with value; you need model choice behind one [§06 gateway](../../README.md#06--gateway--routing--api--cost-governance) | Platform run-cost (FTE, patching, on-call) never budgeted |
| **Build (custom model / RL environment)** | A verifiable domain with proprietary data, no vendor covers it, and the capability is core IP ([§00](../../README.md#00--philosophy--concepts--the-caio-canon) Karpathy) | Internal build with no eval harness; NANDA's sample shows internal builds reaching deployment about half as often as partnerships (card 13) |

Default order: **buy where the suite is the system of record → compose across systems → build only for core IP.** Review each choice again at contract renewal.
默认顺序：套件是记录系统的先买套件 AI；跨系统流程用开源拼装；只有核心知识产权才自建。

## Per-function map · 分职能对照

| Function | Suite-embedded AI (closed, untagged) | Compose on OSS (README anchors) | Default |
| --- | --- | --- | --- |
| Office & knowledge work | Microsoft 365 Copilot; Qwen Work / DingTalk; WorkBuddy | [§16 Open WebUI](../../README.md#16--private--xinchuang--edge-deployment) + [§15 KB apps](../../README.md#15--internal-knowledge-base--research-docs--web-collection) + §06 gateway | Buy where the office suite is entrenched. Run an OSS chat front door anyway as the sanctioned lane against shadow AI |
| Customer service | Salesforce Agentforce; ServiceNow Now Assist; Zendesk AI | [§20 Chatwoot](../../README.md#20--department--vertical-agent-applications) + [§10 RAGFlow](../../README.md#10--rag--knowledge-base--data-processing) | Buy if the CRM is Salesforce or ServiceNow. Compose for omnichannel or data-residency needs |
| IT service management | ServiceNow Now Assist | [§25 GLPI / Zammad / iTop](../../README.md#25--office-collaboration-workflow--it-operations) + §08 triage agent | Follow the incumbent ITSM |
| Finance (AP/AR, close, reporting) | SAP Joule; Oracle; Kingdee 苍穹 agents; Yonyou BIP AI | [§10 parsers](../../README.md#10--rag--knowledge-base--data-processing) + [§25 Flowable](../../README.md#25--office-collaboration-workflow--it-operations) + [SAP Cloud SDK for AI](../../README.md#08--orchestration-frameworks--agents) / [Kingdee Skill Publisher](../../README.md#09--mcp--tools--skills) | Suite AI for in-ledger tasks. Compose document extraction upstream of the ledger |
| HR | Workday; SAP SuccessFactors | [§24 Frappe HRMS](../../README.md#24--erp-crm--enterprise-management-systems) (SME only) + §10 policy Q&A | Buy. Keep payroll and statutory work in the certified system |
| Sales / CRM | Agentforce; Dynamics 365 Copilot | [Salesforce sf-skills](../../README.md#09--mcp--tools--skills) + §08 agents; [§24 Krayin / Twenty](../../README.md#24--erp-crm--enterprise-management-systems) for greenfield | Follow the incumbent CRM |
| Supply-chain planning | SAP IBP; Kinaxis; o9; Blue Yonder | [§20 frePPLe](../../README.md#20--department--vertical-agent-applications) + [§21](../../README.md#21--data--databases-warehouses-lakes--data-engineering) | Buy at scale. frePPLe for mid-market or as a second opinion |
| Engineering / R&D | GitHub Copilot; Cursor; Claude Code | [card 04](04-coding-assistant-migration.md) + [§14](../../README.md#14--vibe-coding--enterprise-rd-enablement) | Compose (two-harness rule); closed clients through the gateway |
| Analytics & BI | Suite BI copilots | [§21 StarRocks / Iceberg / Superset](../../README.md#21--data--databases-warehouses-lakes--data-engineering) + §10 semantic layer | Compose across systems |

## Layering AI on incumbent systems of record · 在现有记录系统上叠加 AI

| Path | How | Controls | Use for |
| --- | --- | --- | --- |
| **1. Suite-native AI** | Switch on the vendor's agents inside SAP, Salesforce, Kingdee, etc. | Vendor RBAC; exit clauses below | Tasks entirely inside one suite |
| **2. Agent via connectors** | §08 agent calls the suite through official APIs or MCP: [SAP Cloud SDK for AI](../../README.md#08--orchestration-frameworks--agents), [Kingdee Skill Publisher](../../README.md#09--mcp--tools--skills) (👀 sample), [Skills for Copilot Studio / sf-skills](../../README.md#09--mcp--tools--skills), brokered by an MCP gateway (ContextForge / ToolHive in [§09](../../README.md#09--mcp--tools--skills)) | Service accounts `read` → `draft-write`; posting and approval stay human ([card 07](07-business-systems-of-record.md)) | Cross-system workflows |
| **3. Extract to the data plane** | CDC/ETL (SeaTunnel, Flink CDC) into Iceberg + StarRocks; catalogs Polaris / Gravitino / Unity Catalog ([§21](../../README.md#21--data--databases-warehouses-lakes--data-engineering)) | Read-only copies; lineage; no write-back | Analytics, forecasting, text-to-SQL |

**Ontology / semantic-layer pattern.** Palantir Foundry's [Ontology](https://www.palantir.com/docs/foundry/ontology/overview/) (closed, reference only) maps raw data into business **objects**, **links** and governed **actions**. Agents then reason over business entities and write back only through permissioned actions, never raw tables. The same pattern on open components: a §21 catalog, a semantic layer ([Auto Ontology / OKF](../../README.md#10--rag--knowledge-base--data-processing), both 👀), and paths 2 and 3 above, with "actions" implemented as draft-write API or MCP tools. Use it when three or more systems of record must be joined for one agent.
本体层模式：把数据映射为业务对象、关系和受控动作，Agent 只能通过授权动作写回。开源侧可用 §21 目录、§10 语义层和 MCP 草稿写入组合实现。

## Lock-in & exit clauses for closed suites · 闭源套件的锁定与退出条款

| Clause | Require in contract | Why |
| --- | --- | --- |
| **Data export** | Prompts, outputs, agent/flow configs, knowledge indexes and audit logs exportable in open formats (JSON/CSV/Parquet) on request and at termination, no extra fee, within a stated number of days | Rebuild on §21 / compose path without re-keying |
| **Pricing change** | ≥ 90-day notice; cap on per-seat or consumption uplift at renewal; transparent metering per user/BU; no forced bundling of AI SKUs | AI add-ons repriced mid-term are the most common surprise |
| **Model swap notification** | Advance notice of underlying model or version changes; right to test before cut-over; disclosure of model provider and hosting region | Silent model swaps break your evals and EU/CN residency |
| **Indemnity & data use** | IP indemnity for generated output (scope and exclusions read by legal); no training on customer data without opt-in; subprocessor list | Open weights carry no indemnity — a real trade-off for external-facing use |
| **Audit & regulatory support** | Logs and documentation sufficient for your deployer obligations (EU AI Act, model-risk reviews); incident notification SLA | You stay accountable as deployer |
| **Agent liability & scopes** | Vendor agents honor your permission model; actions logged; kill switch | Autonomy ladder in [card 15](15-roadmap-and-stage-gates.md) |
| **Termination assistance** | Transition period with continued API access | Avoid a cliff-edge exit |

> ⚖️ These are negotiation checklists, not legal advice. Final contract review belongs to legal, procurement and compliance.
> 以上为谈判清单，不构成法律意见；最终合同审查由法务、采购与合规负责。
