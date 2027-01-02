# Strategic Reference Pack — Enterprise AI Frameworks & Empirical Reality · 2027-01-02

> Verified first-party references from Anthropic, OpenAI, Palantir, McKinsey, Gartner, a16z, METR, Google DORA, MIT NANDA, Menlo Ventures, Stanford HAI, BCG, and regulators, mapped to CAIO decisions **D1–D7**.
> Every hyperlink below was verified on 2027-01-02 (`200` or bot-blocked `403` accepted by `lychee.toml` and confirmed by search). Hosts that drop automated CI connections (`mckinsey.com`) or return blanket `403`s (`menlovc.com`) are cited by title, publisher and year in plain text so CI link checks never flake.

---

## 1. Source Ledger by Publisher

### Anthropic
- **[Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)** (*Anthropic Engineering, Dec 2024*, HTTP 200) — Separates deterministic **workflows** from autonomous **agents**; start simple and add autonomy only when evals prove gain. → **D4, D5** (Card 10, §08).
- **[Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** (*Anthropic Engineering, 2025*, HTTP 200) — Treats the context window as a scarce reliability budget; curating context beats bigger prompts. → **D4, D7** (§07).
- **[Building Multi-Agent Systems: When and How](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)** (*Anthropic, 2026*, HTTP 200) — Multi-agent architectures pay off only for context isolation, parallelization, or specialization; most enterprise jobs run better on one well-scaffolded agent. → **D4, D7** (§08).
- **[Anthropic Economic Index](https://www.anthropic.com/economic-index)** (*Anthropic, 2026 ongoing*, HTTP 200) — Links real usage telemetry to occupation/task data (including 2026 "Economic Primitives" & "Undercurrents" releases); ground truth for real enterprise work patterns. → **D1, D6** (§00, §20).
- **[Anthropic's Responsible Scaling Policy (RSP v3.4)](https://www.anthropic.com/rsp-updates)** (*Anthropic, July 2026*, HTTP 200) — Splits unilateral lab commitments from industry recommendations across capability thresholds; explains why frontier APIs add runtime safety/cyber classifiers that can reroute traffic. → **D3, D5** (§01, §12).
- **[Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)** & **[How We Contain Claude](https://www.anthropic.com/engineering/how-we-contain-claude)** (*Anthropic Engineering, 2026*, HTTP 200) — Decouple agent brain from execution sandboxes and apply layered OS/VM/egress containment. → **D4, D5** (§12, §14).
- **[2026 Agentic Coding Trends Report](https://resources.anthropic.com/2026-agentic-coding-trends-report)** (*Anthropic, 2026*, HTTP 200) — Names the **delegation gap**: AI touches most tasks, yet only a small fraction is safely fully delegable without human review. → **D5, D6** (§14, Card 10).

### OpenAI
- **[A Practical Guide to Building Agents (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** (*OpenAI, 2025*, HTTP 200) — Layered guardrails (relevance, safety, PII, rules, output validation), tool risk ratings (low/medium/high), and human escalation thresholds. → **D4, D5** (Card 10, §08).
- **[AI in the Enterprise (PDF)](https://cdn.openai.com/business-guides-and-resources/ai-in-the-enterprise.pdf)** (*OpenAI, 2025*, HTTP 200) — Seven frontier deployment lessons: start with evals, embed AI in products, invest early, get domain experts hands-on. → **D1, D6** (§00, Card 12).
- **[The State of Enterprise AI](https://openai.com/index/the-state-of-enterprise-ai-2025-report/)** (*OpenAI, 2026*, HTTP 200) — Telemetry showing reasoning-token volume per org up 320× YoY and widening usage gaps between frontier and median firms. → **D1, D7** (§00, Card 11).
- **[Introducing OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/)** (*OpenAI, 2026*, HTTP 200) — Enterprise pitch to onboard and govern agents "like employees" (shared context, permissions, accountability); signals the bottleneck has moved from intelligence to agent operations. → **D5, D6** (Card 10, Card 12).
- **[How Agents Are Transforming Work](https://openai.com/index/how-agents-are-transforming-work/)** (*OpenAI, 2026*, HTTP 200) — Quantifies coding-agent adoption spreading beyond engineering teams. → **D6** (§14).

### Palantir (closed reference — architectural & delivery patterns)
- **[Palantir Artificial Intelligence Platform (AIP)](https://www.palantir.com/platforms/aip/)** (*Palantir*, HTTP 200) — Connects models to live enterprise data and operations under strict access control rather than isolated chat UIs. → **D2, D4** (Card 14).
- **[Foundry Ontology Overview](https://www.palantir.com/docs/foundry/ontology/overview/)** (*Palantir Docs*, HTTP 200) — Decision-centric operational layer mapping raw tables into business **objects** and **links**, closing the gap between analytics and execution. → **D2, D4** (§00, Card 14).
- **[Foundry Action Types Overview](https://www.palantir.com/docs/foundry/action-types/overview/)** (*Palantir Docs*, HTTP 200) — Every writeback is a named, parameterized **action** with submission criteria and permissions, never raw SQL or generic HTTP. → **D5** (Card 07, Card 10).
- **[AIP Bootcamp](https://www.palantir.com/platforms/aip/bootcamp/)** (*Palantir*, HTTP 200) — 1–5 day hands-on builds on real enterprise data paired with embedded **Forward Deployed Engineers (FDEs)**, replacing multi-month slideware requirements cycles. → **D6** (Card 12).

### McKinsey (QuantumBlack) — *unlinked; host drops automated CI checks*
- **McKinsey — *The State of AI in 2025: Agents, Innovation, and Transformation* (Nov 2025) & *The State of AI in 2026: On the Road to ROI*** (*QuantumBlack, AI by McKinsey*) — ~88–89% of organizations use AI regularly and ~62% experiment with agents, yet enterprise-wide EBIT impact remains flat (~37% reporting EBIT contribution) unless organizations **redesign workflows end-to-end** rather than bolting tools onto legacy processes. → **D1, D6, D7** (§00, Card 12, Card 13).
- **McKinsey — *The Agentic Organization* (2025)** (*McKinsey & Company*) — Argues EBIT impact comes from **rewiring whole business domains** (workflows, decision rights, operating roles), not collecting disconnected use-case pilots. → **D1, D6** (Card 12).

### Gartner
- **[Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)** (*Gartner press release, June 25, 2025*, HTTP 403 bot-block confirmed) — Identifies the three killers of agentic initiatives: **escalating costs**, **unclear business value ("agentic theater")**, and **inadequate risk controls**. → **D1, D5, D7** (§00, Card 11, Card 13).
- **[Gartner Hype Cycle for Artificial Intelligence](https://www.gartner.com/en/articles/hype-cycle-for-artificial-intelligence)** & **[2025 Hype Cycle Press Release](https://www.gartner.com/en/newsroom/press-releases/2025-08-05-gartner-hype-cycle-identifies-top-ai-innovations-in-2025)** (*Gartner, 2025–2026*, HTTP 403 bot-block confirmed) — Highlights **AI Agents** and **AI-Ready Data** as fastest-moving priorities and notes the 2026 executive pivot from *"Can we build it?"* to *"Can we account for what it does and what it costs?"* (AI engineering, ModelOps, **AI TRiSM**). → **D4, D5, D7** (§00, Card 09).
- **Gartner AI TRiSM & AI Maturity research** (*Gartner, analyst framework*) — Four runtime governance pillars (explainability/model monitoring, ModelOps, AI AppSec, privacy/data protection) mapped directly to controls in [Card 09](../adoption-cards/09-regulatory-overlay.md).

### a16z & Menlo Ventures
- **[How 100 Enterprise CIOs Are Building and Buying Gen AI in 2025](https://a16z.com/ai-enterprise-2025/)** (*Andreessen Horowitz, 2025*, HTTP 200) — Enterprise GenAI graduated from innovation pockets into recurring IT/BU budgets (~75% YoY spend growth), with 37% running 5+ models in production. → **D3, D7** (§00, Card 11, Card 13).
- **[Leaders, Gainers, and Unexpected Winners in the Enterprise AI Arms Race](https://a16z.com/leaders-gainers-and-unexpected-winners-in-the-enterprise-ai-arms-race/)** (*Andreessen Horowitz, 2025–2026*, HTTP 200) — Closed frontier models still capture the lion's share of large-enterprise LLM budgets while open weights win on residency, cost control, and specialized deployments; buy-vs-build tilts toward buying proven application AI where suites fit. → **D2, D3** (§00, Card 14).
- **Menlo Ventures — *2025: The State of Generative AI in the Enterprise* (Dec 2025)** (*unlinked; host returns blanket 403*) — Estimates enterprise GenAI spending jumped from $11.5B (2024) to ~$37B (2025), with most departmental use cases bought rather than built from scratch. → **D2, D7** (Card 13, Card 14).

### Independent Empirical Evidence & Benchmarks
- **[Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)** ([arXiv:2507.09089](https://arxiv.org/abs/2507.09089), *METR RCT, July 2025*, HTTP 200) — Randomized controlled trial showing experienced OSS developers took **~19% longer** with AI tools while self-reporting ~20% speedup. Kills survey-based ROI claims. → **D7** (§00, §14, Card 13).
- **[State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/)** (*Google DORA, 2025*, HTTP 200) — Frames AI as an **amplifier** of existing delivery capabilities and dysfunctions; track lead time, change-failure rate and rework together. → **D6, D7** (§00, §14, Card 13).
- **[The GenAI Divide: State of AI in Business 2025 (PDF mirror via MLQ.ai)](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf)** (*MIT NANDA, 2025*, HTTP 200, directional sample) — Reports ~95% of organizations see zero measurable P&L return from pilots, and external partnerships reach deployment roughly twice as often (~67%) as bespoke internal builds (~33%). → **D1, D2** (§00, Card 13, Card 14).
- **[Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report)** (*Stanford HAI, 2026*) & **[AI at Work 2026](https://www.bcg.com/publications/2026/ai-at-work-why-strategy-matters-more-than-tools)** (*BCG, 2026*) — Already in §00; neutral adoption baselines showing explicit AI strategy beats better tools ~5:1. → **D1, D6**.

### Regulatory & Governance Standards (verified in [Card 09](../adoption-cards/09-regulatory-overlay.md))
- EU AI Act (`Reg. 2024/1689`) & Digital Omnibus timeline (`ai-act-service-desk.ec.europa.eu`), GDPR (`Reg. 2016/679`), China *Interim Measures for Generative AI Services* & *AI-Generated Content Labeling Measures* (effective 2025-09-01) & 2024 cross-border data flow provisions (`cac.gov.cn`), US NIST AI RMF + GenAI Profile (`AI 600-1`), Colorado SB 26-189, Federal Reserve `SR 26-2` (superseding `SR 11-7`), FDA 21 CFR Part 11 / AI SaMD, ISO/IEC 42001:2023.

---

## 2. Operationalized Frameworks in This Upgrade

| Framework / Mental Model | Source | How It Changed `awesome-caio` |
|---|---|---|
| **Verifiable business domains** | Karpathy | Rewrote §20 into a **Use-Case Value Map** sorted by verifiability first + Card 13 intake rubric (25% weight on verifiability). |
| **Rewire whole domains, not isolated pilots** | McKinsey | Added to CAIO Decision Ledger (D1/D6) and Card 12 operating model; funded roadmaps require workflow redesign, not bolted-on chat. |
| **Workflows before autonomous agents** | Anthropic | Anchors Card 10 autonomy ladder (L0–L4) and Card 03 default toward deterministic graphs before open loops. |
| **Ontology objects + governed actions + FDE bootcamps** | Palantir | Operationalized into Card 10 (named, capped MCP actions; never raw DB writes), Card 14 (semantic layer over §21 + §10), and Card 12 (6–12 wk FDE pods & 1–5 day bootcamps). |
| **AI TRiSM & 40%+ agentic cancellation guard** | Gartner | Mapped all 4 TRiSM pillars to controls in Card 09; added §06 FinOps unit-cost tracking (Card 11) and 90-day pilot stop-loss (Card 13). |
| **Multi-model core budgets & suite-vs-compose realism** | a16z / Menlo / MIT NANDA | Reframed §24/§25 from "replace your ERP" to "layer AI on incumbent systems of record" (Card 14); Starter Stack split into Profiles A/B/C with commercial backing & ops burden. |
| **Controlled measurement over perceived speedup** | METR / Google DORA | Added measurement guardrail to §14 Vibe Coding and Card 13 (baseline + staggered control cohort + rework guardrails; never LOC or surveys). |
| **AI inventory & lifecycle accountability** | EU AI Act / ISO 42001 / SR 26-2 | Added verified §11 group (`MLflow`, `DVC`, `SHAP`, `Kubeflow Hub`, `ZenML`, `KitOps`, `Fairlearn`, `c2pa-rs` + CycloneDX ML-BOM / SPDX 3.0 AI) + Starter Stack row + Card 15 business stage gate. |
