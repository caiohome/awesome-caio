# Adoption card 04: Enterprise coding assistants (post-Tabby/Continue/Roo)

List section: [§14 Vibe Coding](../../README.md#14--vibe-coding--enterprise-rd-enablement)

## Decision record · 决策记录

- **Status:** Migration in progress for legacy Tabby / Continue / Roo Code seats; active baseline for new seats
- **Accountable owner (role):** Engineering productivity lead + AppSec lead
- **Last review:** 2027-01-01

## Why legacy defaults were retired (verified 2027-01-01)

- [Tabby](https://github.com/TabbyML/tabby) is archived (Dec 2026; last stable v0.32.0 Jan 2026).
- [Continue](https://github.com/continuedev/continue) was acquired by Cursor (June 2026) and its README declares it unmaintained/read-only — even though GitHub's API `archived` flag remains `false`.
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) shut down and archived its repo on May 15, 2026.

## Baseline pinned · 版本基线

- **IDE:** [Cline](https://github.com/cline/cline) (`v4.x` line, Apache-2.0) as primary VS Code/JetBrains agent; [Kilo Code](https://github.com/Kilo-Org/kilocode) (MIT) as active Roo-lineage alternative. Optional open IDE: [Zed](https://github.com/zed-industries/zed) (`GPL-3.0` editor code — internal use fine) or [Void](https://github.com/voideditor/void) (`🧪`, verify team-sync backend location).
- **Terminal CLI:** [Qwen Code](https://github.com/QwenLM/qwen-code) (Apache-2.0, cleanest on-prem open-weight path) and [OpenCode](https://github.com/anomalyco/opencode) (MIT, model-agnostic). Pin extension/CLI versions and store internal mirrors of VSIX/npm packages before rollout.

## Data & license boundary · 数据与许可边界

- IDE/CLI agents default to hosted model APIs unless explicitly pointed at internal OpenAI-compatible endpoints — configure base URL to internal gateway/vLLM and block unapproved external endpoints at proxy/firewall.
- **Proprietary Claude Code is not an OSS default:** [LICENSE.md](https://github.com/anthropics/claude-code/blob/main/LICENSE.md) reserves all rights under Anthropic Commercial/Consumer Terms. Hosting or preinstalling it in internal sandbox products requires Commercial Terms, unmodified binary, and end-user-owned credentials (no reselling/intermediating model usage — see [legal docs](https://code.claude.com/docs/en/legal-and-compliance)). Do not tag it `🟢`.
- Reject subscription-pooling proxies or credential-sharing pools that violate model-vendor ToS.

## Exit triggers · 退出触发条件

- IDE/CLI repo archived or declared unmaintained (checked weekly by CI for tagged README entries and monthly via script manually for unmanaged extensions).
- Extension auto-updates introduce unreviewed telemetry, external endpoints, or breaking permission prompts — distribution goes only through an internal allowlisted extension feed pinned by hash.
- Pass-rate regression on repository-level SWE evals or token-cost-per-merged-PR increase >20% vs baseline harness.

## Warm fallback & rollback · 热备与回退方案

- **Two-harness rule:** engineers keep one primary IDE agent and one open CLI agent configured against internal gateway — switching harness does not require renegotiating model access.
- **Migration mechanics:** disable old extension in internal marketplace policy, push new pinned VSIX/CLI config bundle, run a 2-week parallel measurement on pass-rate and token cost before decommissioning legacy config.
