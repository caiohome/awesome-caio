# Adoption cards — CAIO introduction & exit records · 引入与退出卡片

> The main list (`README.md`) tells a CAIO *what can be considered*; an adoption card records *what your company actually decided* for one layer: who owns it, what data class it touches, which exact version/digest is pinned, what license boundary applies, **what event forces an exit review**, and **where you fail over**.

Keep cards short enough to update on the same PR as any version bump. This directory ships one card template plus starter cards for the reference starter-stack defaults (updated alongside the 2027-01 audit).

## Operating rules · 运转规则

1. **Owner named by role.** Every card has a business/platform owner and a security/legal contact — never "the team".
2. **Pin immutable artifacts.** Record checkpoint SHA / commit hash or container `@sha256:digest` (not `-latest`), plus weight `LICENSE` snapshot hash where weights are involved.
3. **Pre-agreed exit triggers.** Examples: upstream repo archived or declared read-only; >6 months without meaningful maintenance; weight or code license change; SaaS reroute/refusal behavior breaking eval SLO; critical unpatched CVE; vendor discontinuing an API (as happened with Kimi K2).
4. **Warm fallback.** Name a tested backup component and the last date you actually ran a rollback drill. A fallback that has never been run is a hypothesis.
5. **Weekly automated gate.** [`.github/workflows/links.yml`](../../.github/workflows/links.yml) runs `scripts/audit.py` weekly to fail when tagged repos in README are archived (or on `KNOWN_UNMAINTAINED` such as Continue). Cards extend that check to human decisions.

## Index · 卡片索引

### Part I · Decision Playbooks (D1–D7 — portfolio, sourcing, governance & economics)

| Playbook | CAIO decision(s) | Core output / control |
| --- | --- | --- |
| [`09-regulatory-overlay.md`](09-regulatory-overlay.md) | **D5** Risk & compliance | EU AI Act / GDPR / China (暂行办法·备案·标识·等保·PIPL) / US (NIST·SR 26-2) / ISO 42001 & Gartner AI TRiSM control crosswalk |
| [`10-agent-autonomy-policy.md`](10-agent-autonomy-policy.md) | **D5** Agent autonomy | L0–L4 autonomy ladder, Anthropic workflows-before-agents, Palantir governed actions, least-privilege identity & 3-layer kill switch |
| [`11-tco-build-vs-api-finops.md`](11-tco-build-vs-api-finops.md) | **D7** Funding & TCO | Self-host vs API break-even formula, hidden OSS costs, IP indemnity trade-off, §06 gateway FinOps & steward-risk backtest |
| [`12-operating-model.md`](12-operating-model.md) | **D6** Operating model & talent | CoE → hub-and-spoke → federated, Starter Stack RACI, McKinsey domain rewiring, shadow-AI front door, Palantir FDE/bootcamps & literacy |
| [`13-value-portfolio-and-measurement.md`](13-value-portfolio-and-measurement.md) | **D1 + D7** Value & ROI | Verifiability-sorted use-case pattern map, weighted intake rubric, controlled cohort measurement (METR/DORA), 90-day stop-loss |
| [`14-sourcing-suite-vs-compose.md`](14-sourcing-suite-vs-compose.md) | **D2** Buy vs compose vs build | Per-function suite-AI vs OSS map, layering AI onto incumbent ERPs/CRMs, ontology pattern & 7 closed-suite exit clauses |
| [`15-roadmap-and-stage-gates.md`](15-roadmap-and-stage-gates.md) | **D4 + D5** Rollout & gates | 0–90d / 3–9m / 9–18m sequence, Profiles A/B/C, 9-item business stage gate (paired with `stage_gate.py`) & AI system inventory |

### Part II · Layer Adoption & Exit Cards (technical & business layers)

| Card | Scope | Current primary baseline | Warm fallback / exit route |
| --- | --- | --- | --- |
| [`_TEMPLATE.md`](_TEMPLATE.md) | Blank template (placeholder text only, CI-safe) | — | — |
| [`01-foundation-models-routing.md`](01-foundation-models-routing.md) | Open-weight core + closed escalation | Jurisdiction-chosen open weights (Qwen4 / DeepSeek-V4.1 or Western Gemma 4 / gpt-oss) | Cross-lane swap + gatewayed closed escalation; pin checkpoint & LICENSE hash |
| [`02-inference-and-gateway.md`](02-inference-and-gateway.md) | Inference engine & LLM gateway | vLLM + Higress / LiteLLM (MIT core) / Agent Router (AAIF/LF) | vLLM↔SGLang swap; Higress or Agent Router when LiteLLM `enterprise/` terms conflict |
| [`03-agent-orchestration.md`](03-agent-orchestration.md) | Controllable agent runtime | LangGraph + Microsoft Agent Framework 1.x | Deterministic DAG / Pydantic AI workflows; sandbox isolation |
| [`04-coding-assistant-migration.md`](04-coding-assistant-migration.md) | IDE & CLI coding agents (post-Tabby/Continue/Roo) | Cline + Kilo Code; Qwen Code / OpenCode CLI | Swap IDE harness, keep model endpoint behind gateway |
| [`05-cyber-ai-defense-soc.md`](05-cyber-ai-defense-soc.md) | Security for AI + AI for SecOps | safetensors/cosign/Trivy + nono + OpenSearch + Vigil (pilot) | Approved vendor blue-team tiers (Daybreak Blue) + internal open-weight lane |
| [`06-data-platform.md`](06-data-platform.md) | DB, OLAP, object store, lakehouse & MinIO exit | PostgreSQL/DuckDB + StarRocks + Iceberg + SeaweedFS (or Silo for MinIO continuity) | Ceph object storage; Silo drop-in (AGPL) vs clean S3 migration tracks for legacy MinIO |
| [`07-business-systems-of-record.md`](07-business-systems-of-record.md) | Open ERP/CRM/BPM/CAD/office systems under agents | Odoo CE / ERPNext / OFBiz + Flowable BPMN + Blender/CadQuery | API-only draft-write for agents; standard format exports & restore drills |
| [`08-frontend-and-ai-ui.md`](08-frontend-and-ai-ui.md) | Frontend stack, headless UI & AI streaming | Next.js/Vite + Tailwind + shadcn/ui (or AntD/Element Plus) + AI SDK + DOMPurify | Immutable image rollback + non-stream JSON fallback; RSC hourly CVE trigger |

## Review cadence · 复核节奏

- **Quarterly:** re-run upstream checks (`python3 scripts/audit.py` locally plus raw `LICENSE` re-read for pinned versions/checkpoints) and sign the review date on each card.
- **Event-driven:** upstream archive/EOL notice, license file diff, security advisory, acquisition or pricing/restriction change, or closed-model deprecation notice triggers an immediate card review.
