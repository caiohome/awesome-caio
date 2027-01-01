# Contributing to Awesome CAIO · 贡献指南

Thanks for helping build the adoption-first index for Chief AI Officers. 🙏
感谢你帮忙完善这份面向 AI 负责人的「可引入性」开源索引。

This is a **curated, opinionated** list. We optimize for *enterprise introducibility*, not stars. A `🔴`-license 50k-star repo can be worth less to a company than a `🟢`-license 800-star one.

---

## The rules · 规则

1. **One project per PR.** Put it in the correct section and thematic subgroup. Within a flat list, sort by maturity (`⭐` → `🧪` → `👀`) then alphabetically; themed groups keep their local order.
   一条 PR 只加一个项目，放进对应板块与主题子组；平铺列表按成熟度（`⭐` → `🧪` → `👀`）再按字母排序，主题分组内保持组内顺序。
2. **License `🟢🟡🔴` and Maturity `⭐🧪👀` tags are mandatory on adoption entries.** Add deployment / origin / compliance tags where you can. Reference links (Canon essays, awesome/meta lists, standards, field reports, sourcing venues) and untagged *Sunset / low-activity* notes intentionally omit tags.
   引入条目必须挂许可证与成熟度标签；标准、实践案例、导航清单与「停更/归档迁移提示」不放标签，避免被误读为推荐。
3. **Never give adoption tags to archived or officially unmaintained repos.** If upstream is archived, declared read-only/unmaintained, or has not shipped commits/releases for many months without a replacement path, move it to an untagged *Sunset / maintenance watch* note and name a maintained successor. `⭐` means production-proven **and actively maintained**. `python3 scripts/audit.py` fails when a tagged line links to an archived repo.
   已归档或官方宣布停更的仓库一律不得作为带标签的新引入推荐，放入无标签迁移说明并给出继任者。
4. **One sentence of description** — say *which layer it fits and what problem it solves*, plus the decisive license/maintenance caveat. No marketing fluff, no superlatives. Avoid hardcoded star counts; prefer version/date facts that can be verified.
   描述用一句话讲清「引入到哪一层、解决什么问题」及关键许可/维护 caveat，不写营销话术，少写易过期的星数。
5. **First-party first.** Official org accounts (and official model-org model cards on Hugging Face for weight releases) beat personal forks beat second-hand aggregators. Check where a project moved (e.g. new org or merged repo) and link the current home.
   优先一手组织与官方模型卡，发现迁移或合并后链接最新官方仓库。
6. **Closed/commercial products do not go into tagged OSS picks.** If there's an OSS core, link the core repo instead (and label open-core `🟡` if `ee/` or `enterprise/` is separately licensed). Closed frontier models or proprietary clients may appear only in explicitly labeled **comparison/reference blocks with no adoption tags**.
   闭源商业产品不得作为带标签的开源引入项进入正文；闭源模型或闭源客户端只能放在明确标注的无标签对比/参照块里。

## Entry format · 条目格式

```markdown
- **[ProjectName](https://github.com/org/repo)** (`org/handle`) 🇨🇳/🌍 ⭐/🧪/👀 🟢/🟡/🔴 [🏠/☁️/📱] [🛡️/⚠️] — One-sentence, adoption-focused description.
```

Tag order after `(`org/handle`)`: **Origin** (`🇨🇳` / `🌍`) → **Maturity** (`⭐` / `🧪` / `👀`) → **License** (`🟢` / `🟡` / `🔴`) → optional **Deployment** (`🏠` / `☁️` / `📱`) and **Compliance** (`🛡️` / `⚠️`). Use a single license tag per entry — if licenses vary by model size/checkpoint, tag the default pick and state exceptions in the description. Keep `(`handle`)` minimal and free of ` — ` before the tag block so tags parse cleanly.

Example:

```markdown
- **[vLLM](https://github.com/vllm-project/vllm)** (`vllm-project`) 🌍 ⭐ 🟢 🏠 — High-throughput inference standard; 🛡️ `vllm-ascend` plugin exists for Ascend NPUs.
```

## Verifying licenses (do not trust SPDX badges alone) · 许可证核验

GitHub's SPDX detector frequently reports `NOASSERTION` or `None` for custom LICENSE files, and sometimes misses per-directory licenses. Before tagging:

- **Read the raw `LICENSE` file** (head *and* tail / preamble): Dify's current file is plain Apache-2.0 (older releases had extra terms), while Open WebUI's custom file has a white-labeling restriction and Phoenix's is Elastic License 2.0 (source-available).
- **Check open-core directories**: MIT/Apache outside `ee/` / `enterprise/` with a separately licensed tree (LiteLLM, Langfuse, Onyx, Keep, Infisical, Chatwoot, Tabby) is `🟡` open-core, not pure `🟢`. Check git submodules too (e.g. `bk-lite` `enterprise/`).
- **For model weights, read the checkpoint's HF `LICENSE`**: distinguish *internal enterprise use*, *commercial redistribution*, *UI attribution* and *MaaS / revenue thresholds* (e.g. Kimi K3 exempts internal use; Mistral 5 Flash exempts only temporary evaluation; MiniMax M3 has notice/authorization thresholds; some NVIDIA research repos are CC-BY-NC).

## What gets merged · 合并标准

A maintainer will check, before merge:

- [ ] Link is valid and points to the **first-party** repo (or official HF model card for weights).
- [ ] The stated license **matches the full license text** for the pinned version/checkpoint, including `ee/`/`enterprise/` and weight terms.
- [ ] The project is **actively maintained** (meaningful updates in the last ~6 months, no archive/EOL notice) or a genuinely maintained de-facto standard; repo is not archived.
- [ ] Tags are present, ordered and accurate; the description is one neutral sentence (or explicitly labeled reference/sunset note).
- [ ] It maps to a real layer of the CAIO decision chain; security scanners and autonomous offensive tools state cloud-token and target-scope constraints.

## What we won't include · 不收录

- Closed SaaS with no OSS core (in tagged OSS lists).
- Pure academic repros with no engineering and no maintenance.
- Repos with no license or unclear/contradictory licensing presented as commercially adoptable (reference-only mention must flag `⚠️` / `🔴`).
- Hype forks / mirrors / marketing repos, subscription-pooling gateways that violate upstream client ToS, or archived repos with high star counts.

## A note on tags · 关于标签

Tags are **decision aids, not endorsements**. They reflect the maintainers' read at a point in time and can go stale. If you think a tag is wrong (e.g. a license changed or a repo was archived), open a PR or issue with a link to the evidence — corrections are some of our favorite PRs.

---

By contributing, you agree that your contribution is licensed under [CC BY 4.0](LICENSE).
