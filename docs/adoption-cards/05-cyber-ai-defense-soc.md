# Adoption card 05: Cybersecurity — protecting AI and augmenting the SOC

List section: [§12 Security & Cybersecurity](../../README.md#12--security-red-teaming--aiagent-defense)

## Decision record · 决策记录

- **Status:** Baseline for AI platform admission gates; SOC AI agents in pilot (human-on-the-loop)
- **Accountable owner (role):** CISO (or shared CAIO/CISO security council)
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **Model & artifact supply chain:** `safetensors`-only weight admission + `SHA256SUMS` manifests + [cosign](https://github.com/sigstore/cosign) signature checks + [Trivy](https://github.com/aquasecurity/trivy) image/IaC/secret scans.
- **Skill & MCP admission:** [SkillSpector](https://github.com/NVIDIA/SkillSpector) and [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) in **offline static/YARA mode**; packages published only into internal allowlisted mirror after human review.
- **Runtime containment:** [nono](https://github.com/nolabs-ai/nono) on CLI/dev hosts + Kubernetes `agent-sandbox`; agent credentials kept in proxy-injected vaults ([OneCLI](https://github.com/onecli/onecli) Apache-2.0, or Infisical `🟡` open-core).
- **Agent visibility:** [uber/ADR](https://github.com/uber/ADR) for endpoint AI inventory, session telemetry and detector benchmarking — **Prevention is not in the OSS release**, so blocking rules live in gateway/sandbox policy.
- **SOC data plane & AI triage:** [OpenSearch](https://github.com/opensearch-project/OpenSearch) (Apache-2.0 logs/findings store) + [Vigil](https://github.com/Vigil-SOC/vigil) (Apache-2.0, HITL pilot — responses stay approval requests to humans). SOAR alternative: [Tracecat](https://github.com/TracecatHQ/tracecat) (`🔴` AGPL-3.0, verify free-core authz vs paid Enterprise RBAC).
- **Pre-release model red-team:** [garak](https://github.com/NVIDIA/garak) and [PyRIT](https://github.com/microsoft/PyRIT) in CI before model/adapter promotions.

## Data & license boundary · 数据与许可边界

- Logs and security telemetry contain sensitive IPs, usernames and code — default SOC AI triage uses **internal open-weight models** on-prem.
- **Cyber-capable vendor programs (non-OSS, optional):** OpenAI [Daybreak Blue](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access) for defensive blue-team work if approved (Daybreak Red / Cyber models are invitation/additional approval only and must never process customer-facing product traffic). Anthropic/Google/MiniMax apply cyber safeguards or restricted cyber editions — record approved program IDs and data-processing terms in security architecture docs.
- AGPL components in this stack (Tracecat, MISP, Velociraptor, Wazuh engine) are `🔴`: internal deployment fine, **legal sign-off before any customer-facing service, bundling or modification distribution**.

## Exit triggers · 退出触发条件

- Archived/unmaintained scanner or agent-security tool on admission path (e.g. LLM Guard and Guardrails AI already retired and excluded).
- Scanner requires external cloud token or outbound connection we cannot disable for air-gap — disable cloud modes or swap to offline static rules; never waive egress policy for convenience.
- Any AI SOC proposal executes a write/containment action without human approval, or fails audit-log completeness check (missing prompt/tool-call/verdict record).

## Warm fallback & rollback · 热备与回退方案

- **Containment independence:** if AI triage or LLM inference is down, existing SIEM rules (OpenSearch security-analytics / Sigma rules) and manual SOC runbooks continue unchanged — AI sits on the side plane, never in the critical blocking path.
- **Model fallback:** local open-weight safety/policy model (`gpt-oss-safeguard` / internal fine-tune) replaces approved vendor API within gateway route switch if vendor refusals or rate limits interrupt incident response.
