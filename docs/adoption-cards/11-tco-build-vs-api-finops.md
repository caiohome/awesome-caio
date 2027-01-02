# Playbook card 11: TCO — self-host vs API break-even, hidden OSS costs & FinOps

> 总拥有成本：自建与 API 的盈亏平衡、开源的隐性成本、FinOps 与托管方风险。本卡不给价格，只给公式与变量，请代入你自己的报价。

List sections: [§04 Inference Engines](../../README.md#04--inference-engines), [§05 Serving Orchestration](../../README.md#05--compute-scheduling--serving-orchestration), [§06 Gateway & Cost Governance](../../README.md#06--gateway--routing--api--cost-governance), [§07 Context Engineering](../../README.md#07--context-engineering--token-efficiency), [§01 closed-model comparison](../../README.md#closed-frontier-models--comparison-reference-non-oss-no-adoption-tags)

## Decision record · 决策记录

- **Status:** Template. Fill one copy per workload family: chat, RAG, coding, batch extraction.
- **Accountable owner (role):** CAIO office + FinOps lead (CFO delegate); platform SRE supplies utilization and throughput measurements
- **Last review:** 2027-01-02

## Variables · 变量（全部用自己的实测值与报价）

| Symbol | Meaning | Source of truth |
| --- | --- | --- |
| `N_gpu`, `p_gpu` | GPUs provisioned; fully loaded $/GPU-hour (cloud rate, or on-prem amortization + power + colo) | Finance / cloud bill |
| `H` | Hours provisioned per month. You pay for reserved hours whether or not they are used. | Capacity plan |
| `T` | Sustained output tokens/s per GPU at your SLO (latency, context length, batch) for your engine | §04 benchmark on your prompts (vLLM vs SGLang) |
| `U` | Realized average utilization, 0–1. **The most over-estimated input**: use measured weekly averages, not peak. | §05 / Prometheus |
| `FTE_ops`, `c_fte` | Platform, on-call and security staff for the stack; loaded cost per FTE | HR / platform lead |
| `C_patch` | Security patching, upgrades, CVE response, re-evaluation after each model or engine bump | Past-quarter tickets |
| `C_support` | Commercial support or enterprise-edition subscription, if any | Vendor quote |
| `P_in`, `P_out` | API $/Mtok, input and output, for the comparable model tier | Vendor price page (pin the date) |
| `h`, `d` | Prompt-cache hit rate; cache discount factor | §07 / gateway logs |
| `s` | Share of traffic that must stay on the closed escalation lane in **both** scenarios | Routing policy (card 01) |
| `V_in`, `V_out` | Monthly input and output token volume for the workload | §06 gateway metering |

## Formula template · 公式模板

```text
Self-host monthly cost   C_self = N_gpu·H·p_gpu + FTE_ops·c_fte + C_patch + C_support
Self-host capacity       Cap    = N_gpu·H·3600·T·U            (output tokens / month)
API monthly cost         C_api  = V_in·P_in·(1 − h·d) + V_out·P_out
Hybrid (both scenarios)  C_esc  = s · C_api(closed tier)       ← same in both; excluded from the delta
Compare                  C_self + C_esc   vs   (1 − s)·C_api(open-tier API) + C_esc,  valid only while V_out·(1−s) ≤ Cap
Break-even volume        V*_out ≈ C_self / P_api_eff ,   P_api_eff = effective $/output-Mtok incl. input ratio & cache
```

**Decision rule:**

- **Self-host** when *either* condition holds:
  - (a) data policy forbids egress for this data class. In that case the question is "self-host vs don't do it", not TCO. Or:
  - (b) projected `V_out·(1−s)` is at least **1.5 × V\*** for 6+ months **and** measured `U` stays above your target.
- **Otherwise, use API + §06 gateway first,** and re-run the sheet each quarter.
- **Sensitivity check:** halve `U` and double `FTE_ops`. If the decision flips, it is not robust.

## Hidden OSS costs · 开源的隐性成本

| Cost line | Why it is missed | Mitigation |
| --- | --- | --- |
| Ops staffing and on-call | "Free software" framing. This is usually the largest line. | Count FTEs explicitly; prefer Starter Stack components with low ops burden |
| Upgrade churn and re-evaluation | Engines and models release monthly; every bump needs §11 regression runs | Pin versions; batch upgrades quarterly unless a CVE forces it |
| Security response | Critical CVEs in engines, gateways or UIs need patching within hours or days | [Card 05](05-cyber-ai-defense-soc.md) scanning; support contract with an SLA |
| License surprises | Open-core `ee/` trees, BSL/ELv2 switches, acquisitions (see steward table) | Read the raw LICENSE; exit triggers on each card |
| Idle capacity | GPUs sized for peak, used at average | Shared pool (§05), scale-to-zero for batch, API for burst |
| Evaluation and red-teaming | Needed with or without an API, but often budgeted only for self-host | Budget it as a platform cost shared by all workloads |

**Commercial-support options (no endorsement):**

- the upstream vendor's enterprise edition (e.g. the `enterprise/` / `ee/` tiers noted on LiteLLM and Langfuse in §06/§11);
- Linux/Kubernetes distribution vendors that bundle inference stacks;
- cloud managed services for the same OSS engine;
- regional system integrators. For China, use domestic service providers with 信创 certification.

Record the chosen option in each card's decision record.

## Indemnity & liability · 赔偿与责任取舍

| Dimension | Open weights (self-hosted) | Closed API vendor |
| --- | --- | --- |
| Output IP indemnity | None. Apache-2.0 / MIT are provided "as is", with no warranty and no indemnity. | Several major vendors offer copyright indemnity on enterprise or API tiers, **subject to conditions** (e.g. safety filters on, no prohibited use). Read the actual contract. |
| Model behavior liability | Fully yours | Still yours toward customers; vendor liability usually capped |
| Change control | You decide when weights change (strong for GxP/validation) | Vendor deprecations and silent updates; negotiate notice periods |
| Data exposure | Stays in your perimeter | Governed by DPA, retention and residency terms |

**Rule of thumb:** for **external, customer-facing generation** where IP claims are plausible (marketing copy, code shipped to customers), weigh indemnity alongside the license color. For internal analytics and air-gapped workloads, pinned open weights usually carry the lower total risk.

## FinOps via the §06 gateway · 通过网关做 FinOps

1. **Meter everything:** one virtual key per business unit, application and environment, plus request metadata tags (use case ID, cost center). No direct provider keys in applications.
2. **Showback first (months 0–3), chargeback later.** Monthly report per business unit covering spend, tokens, cache hit and error rate. Move to chargeback only once the numbers are trusted.
3. **Budgets and limits:** soft alert at 80% of budget, hard cap at 100% per key or team, rate limits per user, and an approval workflow for overrides. Check which budget and reporting features sit in a gateway's paid `enterprise/` tier.
4. **Unit-cost dashboard, the CFO view:** `AI cost per business unit of work = (inference + allocated platform + support) / outcomes`, e.g. cost per resolved ticket, per processed invoice or per answered query. Track it next to the quality metric, because a cheap wrong answer is not savings.
5. **Optimization levers:** route by task tier (small model first, escalate on low confidence), prompt caching and context trimming (§07), batch off-peak, and cap max output tokens.

## Steward risk · 托管方风险（仓库自有回测）

The [BUSINESS-REVIEW §8](../audit/BUSINESS-REVIEW.md) backtest looked at 241 tagged projects from the 2026-08 snapshot and counted adverse events (archived, stalled, removed or downgraded) over the following 4 months:

| Steward type | n | Adverse-event rate (95% CI) | Procurement implication |
| --- | --- | --- | --- |
| Foundation / neutral governance | 12 | 0% (0–24%) | Best long-run signal; small sample |
| Big tech / model lab | 62 | 15% (8–25%) | "Big-vendor backed" ≠ safe (AutoGen-style abandonment) |
| Open-core startup / community org | 149 | 15% (11–22%) | 5 of 8 license changes happened here; acquisition risk (Langfuse, Continue, Guardrails AI) |
| Individual account | 18 | 22% (9–45%) | Require a fork plan and an internal maintainer before production |

**Limits:** the window is short, the samples are small, and the 4 categories were assigned by script plus a manual list. Re-run in 2027-07. Use steward type to size the exit budget and the support contract, not as a sole gate.
