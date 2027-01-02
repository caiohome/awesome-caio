# New-entry & Starter-Stack evidence · 2027-01-02

> Evidence pack for (A) a proposed §11 group **"AI inventory, model registry & lifecycle"** and (B) Starter Stack steward / ops / commercial-support metadata.
> Method: `gh api repos/{repo}` (archived, created, stars, SPDX), `repos/{repo}/commits/{default}` (HEAD SHA + committer date), `releases/latest`, root listing + recursive tree grep for `LICENSE*` / `ee/` / `enterprise/`, raw root LICENSE text decoded; first-party pages fetched with `curl` on 2027-01-02. SPDX shown only as a cross-check; tags follow raw LICENSE.
> Maturity bar used (per brief + REPORT §3.3): ⭐ only if ≥18 months old **and** HEAD commit ≤90 days (i.e. ≥ 2026-10-04) **and** production-proven (foundation project or public adopters). Where REPORT §3.3 rule 4 (stable ≥1.0) would change the answer it is flagged.
> Decision aids only — not legal advice.

## Part A — AI inventory, model registry & lifecycle candidates

Key: **Rec** = ✅ add as tagged entry · 🔗 untagged reference/standard · ↪ already in README (cross-reference) · ❌ exclude.

| Candidate (first-party URL) | HEAD SHA @ date | Created | Archived | Latest release | Raw LICENSE (root + nested) | Steward | Suggested tags | Rec |
|---|---|---|---|---|---|---|---|---|
| [MLflow](https://github.com/mlflow/mlflow) | `c8af44ddbd06` 2027-01-02 | 2018-06 | no | v3.19.0 (2026-12-21) | Apache-2.0 (`LICENSE.txt` ©Databricks; `libs/skinny`, `libs/tracing` also Apache); no `ee/` | Foundation (Linux Foundation, "Backed by Linux Foundation" on mlflow.org), Databricks-originated | 🌍 ⭐ 🟢 🏠 | ✅ |
| [Kubeflow Hub (Model Registry)](https://github.com/kubeflow/hub) — `kubeflow/model-registry` **renamed** | `63f3f0b678fc` 2026-12-15 | 2024-01 | no | v0.3.18 (2026-10-22) | Apache-2.0, no other LICENSE | Foundation (Kubeflow/CNCF); Red Hat drives dev + 12-month maintenance-notice pledge; README says **Alpha** | 🌍 🧪 🟢 🏠 | ✅ |
| [DVC](https://github.com/treeverse/dvc) — `iterative/dvc` **moved to `treeverse`** (lakeFS by Treeverse) | `27b2d7fcd9c5` 2026-12-25 | 2017-03 | no | 3.68.0 (2026-12-25) | Apache-2.0, single LICENSE | Open-core startup (Treeverse/lakeFS) | 🌍 ⭐ 🟢 🏠 | ✅ |
| [ZenML](https://github.com/zenml-io/zenml) | `f5c887998de2` 2026-12-17 | 2020-11 | no | 0.100.0 (2026-12-17) | Apache-2.0 root; nested LICENSEs only in `examples/` and a vendored UI ext; no `ee/` in repo (ZenML Pro is a separate SaaS) | Open-core startup (ZenML GmbH) | 🌍 🧪 🟢 🏠 (pre-1.0; single vendor w/ Pro) | ✅ |
| [KitOps](https://github.com/kitops-ml/kitops) — `jozu-ai/kitops` **moved to `kitops-ml`** | `db2794b03e84` 2026-12-17 | 2024-02 | no | v1.17.0 (2026-11-06) | Apache-2.0, single LICENSE | Foundation (CNCF sandbox per README), Jozu-originated | 🌍 🧪 🟢 🏠 (⭐ defensible by bar; kept 🧪: sandbox + single-vendor soft signal) | ✅ |
| [c2pa-rs (CAI Rust SDK)](https://github.com/contentauth/c2pa-rs) | `f7f8d6884f09` 2026-12-23 | 2022-05 | no | c2pa-c-ffi-v0.92.10 (2026-12-22) | Dual `LICENSE-MIT` + `LICENSE-APACHE` (SPDX shows NOASSERTION — dual-license misread) | Big-tech-led consortium (Adobe / Content Authenticity Initiative; C2PA spec) | 🌍 🧪 🟢 🏠 (pre-1.0 API churn; ⭐ defensible) | ✅ |
| [SHAP](https://github.com/shap/shap) | `05644a1ad8d9` 2027-01-01 | 2016-11 | no | v0.55.0 (2027-01-01) | MIT, single LICENSE | Community (individual-origin, multi-maintainer org) | 🌍 ⭐ 🟢 🏠 (de-facto standard; violates REPORT rule 4 "≥1.0" only) | ✅ |
| [Fairlearn](https://github.com/fairlearn/fairlearn) | `8e47c53c6e08` 2026-12-23 | 2018-05 | no | v0.16.0 (2026-12-21) | MIT (©Microsoft and Fairlearn contributors) | Community-governed (Microsoft-origin) | 🌍 🧪 🟢 🏠 | ✅ |
| [InterpretML](https://github.com/interpretml/interpret) | `973ce933b16a` 2026-12-07 | 2019-05 | no | v0.7.8 (2026-03-17) | MIT | Community (Microsoft Research-origin) | 🌍 🧪 🟢 🏠 | optional |
| [Evidently](https://github.com/evidentlyai/evidently) | `34771fe41c08` **2026-09-10 (114 d)** | 2020-11 | no | v0.7.23 (2026-09-11) | Apache-2.0 (Evidently Cloud separate SaaS) | Open-core startup | 🌍 👀 🟢 🏠 (commit gap >90 d) | ❌ for now (re-check) |
| [NannyML](https://github.com/NannyML/nannyml) | `4c86ee350dc5` **2025-07-12 (~540 d)** | 2022-01 | no | v0.13.1 (2025-07-12) | Apache-2.0 | Startup | — | ❌ (dormant) |
| [AIF360](https://github.com/Trusted-AI/AIF360) | `34877916b789` **2026-06-12 (~200 d)** | 2018-08 | no | v0.6.1 (2024-04-08) | Apache-2.0 | LF AI & Data (IBM-origin) | — | ❌ (low activity; sunset note at most) |
| [ClearML](https://github.com/clearml/clearml) + [clearml-server](https://github.com/clearml/clearml-server) (`allegroai/*` → `clearml/*`) | SDK `84504c3463a9` 2026-12-15; server `0e77b1408f9a` 2026-12-31 | 2019-06 | no | SDK v2.4.2 / server v2.4.0 | SDK Apache-2.0 **but server = SSPL v1** (SPDX NOASSERTION) | Open-core startup (ClearML Inc.) | 🌍 🧪 🔴 🏠 (self-hosted registry needs SSPL server) | ❌ / footnote |
| [Unity Catalog OSS](https://github.com/unitycatalog/unitycatalog) | `b97149657955` 2026-12-30 | 2024-06 | no | v0.8.0 (2026-12-10) | Apache-2.0 | LF AI & Data (Databricks-origin) | 🌍 🧪 🟢 🏠 (as today) | ↪ §21 (README:995) — cross-ref for model/function registry |
| [OpenMetadata](https://github.com/open-metadata/OpenMetadata) | `af01a755dffa` 2027-01-02 | 2021-08 | no | 2.1.2 (2026-12-16) | Root Apache-2.0; `ingestion/`, `openmetadata-ui/`, `openmetadata-mcp/` Collate Community License (REPORT §2.1) | Open-core startup (Collate) | 🌍 ⭐ 🟡 🏠 | ↪ §21 (README:1059) — cross-ref ML-model entities; fix tag to 🟡 |
| [DataHub](https://github.com/datahub-project/datahub) | `97a442de64b2` 2027-01-01 | 2015-11 | no | v1.10.0 (2026-12-11) | Apache-2.0 | Open-core startup (Acryl/DataHub) + LinkedIn origin | ↪ | ↪ §21 (README:1060) |
| [VerifyWise](https://github.com/verifywise-ai/verifywise) | `cd1be93c2dda` 2027-01-02 | 2024-08 | no | v2.9.0 (2026-12-28) | **VerifyWise Community & Evaluation License (VCEL) 1.2** — "source-available, not OSI"; any organizational use beyond time-limited evaluation needs written authorization | Startup | — | ❌ (fails OSS criterion; untagged note only) |
| [Credo AI Lens](https://github.com/credo-ai/credoai_lens) | `b86a9db6f9f1` 2024-06-13 | 2021-12 | **yes** | v1.1.8 (2023) | Apache-2.0 | Startup | — | ❌ archived |
| [Model Card Toolkit](https://github.com/tensorflow/model-card-toolkit) | `74d7e6d8d316` 2023-07-26 | 2020-07 | **yes** | v2.0.0 (2023) | Apache-2.0 | Google | — | ❌ archived |
| [CycloneDX specification](https://github.com/CycloneDX/specification) (ML-BOM) | `52dc6af1178c` 2026-12-10 | 2017-05 | no | 1.7.2 (2026-09-17) | Apache-2.0 | OWASP / Ecma TC54 standard | untagged | 🔗 standard |
| [SPDX 3 model](https://github.com/spdx/spdx-3-model) (AI & Dataset profiles) | `b94961fe4027` 2026-12-28 | 2021-10 | no | 3.0.1 (2024-12-12) | Community Specification License 1.0 | Linux Foundation (SPDX) | untagged | 🔗 standard |
| [ModelPack model-spec](https://github.com/modelpack/model-spec) | `e42fb6463e16` 2026-12-17 | 2024-08 | no | none | Apache-2.0 | CNCF sandbox | untagged | 🔗 standard (pair with KitOps) |
| [FINOS AI Governance Framework](https://github.com/finos/ai-governance-framework) | `55234c4c9f43` 2026-12-02 | 2025-04 | no | none | CC-BY-4.0 | Foundation (FINOS/LF) | untagged | 🔗 framework/reference |
| [Backstage](https://github.com/backstage/backstage) | `96507c646fa1` 2027-01-01 | 2020-01 | no | v1.58.1 (2027-01-01) | Apache-2.0 | CNCF (Spotify-origin) | — | ❌ generic dev portal; not AI-specific |
| [Giskard OSS](https://github.com/Giskard-AI/giskard-oss) | `175b15fb75f8` 2026-12-28 | 2022-03 | no | giskard-scan/v1.1.0 | Apache-2.0 | Startup | — | ↪ already §12 (README:636) |

Searched `gh search repos "AI governance"` (top 15 by stars): apart from VerifyWise (source-available) and FINOS framework (CC-BY docs), results were MCP gateways (obot), personal repos, no-license repos (hounddog) or awesome-lists — **no OSI-licensed, maintained "AI system register" product with production evidence found**. Recommend a one-line untagged note saying so, pointing to MLflow/Kubeflow Hub registries + OpenMetadata/DataHub ML-model entities + CycloneDX ML-BOM as the assemble-your-own inventory path.

### Recommended §11 group (ready to paste)

```markdown
**AI inventory, model registry & lifecycle**

- **[MLflow](https://github.com/mlflow/mlflow)** (`mlflow`) 🌍 ⭐ 🟢 🏠 — Linux Foundation model registry, experiment tracking, prompt registry and GenAI tracing (`v3.19`); the default system of record for which model/prompt version is in production.
- **[DVC](https://github.com/treeverse/dvc)** (`treeverse`, ex-`iterative`) 🌍 ⭐ 🟢 🏠 — Git-native versioning of datasets, models and pipelines (`3.68`); gives auditors a reproducible data→model lineage without a server. Now stewarded by lakeFS/Treeverse.
- **[SHAP](https://github.com/shap/shap)** (`shap`) 🌍 ⭐ 🟢 🏠 — De-facto standard for per-prediction feature attribution on tabular/tree/deep models; the explainability evidence behind credit, risk and clinical model reviews.
- **[Kubeflow Hub](https://github.com/kubeflow/hub)** (`kubeflow`, ex-`model-registry`) 🌍 🧪 🟢 🏠 — Kubernetes-native model registry + federated model catalog (`v0.3`, alpha, Red Hat-driven); fits OpenShift AI / Kubeflow shops needing a cluster-side inventory.
- **[ZenML](https://github.com/zenml-io/zenml)** (`zenml-io`) 🌍 🧪 🟢 🏠 — Apache-2.0 MLOps/LLMOps pipeline framework with artifact and model-version tracking across stacks (`0.100`, pre-1.0); ZenML Pro control plane is a separate commercial SaaS.
- **[KitOps](https://github.com/kitops-ml/kitops)** (`kitops-ml`, ex-`jozu-ai`) 🌍 🧪 🟢 🏠 — CNCF sandbox tool packaging models, datasets, prompts and code as signed OCI ModelKits (ModelPack spec) in your existing registry — an air-gap-friendly AI artifact inventory.
- **[Fairlearn](https://github.com/fairlearn/fairlearn)** (`fairlearn`) 🌍 🧪 🟢 🏠 — Community-governed fairness assessment and mitigation library (`v0.16`); produces group-disparity metrics for model-risk and AI-act impact assessments.
- **[c2pa-rs](https://github.com/contentauth/c2pa-rs)** (`contentauth`) 🌍 🧪 🟢 🏠 — Content Authenticity Initiative's MIT/Apache Rust SDK for signing and verifying C2PA provenance manifests on AI-generated images, video and documents (pre-1.0 API).

> Standards & references (untagged): [CycloneDX ML-BOM](https://github.com/CycloneDX/specification) · [SPDX 3.0 AI/Dataset profiles](https://github.com/spdx/spdx-3-model) · [CNCF ModelPack](https://github.com/modelpack/model-spec) · [FINOS AI Governance Framework](https://github.com/finos/ai-governance-framework). Cross-refs: Unity Catalog OSS, OpenMetadata (🟡, Collate Community License dirs) and DataHub in §21. Not tagged: VerifyWise (VCEL source-available; org use needs written license), ClearML server (SSPL), Evidently (no commits since 2026-09-10), NannyML/AIF360 (dormant), Credo AI Lens & Model Card Toolkit (archived).
```

## Part B — Starter Stack steward / ops burden / commercial support

Ops burden: **low** = library/CLI/single binary; **med** = a few stateful services; **high** = distributed cluster or hardware-coupled stack.

| Component (repo) | HEAD SHA @ date · release | Steward type | Ops burden | Commercial support (evidence) |
|---|---|---|---|---|
| Qwen (HF weights; Alibaba Qwen team) | HF model card (README) | Big-tech (Alibaba) | med — GPU serving via vLLM; size-dependent | Alibaba Cloud Model Studio / Bailian managed API (vendor); any vLLM vendor for self-host |
| DeepSeek V4.1-Flash (HF weights) | HF model card | AI-lab startup (DeepSeek) | med — large MoE needs multi-GPU | DeepSeek API platform (api-docs.deepseek.com); third-party clouds host it; no on-prem vendor support |
| Gemma 4 ([google-deepmind/gemma](https://github.com/google-deepmind/gemma)) | `5249d3f75a80` 2026-12-21 · v4.0.1 | Big-tech (Google) | low–med — small dense variants fit single GPU | Google Vertex AI / Gemini API (cloud managed); no on-prem SLA |
| [vLLM](https://github.com/vllm-project/vllm) | `1833ee21ebe5` 2027-01-02 · v0.36.0 | Foundation (PyTorch Foundation/LF; vllm.ai lists Inferact as sponsor) | med — fast release cadence, CUDA/driver pinning | Red Hat AI Inference Server; Inferact; all major GPU clouds (vllm.ai sponsor list: AMD, AWS, Google Cloud, IBM, NVIDIA, Red Hat …) |
| [vllm-ascend](https://github.com/vllm-project/vllm-ascend) | `e57cdf252a38` 2027-01-02 · v0.34.0 | Foundation project, Huawei-driven | high — CANN/driver/version lock-step with vLLM | Huawei (Ascend / Huawei Cloud); no independent third-party |
| [Ray Serve](https://github.com/ray-project/ray) | `da026405f082` 2026-12-31 · ray-2.61.0 | Startup-originated (Anyscale); foundation donation not re-verified this pass | high — cluster lifecycle, KubeRay, autoscaler tuning | **Anyscale** managed platform + expert support (ray.io: "Anyscale is a fully managed AI platform for Ray"); cloud marketplaces |
| [llm-d](https://github.com/llm-d/llm-d) | `d0a0eb7c9ef2` 2026-12-30 · v1.1.0 | Foundation (CNCF sandbox; "a Series of LF Projects" — llm-d.ai) | high — K8s + Gateway API inference extension + disaggregated prefill/decode | Red Hat OpenShift AI (founding contributor; not re-fetched); otherwise community |
| [LiteLLM](https://github.com/BerriAI/litellm) | `4f527c945306` 2027-01-02 · v1.116.0 | Open-core startup (BerriAI); MIT core + `enterprise/` | low–med — proxy + Postgres + Redis | **BerriAI LiteLLM Enterprise**: self-hosted/air-gapped, SSO/SCIM, 24/7 SLA support (litellm.ai/enterprise) |
| [Higress](https://github.com/higress-group/higress) | `d5e90ca2d288` 2026-12-29 · v2.2.8 | Foundation (CNCF sandbox, "vendor-neutral CNCF project"), Alibaba-origin | med — Envoy/Istio-based control+data plane | **Alibaba Cloud AI Gateway** (serverless from ¥0; Enterprise 99.95% SLA — higress.ai) |
| **Agent Router** ([theagentrouter/agent-router](https://github.com/theagentrouter/agent-router), ex-`envoyproxy/ai-gateway`; old URL redirects) | `2d119fbc1478` 2026-12-29 · v1.3.0 | Foundation — **Agentic AI Foundation (AAIF), a Linux Foundation project** ([aaif.io](https://aaif.io)); site: "Formerly Envoy AI Gateway — now an Agentic AI Foundation project. Same code, same maintainers"; © "Agent Router a Series of LF Projects, LLC" ([theagentrouter.ai](https://theagentrouter.ai/)) | med–high — requires Envoy Gateway on K8s | **Tetrate** hosted service ("Try it as a service, hosted by Tetrate"); **Nutanix Agent Gateway** self-hosted product built on it (theagentrouter.ai) |
| [LangGraph](https://github.com/langchain-ai/langgraph) | `b6a2199f0176` 2027-01-01 | Startup (LangChain Inc.) | low as library; med with Agent Server (Postgres/Redis) | **LangSmith Deployment**: Cloud (AWS/Azure/GCP), BYOC, self-hosted (docs.langchain.com/langsmith/deployment) |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | `ad780750a9ef` 2026-12-31 · python-1.29.0 | Big-tech (Microsoft) | low — SDK | Microsoft support via Azure AI Foundry / Foundry Agent Service (learn.microsoft.com lists production support level) |
| [Bisheng](https://github.com/dataelement/bisheng) | `db54672d16e8` 2026-12-28 · v3.1.3 | Startup (DataElem 数据项素) | high — many services (MySQL, Redis, vector DB, ES, object store, GPU parsing) | DataElem enterprise/private-deployment edition (bisheng.ai "企业级开源AgentOps") |
| [Dify](https://github.com/langgenius/dify) | `fb80c51c13c9` 2026-12-31 · 1.21.1 | Startup (LangGenius) | med — ~10 containers (API, worker, web, Postgres, Redis, vector DB, sandbox) | **Dify Cloud** + **Dify Enterprise** private deployment (dify.ai/enterprise) |
| [RAGFlow](https://github.com/infiniflow/ragflow) | `e16e0b6f7a40` 2027-01-01 · v1.1.0 | Startup (InfiniFlow Inc.) | med–high — ES/Infinity, MySQL, MinIO-compatible store, Redis, GPU for DeepDoc | InfiniFlow cloud plans + **Enterprise BYOC / on-prem, custom SLA** (ragflow.io) |
| [Milvus](https://github.com/milvus-io/milvus) | `6d04ca556d65` 2027-01-02 · v3.0.8 | Foundation (LF AI & Data), Zilliz-led | high distributed (etcd, object store, WAL/queue); low for Lite/standalone | **Zilliz Cloud** fully managed (zilliz.com: "Zilliz is the company behind Milvus") |
| [BGE / FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) | `897baa67c0ff` 2026-10-27 · v1.4.2 (2026-08-24) | Research institute (BAAI) | low — embedding model behind TEI/vLLM | None from BAAI; served by cloud model platforms (third-party) |
| [MinerU](https://github.com/opendatalab/MinerU) | `60228aa09f6c` 2026-12-30 · mineru-4.5.8 | Research institute (Shanghai AI Lab / OpenDataLab; grew out of InternLM) | med — GPU + model weights + VLM backend | OpenDataLab official hosted app/API (mineru.net); commercial terms above MinerU LICENSE thresholds |
| [Docling](https://github.com/docling-project/docling) | `1cc07d76297d` 2027-01-01 · v2.159.2 | Foundation (LF AI & Data), IBM Research origin | low–med — Python lib; optional GPU | Red Hat / IBM (bundled in RHEL AI / OpenShift AI — not re-fetched); otherwise community |
| [PostgreSQL](https://github.com/postgres/postgres) | `8a892d6cbd1e` 2026-12-30 · PG 19 (2026-11-19) | Community (PGDG) | med — HA, backups, upgrades | "Commercial support is available from many different companies" (postgresql.org/support/professional_support): EDB, etc.; all cloud managed services |
| [DuckDB](https://github.com/duckdb/duckdb) | `cab8beba7750` 2026-12-31 · v2.0.1 | Foundation (Stichting DuckDB Foundation holds IP) + **DuckLabs joined AWS (Sept 2026)**; "projects to remain open source" | low — embedded | **AWS** (DuckDB in Amazon Athena; DuckDB Scales) per duckdblabs.com/duckdb.org news; MotherDuck (third-party cloud) |
| [StarRocks](https://github.com/StarRocks/starrocks) | `cb2cd527bfbe` 2027-01-02 · 4.2.1 | Foundation (Linux Foundation project) with vendor lead | med–high — FE/BE/CN cluster | **PhoenixAI** ("original creator of StarRocks"; celerdata.com now 301→phoenixdata.ai); Alibaba Cloud EMR StarRocks (third-party cloud) |
| [Apache Iceberg](https://github.com/apache/iceberg) | `f7ea01160a74` 2026-12-30 · 1.12.0 | Foundation (ASF) | med — catalog service + compaction/snapshot maintenance | Many vendors (iceberg.apache.org/vendors): Alibaba Cloud, AWS, CelerData/PhoenixAI, ClickHouse, Cloudera, Confluent, Databricks, Dremio, Snowflake … |
| [SeaweedFS](https://github.com/seaweedfs/seaweedfs) | `ac9a39517b13` 2027-01-02 · 4.60 | Individual-led (Chris Lu) + company | med — master/volume/filer topology | **SeaweedFS Enterprise** (seaweedfs.com; free for dev/test under 25 TB) |
| [Langfuse](https://github.com/langfuse/langfuse) | `e83606d00a3a` 2026-12-31 · v4.108.0 | **Big-tech-owned open-core: "Langfuse joins ClickHouse"**; LICENSE "© 2023-2026 ClickHouse, Inc."; MIT core + `ee/` | med — web/worker + Postgres + ClickHouse + Redis + S3 | Langfuse Cloud + self-hosted Enterprise (langfuse.com/pricing-self-host) |
| [promptfoo](https://github.com/promptfoo/promptfoo) | `fd76c93d49ac` 2027-01-02 · 0.128.0 | **Big-tech-owned: "Promptfoo is part of OpenAI"** (joined 2026); repo MIT | low — CLI / local | Promptfoo Enterprise plan (promptfoo.dev/pricing); hosted access for OpenAI enterprise API customers. ⚠️ Vendor-neutrality risk for a red-team tool now owned by a model vendor |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | `2d427deaf1c4` 2026-12-30 · v0.25.0 | Big-tech (NVIDIA) | low–med — Python service; LLM-call latency | NVIDIA AI Enterprise support (docs.nvidia.com enterprise support guide) |
| [Trivy](https://github.com/aquasecurity/trivy) | `acbef9ad6efb` 2026-12-30 · v0.77.0 | Vendor-led (Aqua Security) | low — single binary; offline DB mirroring for air-gap | **Aqua Security** commercial platform (trivy.dev / aquasec.com) |
| [garak](https://github.com/NVIDIA/garak) | `50a9171fc39d` 2026-12-30 · v0.18.0 | Big-tech (NVIDIA) | low — CLI | No SKU; garak.ai: GitHub issues + NVIDIA contact email; "many companies have built products on garak" |
| [PyRIT](https://github.com/microsoft/PyRIT) | `97c2bc8d3af2` 2027-01-01 · v1.3.0 | Big-tech (Microsoft) | low — Python lib | Embedded in **Microsoft Foundry AI Red Teaming Agent** (learn.microsoft.com) |
| [nono](https://github.com/nolabs-ai/nono) | `d51bd46bab3f` 2026-12-21 · v0.84.0 | Startup (nolabs; "created by the team behind Sigstore") — **repo created 2026-01-31 (<18 months)** | low — local sandbox CLI | "nolabs Enterprise" offering linked from nono.sh (details not published) |
| [MindSpore](https://github.com/mindspore-ai/mindspore) / CANN | `c8210a9c4404` 2026-12-29 (GitHub mirror; primary on Gitee) | Big-tech (Huawei) | high — Ascend driver/CANN/firmware coupling | **Huawei Cloud ModelArts** + OpenI 启智 platform (mindspore.cn) |
| [Open WebUI](https://github.com/open-webui/open-webui) | `8f8ff29b4c6e` 2026-12-19 · v0.14.3 | Startup (Open WebUI Inc.); custom Open WebUI License (branding clause) | low–med — single container + DB | **Enterprise License** required for white-label/rebrand & enterprise features; Support & SLAs (docs.openwebui.com/enterprise) |
| [LibreChat](https://github.com/LibreChat-AI/LibreChat) — `danny-avila/LibreChat` **moved to `LibreChat-AI`** | `1587bdc6226d` 2026-12-29 (no GH releases) | **"LibreChat is joining ClickHouse"** (librechat.ai); MIT | med — MongoDB, Meilisearch, RAG API, vector DB | ClickHouse (post-acquisition, terms TBD); community |

### Starter-Stack drift flagged by this pass

1. **Gateway row** still says "Envoy AI Gateway"/`envoyproxy` → should read **Agent Router (AAIF / LF project, ex-Envoy AI Gateway)**; link `theagentrouter/agent-router`.
2. **Ownership consolidation in the Govern lane:** Langfuse (ClickHouse) and promptfoo (OpenAI) are now both owned by larger vendors; LibreChat is joining ClickHouse. Worth a one-line concentration/exit note in the Govern row and an exit trigger in adoption cards.
3. **DuckDB**: DuckLabs → AWS (Sept 2026); Foundation still holds IP. **StarRocks vendor** now branded PhoenixAI (CelerData domain redirects).
4. **Renamed repos** to update (audit.py won't catch): `iterative/dvc`→`treeverse/dvc`, `kubeflow/model-registry`→`kubeflow/hub`, `jozu-ai/kitops`→`kitops-ml/kitops`, `danny-avila/LibreChat`→`LibreChat-AI/LibreChat`, `allegroai/clearml`→`clearml/clearml`.
5. **nono** is <18 months old — cannot be ⭐ under REPORT §3.3 rule 3; check its README tag.

### Evidence URLs
- Agent Router / AAIF: https://theagentrouter.ai/ · https://aaif.io · https://github.com/theagentrouter/agent-router
- MLflow LF: https://mlflow.org · Kubeflow Hub README (Alpha, Red Hat pledge): https://github.com/kubeflow/hub
- KitOps CNCF: https://github.com/kitops-ml/kitops · ModelPack: https://github.com/modelpack/model-spec
- VerifyWise VCEL: https://github.com/verifywise-ai/verifywise/blob/develop/LICENSE.md · ClearML server SSPL: https://github.com/clearml/clearml-server/blob/master/LICENSE
- llm-d CNCF sandbox: https://llm-d.ai · Higress CNCF + Alibaba Cloud AI Gateway: https://higress.ai/en/
- LiteLLM Enterprise: https://www.litellm.ai/enterprise · Ray/Anyscale: https://www.ray.io
- LangSmith Deployment: https://docs.langchain.com/langsmith/deployment · Dify Enterprise: https://dify.ai/enterprise · RAGFlow: https://ragflow.io
- Zilliz: https://zilliz.com/what-is-milvus · Docling LF AI & Data: https://docling-project.github.io/docling/ · MinerU: https://opendatalab.github.io/MinerU/
- DuckLabs→AWS: https://duckdblabs.com · https://duckdb.org/news/ · PhoenixAI: https://www.phoenixdata.ai · Iceberg vendors: https://iceberg.apache.org/vendors/
- SeaweedFS Enterprise: https://seaweedfs.com · Langfuse/ClickHouse: https://langfuse.com/pricing-self-host · promptfoo/OpenAI: https://www.promptfoo.dev · https://www.promptfoo.dev/pricing/
- NeMo Guardrails: https://docs.nvidia.com/nemo/guardrails/latest/index.html · garak: https://garak.ai · PyRIT in Foundry: https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/ai-red-teaming-agent
- nono: https://nono.sh · MindSpore/ModelArts: https://www.mindspore.cn · Open WebUI Enterprise: https://docs.openwebui.com/enterprise/ · LibreChat/ClickHouse: https://www.librechat.ai
- PostgreSQL professional support: https://www.postgresql.org/support/professional_support/

Not re-fetched this pass (general knowledge, verify before publishing): Red Hat offerings for vLLM/llm-d/Docling, Ray's foundation status, StarRocks LF status, Alibaba Cloud EMR StarRocks, MotherDuck.
