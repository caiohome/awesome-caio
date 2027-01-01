# Adoption card 06: Data platform & MinIO exit plan

List section: [§21 Data — Databases, Warehouses, Lakes & Data Engineering](../../README.md#21--data--databases-warehouses-lakes--data-engineering)

## Decision record · 决策记录

- **Status:** Recommended default data plane; legacy MinIO on active exit track
- **Accountable owner (role):** Head of Data Platform + CISO data-residency owner
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **OLTP / metadata / small-mid state:** [PostgreSQL](https://github.com/postgres/postgres) (19 line released Nov 2026, PostgreSQL License — GitHub repo is official mirror); `pgvector` for moderate vector scale (§10).
- **Local / single-node analytics & staging:** [DuckDB](https://github.com/duckdb/duckdb) (`v2.0.1`, MIT) + [Polars](https://github.com/pola-rs/polars) (MIT).
- **Production OLAP (pick one per domain):** [StarRocks](https://github.com/StarRocks/starrocks) (`v4.2` line, Apache-2.0) or [Apache Doris](https://github.com/apache/doris) (`4.2` line, Apache-2.0); [ClickHouse](https://github.com/ClickHouse/ClickHouse) for log/telemetry columnar scale.
- **Object storage:** for greenfield choose [SeaweedFS](https://github.com/seaweedfs/seaweedfs) (Apache-2.0) or [Ceph](https://github.com/ceph/ceph) (mostly LGPL-2.1/3); [RustFS](https://github.com/rustfs/rustfs) (`1.1` line, Apache-2.0) in pilot. **For drop-in MinIO continuity without changing `.minio.sys` data layout or full console:** [Silo (`pgsty/silo`)](https://github.com/pgsty/silo) (the maintained MinIO fork, ~9.9M Docker Hub pulls and RAGFlow's default compose image) — tagged `🔴` AGPL-3.0-or-later with best-effort single release line, so pin exact image digest and maintain an internal mirror of releases.
- **Open lakehouse:** [Apache Iceberg](https://github.com/apache/iceberg) tables on Parquet ([Parquet spec](https://github.com/apache/parquet-format)) over Apache Arrow transport + open catalog (Polaris / Gravitino, both graduated ASF top-level projects); evaluate Fluss (v1.0, streaming storage TLP) for sub-minute streaming freshness and Amoro (incubating) for automated Iceberg/Paimon compaction.
- **Scheduling split by layer:** business DAGs via Airflow or DolphinScheduler (visual); streaming job lifecycle via StreamPark; cluster GPU/CPU gang & quota admission via Volcano / Kueue on K8s (YARN on legacy Hadoop).
- **Ingestion / CDC / batch:** Kafka (`4.4` tag line) + Debezium + SeaTunnel / Flink CDC; transforms via dbt OSS built from Apache `dbt-labs/dbt` source (not unreviewed proprietary `dbt` binary); orchestration via Airflow or Dagster.

## Data & license boundary · 数据与许可边界

- Prefer pure Apache-2.0/MIT data infrastructure over source-available cores for anything exposed beyond internal use. Specifically flagged: Airbyte and Soda Core root LICENSEs are ELv2; SDV / SurrealDB / Materialize use BSL 1.1 (no service resale / specific use grants); MongoDB is SSPL; Elasticsearch triple-license includes ELv2/AGPL/SSPL; MySQL/MariaDB GPL-2.0; Timescale `tsl/` custom Timescale License.
- Dataset and weights licenses are separate from loader code (HF `datasets` Apache code does not grant rights to dataset rows).
- Treat lake catalogs and lineage metadata (OpenMetadata/DataHub + OpenLineage) as governed control-plane state — back them up to immutable storage alongside lake metadata.

## Exit triggers · 退出触发条件 (incl. MinIO bridge rule)

- **MinIO rule:** [minio/minio](https://github.com/minio/minio) is archived and unmaintained (community binaries stopped Oct 2025). Zero tolerance for new unpatched MinIO production deployments; any remaining instance runs only as an isolated, network-restricted temporary bridge with a named decommission date (<90 days).
- Open-source license pivot on a component our pipeline depends on (the Redpanda 26.3.1 source-closure pattern) — trigger immediate vendor/fork alternative review before next version upgrade.
- Format/API breakage in pre-1.0 components (LanceDB `v0.43`, Unity Catalog OSS `v0.8`, Vortex `0.99`) without migration tooling — hold pinned versions until upgrade rehearsal passes on data copy.

## Warm fallback & rollback · 热备与回退方案 (MinIO S3 migration runbook)

1. **Freeze & inventory:** snapshot bucket names, versioning state, retention/object-lock flags, lifecycle rules and IAM policy mappings from legacy MinIO (read-only service accounts during cutover).
2. **Stand up target in parallel — pick Track A or Track B:**
   - **Track A — drop-in lineage via Silo (`pgsty/silo`):** test restore a **copy** of `.minio.sys` data onto a Silo cluster running the exact pinned image digest; verify buckets, IAM policies, erasure sets and console operations; use `pgsty/mc` and keep `MINIO_*` compatibility config; budget internal patching on-call since upstream fork maintenance is best-effort without SLA.
   - **Track B — format-independent move to SeaweedFS / Ceph:** pre-create buckets and mirror IAM scopes with least privilege (no wildcard admin keys); avoids AGPL network-copyleft entanglement for modified binaries at the cost of an S3 object copy.
3. **Bulk + delta sync over S3 API:** use S3-compatible copy tooling (or SeaTunnel/Apache rclone-like approved tooling staged offline) with checksum verification — preserve object versions and tags where business retention policy requires; document gaps (e.g. retention lock semantics) explicitly for legal sign-off.
4. **Re-point via gateway/endpoint config:** applications use S3 endpoint config (not hardcoded hostnames); switch read/write to target storage after dual-read verification and record hash/diff counts.
5. **Decommission:** keep old MinIO network-isolated in read-only bridge for one retention window, then wipe disks and close firewall rules; never reattach an EOL node after compromise indicators.
- **Rollback:** flip S3 endpoint back to bridge only if still within bridge window and security review approves; otherwise replay event/outbox queue to target tables (Iceberg snapshots make table-version rollback clean).
