# Adoption card 07: Open business systems of record (ERP/CRM/BPM/CAD/office)

List sections: [§24 ERP, CRM & Enterprise Management](../../README.md#24--erp-crm--enterprise-management-systems), [§25 Office, Collaboration, Workflow & IT Operations](../../README.md#25--office-collaboration-workflow--it-operations), [§23 Industrial CAD & Factory Systems](../../README.md#23--industrial-design-cad-cae--factory-systems), [§22 3D & Creative Production](../../README.md#22--3d-media--creative-production)

## Decision record · 决策记录

- **Status:** Pattern baseline for building AI department workflows on open systems of record (§20 agent layer sits on top, via APIs/MCP)
- **Accountable owner (role):** Business process DRI (Finance/HR/Sales/Engineering) + CIO/CAIO platform owner + legal license reviewer
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **Transactional & record cores:** pick per function and lock non-prerelease release branches:
  - ERP: [Odoo Community](https://github.com/odoo/odoo) (LGPL-3 core — inventory of installed addons separates LGPL CE from proprietary EE), [ERPNext](https://github.com/frappe/erpnext) (GPL-3), or pure-Apache [Apache OFBiz](https://github.com/apache/ofbiz-framework) when embedding in proprietary products.
  - CRM: [Krayin](https://github.com/krayin/laravel-crm) (MIT, permissive customization) or [EspoCRM](https://github.com/espocrm/espocrm) (AGPL-3 internal) / [Twenty](https://github.com/twentyhq/twenty) (pilot, AGPL + `@license Enterprise` files).
  - Deterministic approvals: [Flowable](https://github.com/flowable/flowable-engine) or [Activiti](https://github.com/Activiti/Activiti) (pure Apache-2.0 BPMN) — **do not start new workflows on archived Camunda 7 CE**, and treat [Camunda 8](https://github.com/camunda/camunda) as Camunda License 1.0 non-OSI unless Apache-listed components only.
  - Creative & engineering tools: [Blender](https://github.com/blender/blender) (GPL software, output models/renders not GPL-bound) + Python `bpy`; parametric CAD via [CadQuery](https://github.com/CadQuery/cadquery) / [build123d](https://github.com/build123d/build123d) (Apache-2.0). [CADCraft](https://github.com/storytold/cadcraft) only in scoped `🧪` pilots with non-master DXF files (upstream early development; unsupported entities dropped on save).

## Data & license boundary · 数据与许可边界

- **Internal use vs external SaaS / redistribution:** GPL/LGPL/AGPL ERP, BPM or office software used internally by employees carries no per-seat license fee. Legal sign-off required before: exposing a modified AGPL instance to external customers as a service, redistributing modified binaries to customers, or white-labeling (note OnlyOffice trademark terms and NocoBase branding/no-competing-extensions conditions).
- **Known paid-production / restricted terms — never deploy assuming "free OSS":**
  - [AFFiNE](https://github.com/toeverything/AFFiNE): `packages/backend` self-hosted production requires a paid AFFiNE EE subscription per its server `LICENSE`.
  - [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF): `engine/` requires a valid paid Stirling PDF User License for production (outside paths are MIT).
  - [ThingsBoard](https://github.com/thingsboard/thingsboard): 4.4.0+ is BSL; free commercial production capped at ≤100 devices and ≤1 server with license key and UI branding (paid for real plant scale).
  - [Akaunting](https://github.com/Akaunting/akaunting): BSL free production limited to ≤2 users/small-company scope — excluded from department picks.
  - [Invoice Ninja](https://github.com/invoiceninja/invoiceninja), [Camunda](https://github.com/camunda/camunda): ELv2 / Camunda License 1.0 (`🟡` non-OSI conditional) — internal use review, no competing hosted resale.
- **Clean-room / reverse-engineering scope:** [Craft Anything](https://github.com/storytold/craft-anything) is only for studying your own software or permissively licensed targets after legal review of EULA/reverse-engineering, patent, copyright and trademark constraints.

## Exit triggers · 退出触发条件

- A previously permissive component switches `main` or new releases to BSL/Sustainable Use/paid production engine licensing (the ThingsBoard 4.4 / Camunda 8 / Stirling-PDF pattern) — freeze upgrades and trigger migration evaluation.
- Open-source community branch is archived or EOL-declared (the Camunda 7 CE and MinIO pattern) — cut off internet-facing access and start time-boxed migration.
- Country statutory accounting/payroll localization fails compliance audit in §24 ERP / HRMS — keep statutory ledger/payroll in certified system and restrict AI/open app to operational pre-processing.
- Agent tool boundary failure: any autonomous posting of journal entries, issuing refunds/payments, approving purchase orders, or overwriting master CAD/BOM files without human approval — immediately revoke agent write scope and roll back to draft-only mode.

## Warm fallback & rollback · 热备与回退方案

- **Agent ↔ record isolation:** §08 agents never write directly to production database tables — all writes go through the business system's REST/JSON-RPC/MCP API with service-account scopes (`read` by default, `draft-write` for agent-created documents, `post/approve` reserved for human-authorized roles or workflow engine transitions). Revoking agent credentials cannot corrupt ledger integrity.
- **ERP/CRM switch path:** maintain export to open standard formats (CSV/JSON journal lines, invoices, BOMs in STEP/PDF/DXF for engineering) and versioned ETL mappings in §21 SeaTunnel / Airflow — quarterly restore test into a clean backup instance proves exit readiness.
- **CAD / document round-trip safety:** CADCraft/early Craft tools write only to `/out` sandbox folders (`--automation-write-root`); human engineers review exported artifacts in a mature CAD/office viewer before replacing authoritative files.
