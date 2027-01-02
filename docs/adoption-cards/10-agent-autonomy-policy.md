# Playbook card 10: Agent autonomy policy — L0–L4 ladder

> Agent 自主度政策：按场景风险决定 Agent 能做到哪一级，每一级配什么控制。

List sections: [§08 Orchestration & Agents](../../README.md#08--orchestration-frameworks--agents), [§09 MCP / Tools / Skills](../../README.md#09--mcp--tools--skills), [§11 Evaluation / Guardrails / Governance](../../README.md#11--evaluation--observability--guardrails--governance), [§12 Security & Agent Defense](../../README.md#12--security-red-teaming--aiagent-defense)

## Decision record · 决策记录

- **Status:** Company-wide policy. It generalizes the [card 07](07-business-systems-of-record.md) rule that agents may only create drafts through an API.
- **Accountable owner (role):** AI risk officer (policy) + the business process owner of each use case (the accountable human). Platform SRE runs the kill switch.
- **Last review:** 2027-01-02

## Design principles · 设计原则

1. **Workflows before agents.** Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) separates *workflows* (predefined code paths: chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) from *agents* (the model chooses its own steps). Start with the simplest design and add autonomy only when evals show it improves outcomes. In practice most L1–L2 cases should be deterministic graphs: LangGraph or a DAG (§08, [card 03](03-agent-orchestration.md)).
2. **Layered guardrails plus planned human intervention.** OpenAI's [A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) stacks relevance and safety classifiers, PII filters, moderation, rules-based checks, output validation and **tool risk ratings** (low, medium or high, based on write access, reversibility and financial impact). It also escalates to a human when failure thresholds are exceeded or an action is high-risk.
3. **Actions, not raw writes.** Palantir's [Foundry action types](https://www.palantir.com/docs/foundry/action-types/overview/) model every change to business objects as a named, parameterized **action** with permissions and submission criteria (validation rules), executed as a governed writeback. Apply the same pattern with open tools: expose `create_refund_draft(order_id, amount ≤ cap)` through an MCP server behind a §09 gateway, never SQL or generic HTTP.

## The ladder · 自主度阶梯

| Level | What the agent may do | Allowed use-case risk tier | Mandatory controls (cumulative) | Typical example |
| --- | --- | --- | --- | --- |
| **L0 · Advise** | Read-only retrieval, summarize, recommend | All tiers, including high-risk (as decision support only) | Full trace logging (§11); permission-aware retrieval; output disclaimer | Policy Q&A, contract clause comparison |
| **L1 · Draft** | Creates drafts or proposals; a **human submits** | Medium and high, with named approver | + draft-only service-account scope ([card 07](07-business-systems-of-record.md)); sampled QA review (e.g. ≥5% weekly); diff shown to approver | Draft journal entry, draft customer reply, PR opened but not merged |
| **L2 · Bounded execute** | Executes **within hard limits** (amount, count, scope) | Medium, reversible actions only | + per-action and daily caps enforced **outside the model** (gateway/tool layer); idempotency keys; **rollback path tested**; **daily reconciliation** against the system of record; anomaly alerts | Refunds under a set cap, re-routing tickets, resetting passwords |
| **L3 · Execute, review after** | Autonomous execution; humans review samples and exceptions | Low-risk, high-volume, reversible | + eval thresholds gated in CI (golden-set pass rate, tool-call accuracy); real-time monitoring and drift alerts; auto-demotion to L2 when metrics breach; quarterly red-team (§12) | Tagging/classification, internal knowledge upkeep, log triage |
| **L4 · Fully autonomous** | Sets own goals and acts across systems without review | **Not permitted on business systems of record** today | — (research sandboxes only, isolated per §12 nono / sandbox entries) | Autonomous research in a sandbox (§13) |

**Tier rule:** a use case's maximum level is the **lower** of its risk-tier cap and the highest level its evals have proven. High-risk uses (EU AI Act Annex III, credit, HR, medical, safety; see [card 09](09-regulatory-overlay.md)) cap at L1. Irreversible actions cap at L1 regardless of tier: payments out, deletions, external communications to regulators, master-data overwrite.

## Identity & least privilege · 身份与最小权限

| Control | Requirement | List pointer |
| --- | --- | --- |
| **One identity per agent per use case** | Dedicated service account or workload identity. Never a shared human's token; never one "AI" super-account. | §11 [Agent Governance Toolkit](../../README.md#11--evaluation--observability--guardrails--governance) (zero-trust agent identity) |
| **Scopes match the level** | L0 `read`; L1 `draft-write`; L2 `execute` on named actions with caps; `post/approve` stays with human roles or workflow-engine transitions | [card 07](07-business-systems-of-record.md) agent ↔ record isolation |
| **Tools only via gateway** | MCP and tool calls go through an authenticated, RBAC-enforcing, audited gateway. Agents never hold backend credentials. | §09 ContextForge / MCP Gateway / ToolHive; §06 |
| **User-delegated context** | When acting for a user, the agent carries that user's entitlements (on-behalf-of), so retrieval cannot exceed what the user may see | [§15 Onyx](../../README.md#15--internal-knowledge-base--research-docs--web-collection) (connector RBAC/doc-level ACLs) + query-time ACL filters in §10 RAG |
| **Sandboxed execution** | Code and shell tools run in isolated sandboxes with egress deny | §12 nono, skill/MCP scanners |
| **Short-lived secrets** | Tokens expire and rotate; `${VAR}` placeholders only in config | [bundle MCP manifest](../../bundle/mcp/README.md) |

## Kill switch, rollback & reconciliation · 熔断、回退与对账

- **Kill switch, three layers, drilled quarterly:**
  1. Revoke the agent's credential at the identity provider.
  2. Set the gateway route for that agent key to `deny`.
  3. Disable its workflow in the orchestrator.
  
  Revoking the credential must not corrupt data, because writes are drafts or idempotent actions.
- **Auto-demotion triggers:** eval pass rate drops below threshold; reconciliation break; a guardrail block rate spike; a new critical CVE in the agent's dependency chain; an upstream model snapshot change that was not re-evaluated (see card 01 exit triggers).
- **Reconciliation (L2+):** each day, compare the agent action log to the system of record (count, sum, status). An unexplained difference freezes the agent at L1 until the root cause is closed.

## Liability & ownership · 责任归属

- **A named human owns every agent,** by role: the process owner is accountable for outcomes, platform SRE for availability, and the AI risk officer for the policy and level approval. "The model decided" is not an acceptable incident root cause.
- **Level changes are change-controlled.** Promotion from L*n* to L*n+1* needs eval evidence, a rollback drill record and risk sign-off, recorded on the use case's adoption card.
- **Customer-facing harm** (wrong refund, wrong advice) is the company's liability regardless of model vendor. Open weights come with no warranty; check closed-vendor terms in [card 11](11-tco-build-vs-api-finops.md).
- **Incident handling:** agent incidents follow the normal incident process. Preserve traces (§11) as evidence, and add a post-incident golden-set case before re-enabling.
