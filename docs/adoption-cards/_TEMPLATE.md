# Adoption card: <Component / layer>

> Placeholder template — replace angle-bracket fields. Intentionally contains no example URLs so CI link checks never chase dummy hosts.

## Decision record · 决策记录

- **Component & layer:** <name> · §<section> of the CAIO list
- **Status:** <pilot / production / frozen / exiting>
- **Accountable owner (role):** <platform lead / business DRI>
- **Legal, compliance & security reviewers:** <roles>
- **Decision date / last review date:** <YYYY-MM-DD> / <YYYY-MM-DD>

## Baseline pinned · 版本基线

- **Upstream repository / model card:** <first-party URL — add as Markdown link once real>
- **Pinned version / commit / image digest:** <tag or commit SHA / sha256 digest>
- **Weight checkpoint & LICENSE hash (if applicable):** <exact checkpoint id + SHA-256 of LICENSE>
- **Deployment profile:** <GPU/NPU type, replica count, air-gap or connected>

## Data & license boundary · 数据与许可边界

- **Maximum data classification allowed:** <public / internal / confidential / PII-PHI-prohibited>
- **License(s) verified from raw text:** <SPDX + custom addenda / ee/ or enterprise/ paths / weight terms>
- **Internal-use vs SaaS / MaaS / attribution constraints:** <summary + counsel sign-off>

## Exit triggers · 退出触发条件

Review within <5> business days if any occur:

- [ ] Upstream repository archived, marked read-only, or officially declared unmaintained.
- [ ] Main-branch development pauses for >6 months (unless formally declared a frozen LTS line with active security backports).
- [ ] Code or weight LICENSE changes, adds revenue/MaaS/restriction thresholds, or moves core features into a closed `enterprise/` tree we rely on.
- [ ] Unpatched critical/high vulnerability without a compensating isolation control.
- [ ] Quality/cost/latency regression > <X>% on our §11 golden eval suite, or silent model-reroute/refusal behavior breaks workflow contracts.

## Warm fallback & rollback · 热备与回退方案

- **Fallback component & pinned version:** <alternative already evaluated>
- **Rollback mechanism:** <config flag / gateway route switch / compose service swap / S3 re-point>
- **Data migration path:** <export format, RPO/RTO, compatibility check>
- **Last rollback drill date & result:** <YYYY-MM-DD — passed / issues found>
