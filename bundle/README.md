# 🔒 The Air-gap Bundle — a self-carried Skill + MCP + Agent starter kit

> 企业自带的「局域网可落地」起步库：Skill 包、MCP 清单、Agent 定义与一套离线参考栈。
> A **stage-once, run-with-zero-egress** starter library a CAIO can copy behind the firewall.

This directory is the concrete companion to [§16 · Private / Xinchuang / Edge Deployment](../README.md#16--private--xinchuang--edge-deployment) (specifically [The Air-gap Bundle](../README.md#-the-air-gap-bundle--what-to-self-carry-behind-the-firewall-lan-ready)) in the list. The list tells you *which* OSS to pull; this kit gives you **real files to adapt** so an internal team is not starting from a blank page.

Everything here is **vendor-neutral and LAN-safe**: no template makes an external network call at runtime. Adapt the placeholders (`kb.internal`, `gw.internal`, …) to your own intranet hosts.

> **Relationship to the Reference Starter Stack:** `/bundle` is a **single-node air-gap pilot skeleton** (`Ollama + pgvector + ContextForge + Open WebUI`) meant to validate zero-egress staging and [`stage_gate.py`](scripts/stage_gate.py). For multi-team production, graduate to the [Reference Starter Stack](../README.md#reference-starter-stack) (`vLLM + Milvus/RAGFlow + Higress + Langfuse`) and pass both `stage_gate.py --mode production` and the business stage gate in [Playbook Card 15](../docs/adoption-cards/15-roadmap-and-stage-gates.md).

## What's inside

| Path | What it is | Covers |
| --- | --- | --- |
| [`skills/`](skills/) | Three production-shaped `SKILL.md` packages (Agent Skills format) | Skill registry & governance |
| [`mcp/`](mcp/) | An internal, gatewayed MCP server manifest + run/audit notes | MCP gateway & audit |
| [`agents/`](agents/) | Two agent definitions wired to the skills + internal MCP | Self-hosted agent platform |
| [`stack/`](stack/) | An offline reference `docker-compose` (model + RAG + gateway + UI) | Offline model + RAG base |
| [`scripts/stage_gate.py`](scripts/stage_gate.py) | Stdlib-only offline staging gate (`skeleton` and `production` modes) | Pre-transfer & pre-run admission checks |

Each maps to one of the four capability areas a CAIO needs to self-host behind a LAN. Publish the `skills/` packages into a self-hosted registry ([SkillHub](https://github.com/iflytek/skillhub)) and route the `mcp/` servers through an on-prem gateway ([MCP Gateway](https://github.com/microsoft/mcp-gateway) / [ContextForge](https://github.com/IBM/mcp-context-forge)).

## The doctrine — stage once, run with zero egress

Air-gap is not "no internet ever" — it is "**no internet at runtime**". The whole bundle assumes two phases:

1. **Stage (on a connected host).** Pull container images, model weights, embedding/rerank models, and skill packages. Mirror them into your internal registry / artifact store. Pin every `@sha256` digest. Save the **exact weight `LICENSE`** file beside each model checkpoint, prefer **`safetensors`** weights over `pickle` files, record a `SHA256SUMS` manifest (`sha256sum` over every staged file), and verify signatures with [cosign](https://github.com/sigstore/cosign) where upstream publishes them (`cosign verify --key <pubkey> registry/...@sha256:...`).
2. **Gate & transfer (before crossing the boundary).** Run `python3 scripts/stage_gate.py` (skeleton policy) from this directory, then `python3 scripts/stage_gate.py --mode production --artifacts /path/to/staged-artifacts` after replacing compose tags with digests and writing `SHA256SUMS` + staging `LICENSE` files in the artifact folder. The gate fails on unpinned images in production mode, non-placeholder secrets, external MCP endpoints without explicit allowlist, pickle files (unless explicitly overridden for forensic review), missing SHA-256 manifests/mismatches, and missing LICENSE files. It can also check cosign signatures offline with `--cosign [--cosign-key <pubkey>]` when a staged `cosign` binary and local trust policy are available.
3. **Run (on the LAN).** Move approved artifacts across approved media, then run with **outbound egress denied** at the network policy. Nothing in this kit needs to phone home.

## Hardening checklist — before you trust it on a real network

- [ ] **Egress-deny by default.** Network policy blocks outbound; allow internal hosts only.
- [ ] **Telemetry off.** Set `ANONYMIZED_TELEMETRY=false` and `DO_NOT_TRACK=1` (Open WebUI / AnythingLLM / Langflow all ship telemetry on-by-default with an opt-out).
- [ ] **MCP behind a gateway.** No agent talks to an MCP server directly — route through the gateway for auth, RBAC and an audit trail.
- [ ] **Fail closed on the redaction gate.** If [`pii-redaction-gate`](skills/pii-redaction-gate/SKILL.md)'s service is down, block the call — never send raw PII/PHI to a model or a log.
- [ ] **Secrets via env / secret-manager.** Never hardcode keys in these files; the placeholders use `${VAR}` for exactly this reason.
- [ ] **License & SBOM review.** Confirm each referenced tool's license against your policy. ⚠️ **Open WebUI** ships a *custom* license (BSD-3 + a branding clause that restricts white-labeling above 50 users) — legal review before rebranding.
- [ ] **Pin digests.** Replace every `:latest` / version tag with an immutable digest captured at staging (enforced by `stage_gate.py --mode production`).
- [ ] **Model weights in `safetensors` + hash manifest + license.** Reject untrusted `pickle` (`*.pkl`) checkpoints — loading or converting them can run arbitrary code. Never pass `--trust-remote-code` for unreviewed model repos on production serving nodes. Read the weight LICENSE of the exact checkpoint (§01: custom GLM-5.4 / Kimi K3 / MiniMax community terms differ from MIT/Apache).
- [ ] **Scan skills & MCP offline before admission.** Scan staged `SKILL.md` packages with [SkillSpector](https://github.com/NVIDIA/SkillSpector) and MCP configs with Cisco's [MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) in offline static/YARA mode — disable external API/VirusTotal/cloud-token modes inside the air gap. Remember scanners alone can be bypassed (§12 OWASP Agentic Skills Top 10): only stage from your internal allowlisted mirror with pinned hashes.

## License

These template files are released under **CC BY 4.0** (same as the [repo](../LICENSE)) — copy, adapt and ship them internally. Each *referenced* tool keeps its own upstream license; see the tags in the [main list](../README.md). Tags are decision aids, not legal advice — your legal/security review is final.
