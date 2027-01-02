# Adoption card 13: Value portfolio & measurement (decision playbook D1 + D7)

> 决策手册 13：价值组合与度量 —— 钱押在哪些场景、怎么证明有效、何时止损。

List sections: [§00 CAIO Canon (Karpathy on verifiable domains)](../../README.md#00--philosophy--concepts--the-caio-canon), [§20 Department \& Vertical Agent Applications](../../README.md#20--department--vertical-agent-applications), [§11 Evaluation / Observability](../../README.md#11--evaluation--observability--guardrails--governance), [§06 Gateway \& Cost Governance](../../README.md#06--gateway--routing--api--cost-governance), [§14 Vibe Coding](../../README.md#14--vibe-coding--enterprise-rd-enablement)

## Decision record · 决策记录

- **Status:** Playbook (a decision method, not an asset pick). Use it to rank the use-case backlog before anything in §01–§26 is chosen.
- **Accountable owner (role):** CAIO (portfolio) + CFO business partner (baseline and benefit sign-off) + one business DRI per use case
- **Last review:** 2027-01-02

## Use-case pattern map · 场景模式地图

Sort by **verifiability** first. Karpathy's point (see [§00](../../README.md#00--philosophy--concepts--the-caio-canon)): models are strongest where outputs can be checked automatically. Those domains are also where ROI can be measured and risk bounded. Suite products are an untagged comparison only.
按「可验证性」排序：结果能被自动检查的场景，ROI 可测、风险可控，应先做。

| Pattern | Typical functions | Value driver → unit metric | Verifiability | Data prerequisites | Risk tier | OSS path (README) | Suite alternative (closed, untagged) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ticket deflection & self-service | Customer service, IT/HR desk | Cost per ticket, self-resolution rate, first-contact resolution | **High**: ticket closed, reopened or escalated | Curated KB, 6–12 months of labelled tickets | Medium | [§20 Chatwoot](../../README.md#20--department--vertical-agent-applications) + [§10 RAGFlow](../../README.md#10--rag--knowledge-base--data-processing) + [§06 gateway](../../README.md#06--gateway--routing--api--cost-governance) | Salesforce Agentforce, ServiceNow Now Assist, Zendesk AI |
| Document extraction | Finance AP/AR, procurement, legal intake | Minutes per document, field error rate, person-days | **High**: reconcile against human keying or ERP postings | Sample documents per type, field rules | Medium | [§10 Docling / MinerU](../../README.md#10--rag--knowledge-base--data-processing) + [§25 Flowable](../../README.md#25--office-collaboration-workflow--it-operations) | SAP, Kingdee, Yonyou built-in AI |
| Drafting & rewriting | Marketing, HR, legal, sales | Cycle time to approved draft, rework rate | Medium: rubric plus human edit distance | Templates, style guide, approved examples | Low–medium | [§16 Open WebUI](../../README.md#16--private--xinchuang--edge-deployment) + §10 + [§11 evals](../../README.md#11--evaluation--observability--guardrails--governance) | M365 Copilot, Qwen Work |
| Coding & R&D | Engineering | Lead time, change-failure rate (DORA). **Never lines of code** | **High**: tests and CI | Repos, CI, test coverage | Medium | [card 04](04-coding-assistant-migration.md) + [§14](../../README.md#14--vibe-coding--enterprise-rd-enablement) | GitHub Copilot, Cursor, Claude Code |
| Knowledge Q&A | All staff | Time-to-answer, escalation rate | **Low**: answers are hard to auto-grade | Permission-aware document store, identity/ACL | Medium–high | §10 + [§15](../../README.md#15--internal-knowledge-base--research-docs--web-collection). **No identity/ACL layer in the list yet** | Glean, M365 Copilot |
| Planning & optimization | Supply chain, scheduling | Inventory turns, on-time delivery | **High**: simulate against history | Clean ERP/MES history | Medium | [§20 frePPLe](../../README.md#20--department--vertical-agent-applications) + [§21 data plane](../../README.md#21--data--databases-warehouses-lakes--data-engineering) | SAP IBP, Kinaxis, o9 |
| Agentic operations | Finance ops, IT ops, back office | End-to-end cycle time, exceptions per 100 cases | Varies: high only where postings reconcile | Stable system APIs, service accounts | **High** | [§08](../../README.md#08--orchestration-frameworks--agents) + [§09](../../README.md#09--mcp--tools--skills) + [card 07](07-business-systems-of-record.md) (draft-write only) | Agentforce, SAP Joule |

## Intake scoring rubric · 准入打分

Score each criterion from 1 to 5 and take the weighted mean. A use case has to clear the hard gates even when its score is high.

| Criterion | Weight | 1 | 3 | 5 |
| --- | --- | --- | --- | --- |
| **Value** (annualized, CFO-agreed) | 25% | Anecdotal, no unit metric | Unit metric named, volume known | Unit metric × volume exceeds 10× run cost |
| **Verifiability** | 25% | Only human judgment | Rubric plus sampled human review | Automatic check (tests, reconciliation, closed/reopened) |
| **Data readiness** | 20% | Data scattered, no owner | Data exists, needs cleaning or ACLs | Clean, owned, permissioned, accessible by API |
| **Risk (inverse)** | 15% | Customer-facing, regulated decision, money moves | Internal with human approval | Internal, reversible, L0–L1 autonomy |
| **Time-to-value** | 15% | More than 9 months | 3–9 months | Pilot readout within 90 days |

- **Fund a pilot** at ≥ 3.8. **Backlog with a named prerequisite** at 3.0–3.7 (usually data readiness). **Decline** below 3.0.
- **Hard gates:** data readiness of 1 means you start a [§21](../../README.md#21--data--databases-warehouses-lakes--data-engineering) data project first. If verifiability is 2 or lower and risk is High, no autonomy above L1 (see [card 15](15-roadmap-and-stage-gates.md)).
- 打分不能替代硬门槛：数据就绪度为 1 的，先做数据治理；低可验证性加高风险的，Agent 只能起草。

## Measurement method · 度量方法

| Step | What to do | Evidence kept |
| --- | --- | --- |
| 1. Baseline | Measure the unit metric for 4–8 weeks **before** rollout, on the same queue, team and season | Baseline sheet signed by the finance partner |
| 2. Comparison design | Control group, or a **staggered rollout** (teams switch on in waves so late waves act as controls). Avoid a single before/after cut | Cohort assignment list |
| 3. Primary metric | One unit outcome per pattern (table above). Usage, seats and prompt counts are adoption signals, not value | Weekly dashboard |
| 4. Guardrail metrics | Quality (eval pass rate, error rate), **rework** (reopen rate, edit distance, reverted PRs), escalations, incidents | [§11](../../README.md#11--evaluation--observability--guardrails--governance) traces and eval runs |
| 5. Unit cost | AI cost per unit (per ticket, per document, per merged PR), taken from gateway showback | [§06](../../README.md#06--gateway--routing--api--cost-governance) budget and usage logs |
| 6. Readouts | Day 30 (instrumentation works), day 60 (trend), day 90 (decision) | Readout memo |

**Stop-loss at day 90:** this matches the [🧪 Pilot](../../README.md#legend) 30–90-day window. Set the improvement target X% in advance. If the primary metric has not improved by X% against control **and** every guardrail has held, stop or pivot. Do not extend the pilot just because adoption is high.
止损：90 天内单位指标未达预设改善幅度（且护栏指标未恶化）即停止或转向，不因「用的人多」而延期。

## Pitfalls & evidence · 常见陷阱与证据

- **Perceived speed-up is not measured speed-up.** METR's 2025 randomized controlled trial ([blog](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [paper](https://arxiv.org/abs/2507.09089)) had experienced open-source developers work on mature repos they knew well. With early-2025 AI tools they took **~19% longer**, yet they believed AI had made them faster. Measure time against a control; do not survey for it.
- **AI amplifies the delivery system you already have.** DORA's [2024 report](https://dora.dev/research/2024/dora-report/) linked higher AI adoption to lower software-delivery throughput and stability. The [2025 State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/) frames AI as an amplifier of existing strengths and weaknesses. Track change-failure rate alongside speed.
- **Bolting AI onto old work does not create value; redesigning the work does.** McKinsey's *The State of AI* 2025 survey ties enterprise EBIT impact to fundamental workflow redesign, not tool deployment. (No link: McKinsey's site times out automated link checks.) Each funded use case needs a redesigned process map, not only a licence.
- **Pilot-to-P&L gap.** MIT NANDA's *The GenAI Divide: State of AI in Business 2025* ([PDF, copy hosted by MLQ.ai](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf)) reports that 95% of organizations get zero measurable return. In its sample, external partnerships reached deployment about 67% of the time against about 33% for internal builds. The figures are preliminary: 52 interviews, 153 survey responses and about 300 public initiatives. Read them as directional.
- **Spend is rising faster than proof.** a16z's [2025 CIO survey](https://a16z.com/ai-enterprise-2025/) found respondents expecting about 75% budget growth, with 37% running five or more models. That makes gateway-level unit-cost tracking mandatory. Menlo Ventures' *2025 State of Generative AI in the Enterprise* puts enterprise GenAI spend at about $37B, with most use cases bought rather than built. (No link: the site returns 403 to every automated request.) Cross-check with [card 14](14-sourcing-suite-vs-compose.md).
- **Knowledge Q&A feels easy and scores poorly.** Low verifiability plus ACL risk. Fund it after one high-verifiability win, not as the first flagship.
