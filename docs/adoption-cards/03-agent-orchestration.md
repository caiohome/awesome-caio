# Adoption card 03: Agent orchestration & runtime containment

List sections: [§08 Agents](../../README.md#08--orchestration-frameworks--agents), [§12 Runtime security](../../README.md#12--security-red-teaming--aiagent-defense)

## Decision record · 决策记录

- **Status:** Production for controlled workflows; pilot for long-horizon autonomous loops
- **Accountable owner (role):** Application AI platform lead + CISO agent-security owner
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **Code-first orchestration:** [LangGraph](https://github.com/langchain-ai/langgraph) (MIT) and/or [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) (`1.0` GA API contract with LTS commitment — pin package minor versions because `1.2x` releases ship frequently). Pure Apache-2.0 low-code option: [Bisheng](https://github.com/dataelement/bisheng) or [Dify](https://github.com/langgenius/dify) (verify `LICENSE` inside exact Dify release tag).
- **Execution substrate:** [agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) on Kubernetes (`v1.0.x` line) for isolated stateful sandboxes; [nono](https://github.com/nolabs-ai/nono) on developer/CLI workstations.

## Data & license boundary · 数据与许可边界

- AutoGen is archived (Nov 2026) — any remaining AutoGen code is frozen legacy on an explicit migration plan to Microsoft Agent Framework, never a new project.
- Low-code tools that can be exported as APIs (Dify/Langflow) must disable default telemetry in air-gap (`DO_NOT_TRACK=1`) and sit behind the §06 gateway — never connect end-users directly to unauthenticated flow endpoints.
- Agent service accounts get least-privilege scopes (read-only by default; write actions require policy engine approval and human confirmation for irreversible steps).

## Exit triggers · 退出触发条件

- Framework repo archived, enters maintenance-only mode, or core checkpoint/HITL/security features move into closed enterprise packages.
- Red-team eval (garak/PyRIT in CI) shows critical tool-abuse or prompt-injection escape without a compensating sandbox control.
- Dify or low-code `LICENSE` in our pinned tag differs from the standard Apache-2.0 text we reviewed.

## Warm fallback & rollback · 热备与回退方案

- **Workflows in code, not vendor DB state:** keep graph/workflow definitions versioned in Git (LangGraph graphs or MAF YAML workflows) so migrating runtime does not require exporting opaque SaaS state.
- **Runtime fallback:** fail closed to a deterministic DAG path (Pydantic AI typed pipeline or plain Airflow/Prefect task) when agent loop budget/confidence thresholds are exceeded.
