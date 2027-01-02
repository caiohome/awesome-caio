# Adoption card 02: Inference engines & LLM gateway

List sections: [§04 Inference](../../README.md#04--inference-engines), [§06 Gateway](../../README.md#06--gateway--routing--api--cost-governance)

## Decision record · 决策记录

- **Status:** Production baseline
- **Accountable owner (role):** Model-serving platform lead + security gateway owner
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **Primary engine:** [vLLM](https://github.com/vllm-project/vllm) (`v0.36` release line verified Dec 2026; pin exact image `@sha256` digest). Xinchuang / Ascend variant: `vllm-ascend` (`v0.30` line).
- **Alternative engine:** [SGLang](https://github.com/sgl-project/sglang) (`v1.0.x` line) kept benchmarked on the same model checkpoint for hot failover.
- **Gateway:** [Higress](https://github.com/higress-group/higress) (pure Apache-2.0, `v2.2` line) or [Agent Router (ex-Envoy AI Gateway)](https://github.com/theagentrouter/agent-router) (AAIF/LF, Apache-2.0, Envoy/K8s-native) for clean-license/air-gap deployments, or [LiteLLM](https://github.com/BerriAI/litellm) for broadest model adapters. **One-API removed from defaults** (no main commits since Feb 2025). Wire gateway keys and budgets to BU showback/chargeback and unit-cost dashboards per [Card 11](11-tco-build-vs-api-finops.md).

## Data & license boundary · 数据与许可边界

- vLLM / SGLang / Higress are Apache-2.0 across the core. TensorRT-LLM is **not** pure Apache (selected kernel/cubin dirs under NVIDIA Software License Agreement — `🟡`).
- **LiteLLM is open-core (`🟡`):** MIT outside `litellm/enterprise/`; SSO/RBAC/admin features inside that directory follow a separate commercial license. Confirm which gateway features you use come from MIT paths before scaling.
- Gateway logs are sensitive: prompts and tool arguments may contain PII or API keys — ship redacted audit logs to SIEM, enforce retention limits.

## Exit triggers · 退出触发条件

- Image published without provenance/SBOM or failing Trivy critical CVE policy; license file adds restrictions or moves gateway auth/rate-limit features into closed paths.
- Engine upgrade drops support for our pinned model architecture or causes >10% throughput regression at target p99 latency.
- Upstream gateway repository archived or main-branch commits stall >6 months (automatic weekly CI alert).

## Warm fallback & rollback · 热备与回退方案

- **Engine rollback:** Kubernetes deployment keeps previous `@sha256` image spec; rolling revert does not touch model weights volume.
- **Gateway rollback:** internal DNS/service endpoint points clients at standby Higress replica set; OpenAI-compatible client contracts hide engine swap from applications.
