# Adoption card 01: Foundation models & closed/open routing

List section: [§01 Foundation Models & Open Weights](../../README.md#01--foundation-models--open-weights)

## Decision record · 决策记录

- **Status:** Recommended baseline (pilot → production per workload eval)
- **Accountable owner (role):** CAIO office + model platform lead; data-protection officer for cross-border routing
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **Open-weight core:** [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache-2.0, 1M context) and [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) (MIT, 1M context). Pin exact HF commit revision (`refs/main` resolved SHA) and weight shard SHA-256s, never `main`.
- **Permissive Western backup:** [Gemma 4](https://huggingface.co/google/gemma-4-31B-it) (Apache-2.0) or `gpt-oss` (Apache-2.0) — pre-downloaded and validated on the same serving cluster.
- **Closed escalation lane (non-OSS, gateway-only):** pinned API IDs such as `claude-sonnet-5-6` / `claude-opus-5-6` ([Anthropic overview](https://platform.claude.com/docs/en/about-claude/models/overview)), `gpt-6.2-sol` / `gpt-6.3-astra` ([OpenAI models](https://developers.openai.com/api/docs/models)), or `gemini-4-neon` / `gemini-helium` ([Google models](https://ai.google.dev/gemini-api/docs/models)). Avoid `-latest` aliases.

## Data & license boundary · 数据与许可边界

- **Local open weights:** internal production and fine-tuned derivatives allowed under verified MIT/Apache-2.0 text. **Redistribution** of checkpoints (selling an appliance with weights) triggers license-notice obligations — legal checks redistributed bundle contents.
- **Custom weight checkpoints not in default:** GLM-5.4 (`$1B` group revenue + MaaS review clause), Kimi K3/K3.1 (internal use exempt; MaaS/revenue thresholds apply externally), MiniMax M3 (attribution/notice/written-authorization thresholds). [MiniMax M4](https://github.com/MiniMax-AI/MiniMax-M4) weights are not yet downloadable on 2027-01-01 — excluded until files + LICENSE land and re-review.
- **Closed API routing:** permitted only for data classes approved by legal/data-residency policy. Customer secrets and unreleased PII/PHI stay on local weights.
- **Three non-license CAIO decisions:** (1) **Origin** is chosen by jurisdiction × data class × internal/external use, not treated as a global default ([Card 15 Profiles A/B/C](15-roadmap-and-stage-gates.md)); (2) **IP indemnity** — open weights carry none, whereas enterprise closed APIs may offer conditional output indemnity ([Card 11](11-tco-build-vs-api-finops.md)); (3) **Regulatory overlay** — fine-tuning or rebranding open weights may trigger provider duties ([Card 09](09-regulatory-overlay.md)).

## Exit triggers · 退出触发条件

- HF checkpoint `LICENSE` file or `cardData.license` changes from MIT/Apache-2.0 on a branch tag we mirror, or a pinned model disappears from its official org.
- Closed provider retires the pinned model snapshot (notice window < contractual migration window) or silently reroutes flagged prompts (e.g. safety-classifier model downgrade) enough to break golden-set behavior.
- Closed API cost per completed task exceeds local model by >3× on measured §11 pass rates.

## Warm fallback & rollback · 热备与回退方案

- **Routing policy:** [§06 gateway](../../README.md#06--gateway--routing--api--cost-governance) routes by task tier; config flag moves closed-lane traffic back to local vLLM endpoints in one route-table update.
- **Drill requirement:** test closed → local fallback monthly with network egress to external LLM endpoints disabled.
