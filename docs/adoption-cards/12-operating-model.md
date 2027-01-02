# Playbook card 12: AI operating model — structure, roles, RACI, intake & talent

> AI 运营模式：组织形态、关键角色、按技术栈分层的 RACI、需求受理、影子 AI 应对、素养培训与人才策略。

List sections: [Reference Starter Stack](../../README.md#reference-starter-stack), [§06 Gateway](../../README.md#06--gateway--routing--api--cost-governance), [§16 Private deployment (Open WebUI)](../../README.md#16--private--xinchuang--edge-deployment), [§20 Department & Vertical Agents](../../README.md#20--department--vertical-agent-applications), [§00 CAIO Canon](../../README.md#00--philosophy--concepts--the-caio-canon)

## Decision record · 决策记录

- **Status:** Playbook. Choose a structure per maturity stage and revisit it at each stage gate.
- **Accountable owner (role):** CAIO, with the CEO/COO as sponsor; HR for roles and talent; business unit heads for domain champions
- **Last review:** 2027-01-02

## Structure by maturity · 按成熟度选组织形态

| Stage | Signal | Structure | Central team owns | Business units own | Main risk |
| --- | --- | --- | --- | --- | --- |
| **1 · Start** (0–12 months) | Few pilots; no shared platform; shadow AI widespread | **Centralized CoE** | Platform, gateway, evals, policy, first 2–3 use cases | Problem statements, data access, acceptance | Bottleneck, and a CoE disconnected from P&L |
| **2 · Scale** (1–3 years) | Shared Starter Stack live; 5+ production use cases | **Hub-and-spoke** | Platform-as-a-product, guardrails, model routing, risk and evaluation standards | Embedded AI product owners and engineers build domain apps on the platform | Inconsistent quality across spokes |
| **3 · Embed** (3+ years) | AI in most domain workflows; mature FinOps | **Federated** with a thin center | Standards, shared infrastructure, risk oversight, talent marketplace | Full domain AI teams with their own budgets | Fragmentation, duplicated platforms, governance drift |

**Domains, not use cases.** McKinsey's research on capturing AI value argues that EBIT impact correlates with *rewiring whole domains*: redesigning end-to-end workflows, roles and decision rights in areas such as customer service, supply chain or software engineering. Collecting isolated use cases that bolt AI onto legacy steps does not show the same effect. Fund **domain roadmaps** with a business owner, not a portfolio of disconnected pilots.

## Core roles · 核心角色

| Role | Accountable for | Typical background |
| --- | --- | --- |
| **AI product owner** (per domain) | Business outcome, unit metric, adoption, workflow redesign, and the level decision in [card 10](10-agent-autonomy-policy.md) | Product manager or process owner from the domain |
| **Eval engineer** | Golden sets, regression gates, red-team cadence, release go/no-go evidence (§11/§12) | ML engineer or QA/SDET with statistics skills |
| **AI risk officer** | Risk tiering, [card 09](09-regulatory-overlay.md) control mapping, inventory, incident review | Model risk, compliance or privacy |
| **Platform SRE** | Inference, gateway, data-plane uptime, capacity, patching, kill switch | SRE or infrastructure |
| **Business AI champion** (per team) | Local training, surfacing use cases, first-line feedback, sanctioned-tool adoption | Respected practitioner, ~10–20% time allocation |
| **FinOps lead** | Showback/chargeback, budgets, unit-cost dashboard ([card 11](11-tco-build-vs-api-finops.md)) | Finance or cloud FinOps |

## RACI per Starter Stack layer · 按技术栈分层的 RACI

R = responsible · A = accountable · C = consulted · I = informed. Columns: CAIO office (CAIO), platform SRE (SRE), AI product owner (PO), eval engineer (EVAL), AI risk officer (RISK), security (SEC), legal/DPO (LEGAL).

| Layer | CAIO | SRE | PO | EVAL | RISK | SEC | LEGAL |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Open-weight models & closed lane | A | R | C | R | C | C | C (weight license, transfers) |
| Inference / serving orchestration | I | A/R | I | C | I | C | — |
| Gateway (keys, quota, budget, audit) | A | R | C | I | C | C | I |
| Agents / apps | C | C | A/R | C | C (level approval) | C | I |
| RAG & data plane | I | R | A (content owner) | C | C | C | C (retention, residency) |
| Govern (observability, evals, guardrails) | A | R | C | R | C | C | I |
| Secure (scanning, red-team, sandbox) | I | R | I | C | C | A | I |
| Base / Xinchuang hardware | A | R | — | I | I | C | C (procurement) |

## Intake & prioritization · 需求受理与优先级

1. **Single intake form:** problem, owner, unit metric and baseline, data classes, expected autonomy level, and whether the use is external or internal.
2. **Score:** value × verifiability × data readiness ÷ risk tier (the scenario value map in [BUSINESS-REVIEW §2](../audit/BUSINESS-REVIEW.md)).
3. **Triage lanes:**
   - *self-serve* on the sanctioned front door;
   - *platform pattern*, a known template (RAG, draft agent);
   - *bespoke*, which needs CoE capacity.
4. **Gates:**
   - **Pilot:** 30–90 days, matching the 🧪 tag.
   - **Production:** requires all of the following:
     - eval threshold met;
     - unit cost at or below target;
     - risk sign-off;
     - rollback drill recorded ([`stage_gate.py`](../../bundle/scripts/stage_gate.py) for the technical side).
   - **Stop rule:** no unit-metric improvement within 90 days → stop or pivot.

## Shadow-AI response · 影子 AI 应对

Shadow AI is reduced by providing something better, not by banning it.

- **Sanctioned front door:** [Open WebUI](../../README.md#16--private--xinchuang--edge-deployment) (🟡, check its branding clause) or [LibreChat](https://github.com/LibreChat-AI/LibreChat) (MIT, joining ClickHouse; not a tagged list entry — run your own license and acquisition review).
- **Route every model call through the §06 gateway,** so you get SSO, per-user quotas, logging, PII redaction and approved model routing in one place.
- **Publish a one-page acceptable-use policy** naming approved tools by data class.
- **Detect, then redirect:** use CASB/proxy logs of public AI domains to find usage, then send people to the front door instead of blocking outright.
- **Measure** the migration rate each month.

## AI literacy · AI 素养

Tiered and recorded, because EU AI Act Art. 4 expects measures proportionate to role ([card 09](09-regulatory-overlay.md)):

| Tier | Audience | Length |
| --- | --- | --- |
| All staff | Everyone: safe use, data classes, verification habits | ~1 h |
| Builders | Prompt/context engineering, evals, agent security | ~2 days |
| Leaders | Risk tiers, unit economics, workflow redesign | Half day |
| Role-specific add-ons | HR, credit, clinical | Varies |

Keep attendance records as audit evidence.

## Palantir-style delivery pattern · 前置部署与训练营模式

- **Forward-deployed engineers (FDE):** small platform engineering pods sit *inside* a business unit for 6–12 weeks, building on that unit's real data and systems. Each pod converts a domain workflow into ontology-style objects plus permissioned actions ([card 10](10-agent-autonomy-policy.md)), then hands over to the embedded AI product owner.
- **Bootcamps:** 1–5 day hands-on sessions where business users and engineers build a working prototype on production-like data, replacing long requirements cycles. Outputs go straight into the intake queue with a measured baseline.

## Talent: build / buy / borrow · 人才策略

| Option | Use for | Watch out |
| --- | --- | --- |
| **Build** (upskill, internal mobility) | AI product owners, champions, domain evaluators; anyone who needs deep process knowledge | Takes time; needs protected time allocation |
| **Buy** (hire) | Platform SRE for GPU/inference, eval engineering, AI security: scarce core skills you must own | Market cost; do not hire before the platform decision |
| **Borrow** (partners, contractors, vendor FDEs) | Bootstrapping stage 1, specialist audits, surge capacity | Require knowledge transfer and code ownership in contract; avoid permanent dependence |
