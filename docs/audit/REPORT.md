# awesome-caio 证据驱动审计报告 · Evidence-based Audit

- **审计日期 · Check date:** 2027-01-02。README 基线 commit `46588a5`。
- **范围 · Scope:** `README.md` 中全部 504 条带标签条目（其中 482 条指向 GitHub 仓库，22 条指向 Hugging Face、GitLab、Codeberg 或 GitHub org 页面），以及 `awesome.md`、`docs/adoption-cards/`、`bundle/`。
- **原则 · Principle:** 本次审计**不改 README**，只交付证据和建议，由维护者确认后再改内容。每条结论都附一手证据（钉到 HEAD SHA 的原始 LICENSE、GitHub API 数据、上游 README），无法核实的写"未核实"。
- **定位：** 这不是法律意见。license 结论是决策辅助，最终应由法务、合规团队复核（见第 8 节外部验证计划）。

## 0. 结论先行 · Executive summary

| 维度 | 测量结果 | 判断 |
|---|---|---|
| **License 标签** | 60 条抽样错 1 条（1.7%，95% CI 0.3–8.9%），算上存疑 3.3%（0.9–11.4%）。对全部 🟢 仓库做嵌套 LICENSE 扫描，另找出 2 个实质问题。 | **可信**。错误集中在一类问题上：**子目录单独授权的 open-core**。这类可以用机器检查。 |
| **Maturity 标签** | 抽样中错加存疑共 7/60（11.7%，5.8–22.2%）。偏差方向 **6 虚高 : 1 偏低**。 | **系统性 ⭐ 虚高**。18 个 ⭐ 仓库创建不到 18 个月，说明 star 数被当成了成熟度。 |
| **描述中的事实断言** | 60 条中 4 条与一手来源矛盾（6.7%，2.6–15.9%），另 3 条存疑。 | 描述越长、日期越多，越容易错或过时。 |
| **判断力回测**（2026-08 快照 → 现在） | 不良事件率：⭐ 6.5%（9/138），🧪 20.4%（20/98），👀 43.8%（7/16）。 | **Maturity 标签有预测力**，三档单调递减。⭐ 档漏判集中在编码助手和 Agent 框架。 |
| **决策适用性**（4 个 persona 走查） | 软件公司约 4–6 周可以做完选型；银行约 8–12 周；信创央企约 10–16 周；制造业约 12–20 周。 | **工程层锋利，合规层和行业层薄**。list 能回答"用什么"，答不了"能不能用、怎么交代"。 |
| **结构** | §21–§26 占全部带标签条目的 46%；§26 一节 67 条，比 §04–§07 加起来（44 条）还多。 | 章节已经从"决策链"退化成追加日志。 |
| **卫生问题** | 正文里泄漏了 AI 对话文本；英文镜像 awesome.md 有 131 行中文；CONTRIBUTING 规定的排序规则 44% 的分组没遵守；README 头部写"275 repos"已过时。 | 修起来便宜，但很伤专业可信度。 |

**一句话：** 这份 list 最值钱的资产是 license 判断（准确率高），最大的风险是 ⭐ 虚高和长描述过时。最大的缺口是合规和采购层，不是缺项目。所以建议方向是**减法加机制化**，不是继续扩充。

---

## 1. 方法 · Method

所有脚本都在 [tools/](tools/)，只用 Python 标准库加 `gh`，可以重跑。

| 步骤 | 做法 | 产物 |
|---|---|---|
| 抽取 | [extract.py](tools/extract.py) 把 README 解析成结构化条目（章节、分组、各类标签、描述）。 | [entries-2027-01-02.json](data/entries-2027-01-02.json) |
| 健康度 | [health.py](tools/health.py) 用 GraphQL 批量拉取：archived、HEAD SHA 和提交日期、180 天提交数、近 100 次提交的作者数、最近 release、重命名或重定向。再单独拉一次仓库创建时间。 | [health.json](data/health.json)，[created.json](data/created.json) |
| 抽样 | [sample.py](tools/sample.py) 按章节分层、比例抽样，每节至少 1 条，n=60，seed=20270102。 | [sample-seed20270102.json](data/sample-seed20270102.json) |
| 逐条核证 | 3 个核查员各负责 20 条：读 HEAD SHA 下的原始 LICENSE（不看 SPDX 字段）、排查 `ee/` 等子目录授权和权重许可证、核对 1–3 条描述断言、确认链接是不是第一方源。 | [evidence-ledger.csv](evidence-ledger.csv) |
| 全量扩展 | [nested_license.py](tools/nested_license.py) 把抽样里发现的错误类别（嵌套授权）扩展到全部 384 个 🟢 仓库做扫描。 | [nested-licenses.json](data/nested-licenses.json) |
| 回测 | [backtest.py](tools/backtest.py) 以 2026-08-21 快照（`f82c2cd`，252 条）为基线，对照今天的状态。 | [backtest.json](data/backtest.json) |
| 场景走查 | 4 个 persona 只用本仓库材料拼参考栈，记录断点。 | [scenarios.md](scenarios.md) |
| 结构审查 | MECE 检查、对照外部框架的覆盖差异、跨文件一致性、偏置分析。 | [structure.md](structure.md) |

**局限 · Limitations**

1. n=60 样本的置信区间偏宽。
2. "作者数"只统计近 180 天内最近 100 次提交，对 squash-merge、bot 提交多或 mirror 仓库有噪声，只能当弱信号。
3. 仓库 git 历史只有 4.5 个月、8 个 commit，回测窗口短。
4. 核查员和场景分析都是 AI 完成的，与本报告同源，**不能替代第 8 节的独立人类复核**。

---

## 2. License 标签准确率

### 2.1 抽样结果（n=60）

- 正确 58，错误 1，存疑 1。
- **错误：[OpenMetadata](../../README.md#21--data--databases-warehouses-lakes--data-engineering)（README:1059）**，现标 🟢，建议改 🟡。
  - 根目录是 Apache-2.0，但 `ingestion/`、`openmetadata-ui/`、`openmetadata-mcp/` 三个目录使用 **Collate Community License 1.0**：源码可见，禁止做竞争性 SaaS/PaaS，不允许再授权。`ingestion/LICENSE` 自 2024-09 就在。
  - 描述里"Apache-2.0"的说法因此不完整。
- **存疑：Bifrost（README:415）。**
  - 仓库本身是纯 Apache，没有 `ee/` 目录；但企业版放在仓库外，属于 open-core。
  - 描述里的 adaptive load balancing、cluster mode、guardrails，上游 README 都列为 **Enterprise-only** 功能。这是"把付费功能写成开源能力"的断言错误，比标签本身的问题更严重。

### 2.2 全量扫描：同一类问题还有多少

在 384 个 🟢 仓库里扫描非根目录、且不在 vendor、third_party、test 路径下的 LICENSE/COPYING/EULA 文件，再过滤出强信号（AGPL、GPL、Community/Commercial/Enterprise License 等）：

| 仓库 | 路径 | 影响 | 建议 |
|---|---|---|---|
| **Unsloth**（README:335，⭐ 🟢） | `unsloth/kernels/moe/`、`studio/` 两处为 **AGPL-3.0** | 实质性：AGPL 代码位于主包路径内 | 改 🟡，或保留 🟢 但加 ⚠️ 注明"MoE kernels 和 Studio 是 AGPL" |
| **OpenMetadata** | 同 2.1 | 实质性 | 🟡 |
| **SeaweedFS**（README:974） | `seaweed-vfs/kernel/` 为 GPL-2.0 | 可选组件，但和描述里"Pure Apache-2.0"矛盾 | 改描述措辞 |
| PaperQA2（README:765） | 可选包 `paper-qa-pymupdf` 为 AGPL（继承自 PyMuPDF） | 可选 | 描述加一句 |
| LlamaIndex | 单个 integration 包（uptrain callbacks）为 AGPL | 轻微，独立发布的包 | 无需改标签 |
| draw.io | 内嵌 libavoid-js 为 LGPL-2.1 | 轻微 | 无需改标签 |

另有 6 个仓库的目录树被 API 截断，未能完整扫描，详见 json。

**结论：** license 错误几乎全部属于**嵌套或子目录授权**这一类。回测也印证了这一点：2026-08 快照里至少 LiteLLM、Langfuse、Phoenix、FastGPT 四个 ⭐ 条目当时标 🟢，后来被纠正为 🟡；它们的 open-core 授权结构当时就已存在（证据来自这轮核查和上游 LICENSE 历史，TensorRT-LLM 待单独确认）。**这类错误可以机器检测**，应该并入 `audit.py`（见第 7 节建议 R2）。

---

## 3. Maturity 标签：⭐ 系统性虚高

### 3.1 抽样（n=60）：1 错 + 6 存疑，方向 6 虚高 : 1 偏低

| 条目 | 现标 | 建议 | 主要证据 |
|---|---|---|---|
| Page Agent（466） | ⭐ | 🧪（错误） | 2025-09 创建，约 4 名作者，最近 release 是 2026-09，MCP 仍是 Beta，找不到规模化使用证据；约 3 万 star |
| ZeroClaw（798） | ⭐ | 🧪 | 2026-02 创建，版本 v0.9.1，仍在 1.0 之前 |
| Bifrost（415） | ⭐ | 🧪 | 2025-03 创建，单一厂商，约 14 名作者 |
| Arco Design React（1342） | ⭐ | 🧪 | 180 天约 19 次提交、约 4 名作者 |
| LLMLingua（434） | 🧪 | 👀 | 180 天 6 次提交、2 名作者；最近 release 是 2024-04 |
| Skills for Copilot Studio（504） | 🧪 | 👀 | 180 天 8 次提交 |
| Prefect（1047） | 🧪 | ⭐（偏低） | 2018 年至今，v3.10.0 于 2026-12-30 发布，生产使用广泛 |

### 3.2 全量信号（482 个仓库）

- **18 个 ⭐ 仓库创建不到 18 个月**：open-code-review（228 天）、MemPalace、Paperclip、Anthropic-Cybersecurity-Skills、agent-skills、ZeroClaw、nanobot、rtk、Headroom、OpenClaw、Silo、Superpowers、Page Agent、Chrome DevTools MCP、agent-sandbox、pi、Strix、WeKnora。
  - 这些仓库的 star 中位数在 6 万左右。图例对 ⭐ 的定义是"proven at scale, de-facto standard"，而一个不到 18 个月的项目很难有可验证的规模化生产证据。
  - 结论：**star 数在被折算成 ⭐**。
- **13 个带标签条目 180 天以上没有提交**，违反了收录标准里"约 6 个月内活跃"这一条：

  | 条目 | 标签 | 距最后提交 |
  |---|---|---|
  | DAPO | 👀 | 600 天 |
  | **DeepSeek open-infra-index** | **⭐** | **596 天** |
  | STORM | 🧪 | 458 天 |
  | rerankers | 🧪 | 377 天 |
  | ModelScan | 🧪 | 317 天 |
  | Tongyi DeepResearch | 👀 | 308 天 |
  | Kingdee Skill Publisher | 👀 | 284 天 |
  | autoresearch | 👀 | 281 天 |
  | Headless UI | 👀 | 263 天 |
  | CyberSecurity-Skills | 🧪 | 231 天 |
  | Portkey Gateway | 🧪 | 221 天 |
  | TRELLIS.2 | 👀 | 210 天 |
  | AgentAegis | 👀 | 189 天 |

  其中 DeepSeek open-infra-index 是一个索引仓库而不是产品，不该标 ⭐。
- **3 个仓库已经重命名或迁移，README 没有跟上**：
  - **Envoy AI Gateway → `theagentrouter/agent-router`（Agent Router）**，现在是 *Agentic AI Foundation* 项目。README:414 仍写"`envoyproxy` / CNCF-backed"，这是**治理归属断言过时**，对采购判断有影响。
  - `jd-opensource/xllm` → `xLLM-AI/xllm`。
  - `vectorize-io/hindsight` → `hindsightai/hindsight`。
  - 现有 `audit.py` 只检查链接活着，不比对 `full_name`，所以发现不了这类问题。
- **30 个 ⭐ 仓库近期作者少于 5 人**（弱信号），需要人工看 bus factor，例如 gpt-oss、pgvector、EspoCRM、RuoYi-Vue、Wiki.js。其中 JeecgBoot 近 100 次提交里 99 次来自同一作者，EspoCRM 只有 2 名作者。

### 3.3 提议的可机器判定 ⭐ 规则

**硬门槛**，不满足就不能标 ⭐：

1. 未 archived，且不在 `KNOWN_UNMAINTAINED` 名单里。
2. 默认分支最近 90 天内有提交。
3. 仓库年龄至少 18 个月，或属于 LF/CNCF/ASF 等基金会毕业项目，或有可引用的公开生产案例（写进条目）。
4. 已发布 1.0 及以上的稳定版本；没有 release 机制的库按提交节奏判断。

**软信号**，触发后需要人工复核：近 100 次提交作者少于 5 人；12 个月内没有 release；单一厂商且有企业版。

按硬门槛 1–3 套用到全量，预计 20–25 个 ⭐ 需要降级或补充证据。候选清单来自上面的 18 个年轻仓库加 DeepSeek open-infra-index 等，由维护者逐条确认，**不要批量自动改**。

---

## 4. 描述断言准确率

60 条中 **4 条与一手来源矛盾**，另 3 条存疑：

| 条目 | README 的说法 | 一手证据 |
|---|---|---|
| Bifrost | 开源版自带 adaptive LB、cluster mode、guardrails，"1000+ models"，"约 50× LiteLLM" | 前三项是 Enterprise-only；后两项在当前上游 README 中找不到（上游写的是"23+ providers"） |
| OpenMetadata | "Apache-2.0" | 有三个子目录使用 Collate Community License |
| Accounted（907） | "约 100 个 MCP tools" | 上游写 "150+" |
| **Seafile（1222）** | GPL-2.0 是"file sync and sharing server"的社区核心 | `haiwen/seafile` 是**同步客户端**。服务端是 `haiwen/seafile-server`（AGPLv3），Web 端 seahub 是 Apache-2.0。**链接指向了错误的仓库** |

存疑三项：

- Kimi 的许可证名应为 "Kimi K3.1-Pro License"，不是 "K3 License"。
- Penpot 的当前版本线已经是 2.20，不是 2.19。
- OME 的 ADOPTERS 表是空的。

第一方源存疑两项：Seafile（见上）；ParaView 的 GitHub 仓库是只读 mirror，canonical 源在 gitlab.kitware.com。

**近期会自动过期的断言**：MiniMax M4 "ETA Jan 4, 2027"，DeepTeam "Jan 30, 2027 deprecate"。全文有 239 行、32% 的条目带 2026/2027 日期，47 行超过 600 字符。**规律：描述越长、日期越多，矛盾和过时的概率越高。**

---

## 5. 回测：2026-08 的判断经受住了吗

基线是 `f82c2cd`（2026-08-21），252 条带标签条目。"不良事件"指以下任一：上游已 archived、90 天以上无提交、已从标签列表移除、maturity 被下调。

| 当时标签 | n | archived | 90 天无提交 | 移除 | 下调 | **不良事件率** |
|---|---|---|---|---|---|---|
| ⭐ | 138 | 2 | 7 | 7 | 1 | **6.5%** |
| 🧪 | 98 | 3 | 19 | 10 | 3 | **20.4%** |
| 👀 | 16 | 1 | 7 | 1 | 0 | **43.8%** |

- **有效性：** 三档不良事件率单调递减，说明 maturity 标签确实携带预测信息，这是这份 list 专业价值的硬证据。
- **⭐ 档漏判：** AutoGen 和 Tabby 被 archived；Continue、Aider、MetaGPT、One-API 停更或移除；Portkey 被下调。这些**集中在编码助手和 Agent 框架这两个变化最快的层**。
- **License 变化：** ⭐ 档有 10 条 license 标签变过。
  - 真实世界的变化：新一代模型换了许可证（Kimi、MiniMax、GLM、Mistral）。
  - 当时的判断错误：LiteLLM、Langfuse、Phoenix、FastGPT 等 open-core 条目，授权结构早就存在（见 2.2）。
  - 2026-08 快照里还有 "🟢🟡" 双标签，违反单标签规则，现已修复。
- **建议：** 给快变层（§08、§09、§14）设更短的复核周期，例如 60 天，并要求这些层的 ⭐ 条目同时写明"替代方案"。

---

## 6. 决策适用性与结构

### 6.1 场景走查（详见 [scenarios.md](scenarios.md)）

**跨 persona 的前 10 个断点，按对决策的影响排序：**

1. **没有合规义务映射。** EU AI Act 全文只有 1 个链接（README:680）；GDPR、PIPL、跨境数据传输、生成式 AI 备案、等保、商密都没有涉及。
2. **bundle 和 Starter Stack 互相矛盾。** bundle 用 Ollama + pgvector + Open WebUI，没有 gateway 和可观测性；Starter Stack 是 vLLM + Milvus + RAGFlow + Higress + Langfuse；bundle 的 MCP 清单又写着 RAGFlow/Milvus。
3. **默认选项都没有支持/SLA 和成本信息。**
4. **"信创"只覆盖到芯片。** 没有国产 OS 和数据库（达梦、openGauss 等）；🛡️ 标签全量只有 4 个带标签条目在用；没有说明 Qwen4 或 DeepSeek-V4.1 能不能跑在 vllm-ascend 上。
5. **§06 gateway 有 9 个选项**，Starter Stack 和 card 02 给的顺序不一样，而且关键功能在付费版里。
6. **没有身份、ACL、权限感知检索这一层。**
7. **制造业关键系统缺席：** MES、PLM、OT 安全（IEC 62443）都没有；README:1167 写"MQTT brokers above"，但上文根本没有列 MQTT broker。
8. **模型来源风险没有讨论**，而且西方备选模型在 Starter Stack（Muse Glimmer 🧪）和 card 01（gpt-oss）里不一致。
9. **没有 chat 前端的默认选项。**
10. **adoption cards 只覆盖 8 层**，RAG、治理、MCP、信创都没有退出预案。

另外：RAGFlow 的默认 compose 会带上 Silo（🔴 AGPL），Starter Stack 对应那一行没有任何警示。

### 6.2 结构（详见 [structure.md](structure.md)）

- **追加日志化：** §21–§26 共 231 条，占 46%。重叠都是概念层面的：
  - §10 RAG 和 §15 知识库；爬虫分散在两边。
  - 研究型 Agent 分散在 §13 和 §15。
  - sandbox 和 MCP gateway 分散在 §06、§08、§09、§12。
  - Agent memory 放在 §10，而不是 §07。
  - GPU 调度分散在 §05 和 §21。
- **对照外部框架的缺口：**
  - **高：** 模型注册和生命周期管理（MLflow、Kubeflow 出现 0 次）。ISO 42001 A.6 和 LF AI & Data 的 MLOps 类别都需要。
  - **中：** 公平性、可解释性、漂移检测；影响评估（FRIA/AIIA）；AI Act 第 50 条要求的内容溯源（C2PA 出现 0 次）；日志留存；Agent 身份。ISO 42001 全文没有提到。
- **偏置：**
  - 中国主导的条目占 18%，但 §07、§23、§24 一条都没有。
  - §24、§25 的 ⭐ 占比达 90–92%。
  - `storytold`/ArtCraft 一个组织有 5 个带标签条目，另有 15 次提及，且多是 early-alpha 项目，读起来像推广。
- **卫生问题：**
  - **README:1285 和 awesome.md:983 泄漏了 AI 对话文本"你提到的热门审美技能包"。**
  - §26 全部 67 条描述都是中文在前，违反英文为主的双语规则；awesome.md 本应全英文，却有 131 行中文。
  - CONTRIBUTING 要求的排序：83 个分组里 37 个违反 ⭐→🧪→👀，64 个违反字母序。
  - 4 个条目缺 origin 标签（329、330、1006、1007）。
  - awesome.md 目录里有 5 个章节重复列出，且缺 §18。
  - README 头部"275 repos"已过时，实际为 482。
  - PR #3 和 #6 违反了"one project per PR"。
  - 已核实无误的部分：锚点 0 处失效；README 和 awesome.md 的 504 条标签完全对应。

---

## 7. 删减、合并、降级清单

**原则：只动证据支持的条目，每条都要维护者确认。**

| 动作 | 条目 | 理由 |
|---|---|---|
| 降级 ⭐→🧪 | Page Agent、ZeroClaw、Bifrost、Arco Design React | 见 §3.1 |
| 降级 ⭐→🧪，待复核 | 其余 14 个年龄不到 18 个月的 ⭐（见 §3.2） | 按硬门槛 3：有生产证据的补证据，没有的降级 |
| 降级 ⭐ 或移出 | DeepSeek open-infra-index | 596 天无提交，且是索引仓库不是产品 |
| 降级 🧪→👀 | LLMLingua、Skills for Copilot Studio | 活跃度不足 |
| 升级 🧪→⭐ | Prefect | 证据充分 |
| License 🟢→🟡 | OpenMetadata、Unsloth（或保留 🟢 加 ⚠️） | 嵌套的 Collate/AGPL 授权 |
| 修正描述 | Bifrost（标明 Enterprise-only 功能）、SeaweedFS（去掉"Pure"）、Accounted（150+）、Penpot（2.20）、Kimi（许可证名）、PaperQA2（pymupdf 是 AGPL） | 与一手来源矛盾 |
| 改链接 | Seafile → `haiwen/seafile-server`；Envoy AI Gateway → `theagentrouter/agent-router`，并改写治理归属；xLLM、hindsight 更新到新 org | 第一方源或重定向 |
| 移入无标签的 sunset 注记 | 180 天以上无提交的 13 条（DAPO、STORM、rerankers、ModelScan、AgentAegis、Headless UI 等，见 §3.2） | 违反"约 6 个月内活跃"的收录标准 |
| 合并 | §15 并入 §10；§13 并入 §08/§15；§20 并入 §24/§25；§00、§17、§18、§19 移到附录；§22 中与 AI 无关的工具考虑拆出 | 决策链清晰度 |
| 削减 | `storytold` 系列只保留 1–2 个最成熟的条目 | 避免推广观感 |
| 立即修复 | 删除泄漏的对话文本；更新头部 repo 数；补 4 个缺失的 origin 标签 | 专业可信度 |

---

## 8. 前 10 条结构性建议（按"对决策正确率的影响 ÷ 维护成本"排序）

| # | 建议 | 影响 | 成本 |
|---|---|---|---|
| R1 | **用 `data/entries.yaml` 作为唯一事实源**，每条带 `license_evidence: {sha, path, date}`、`maturity_evidence`、`last_verified`，由它生成 README、awesome.md 和 issue 模板。 | 根治标签漂移、双文件不一致和过时断言 | 中，一次性迁移 |
| R2 | **`audit.py` 增加 3 项检查**：①`full_name` 与链接不一致（重命名/迁移）；②嵌套的非宽松 LICENSE（复用 [nested_license.py](tools/nested_license.py)）；③⭐ 硬门槛（90 天无提交、仓库年龄）。 | 直接覆盖本次发现的全部机器可测错误类别 | 低 |
| R3 | **收紧 ⭐ 定义，写进图例**（见 §3.3）：年龄至少 18 个月，或基金会毕业，或有可引用的生产案例；明确写出"star 数不是证据"。 | 修正最大的系统性偏差 | 低 |
| R4 | **新增一个"监管与采购"平面，或单独一张 card**：EU AI Act 部署方义务、GDPR/PIPL 跨境、生成式 AI 备案和等保、SBOM、模型来源风险，映射到现有章节。 | 解决 persona 走查排名第一的断点 | 中 |
| R5 | **关键层改写成"默认选项 + 切换触发条件"**：§06 gateway、§10 向量库/解析器、§15 助手 UI、Ascend 推理路径。每层最多 1 个默认加 2 个备选，其余降为附注。 | 把"选项目录"变成"决策工具" | 中 |
| R6 | **统一 Starter Stack、adoption cards 和 bundle 三处的选型**，补齐 RAG、治理、编排、信创四张 card。 | 消除第 2 号断点那样的自相矛盾 | 中 |
| R7 | **长描述限长**（例如不超过 350 字符），版本号和日期移进 YAML 字段，正文只保留"解决什么问题 + 关键风险"。 | 减少过时和矛盾（§4 的规律） | 低到中 |
| R8 | **按层设定复核周期**：§08、§09、§14 每 60 天，其余每 180 天；由 CI 根据 `last_verified` 报警。 | 回测显示快变层漏判最多 | 低 |
| R9 | **重新定义"信创"**：把 🛡️ 从芯片扩展到 OS、数据库、中间件和密码合规；或者把 🛡️ 改名，避免误导。 | 解决 P2 persona 的根本断点 | 中 |
| R10 | **执行语言和排序规则**：lint 检查"英文在前"和 awesome.md 不得含中文；排序规则要么交给 CI 检查，要么从 CONTRIBUTING 里删掉，避免立规矩却不执行。 | 专业一致性 | 低 |

---

## 9. 外部验证计划（除了 AI 和维护者本人之外的证据）

| 验证 | 执行者 | 做法 | 通过标准 |
|---|---|---|---|
| License 盲审 | 开源合规或 OSPO 律师 1 名 | 从 [evidence-ledger.csv](evidence-ledger.csv) 取全部 60 条，外加 2.2 节的 6 个仓库；隐去现有标签后独立打 🟢/🟡/🔴 | 与本审计结论的 Cohen's κ ≥ 0.8；分歧逐条写进 ledger |
| Maturity 复核 | 对应领域的一线工程师 2 名 | 对 §7 的降级候选独立判断"是否已在生产中被规模化使用"，并给出可引用的证据 | 两人一致的条目才执行降级 |
| 场景实测 | 真实的企业架构师或 CAIO，银行和制造业各 1 名 | 按 [scenarios.md](scenarios.md) 的场景只用这份 list 做一次选型，记录耗时和断点 | 改版后同一场景的断点数下降 50% 以上 |
| 机器复现 | CI | 在 `links.yml` 中加入 R2 的检查，每周运行 | 连续 4 周 0 个硬门槛违规 |
| 预测有效性 | 时间 | 2027-07 用今天的快照重跑 [backtest.py](tools/backtest.py) | ⭐ 档不良事件率不超过 5%，且三档保持单调 |
| 外部反馈 | 被收录项目的维护者和读者 | 统计 issue 和 PR 里对标签的纠错 | 上报的错误率与本审计的估计区间一致 |

---

## 附：文件清单

- [evidence-ledger.csv](evidence-ledger.csv)：60 条逐条证据（HEAD SHA、LICENSE 路径、判定、理由）
- [scenarios.md](scenarios.md)：4 个 persona 的栈表和断点
- [structure.md](structure.md)：结构、一致性、偏置分析，内含所用脚本
- [data/](data/)：原始数据快照（条目、健康度、仓库年龄、回测、嵌套 license）
- [tools/](tools/)：可重跑的脚本
