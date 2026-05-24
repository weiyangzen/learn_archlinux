## FILE: `sources/virtualization-containers/moby/api/docs/v1.23.md`

### Purpose
Defines Docker Engine API v1.23 as a versioned REST/hijacked-stream contract for daemon clients (CLI, SDKs, custom automation), including request/response schemas, status codes, and streaming behavior.

### Important Symbols / Configuration
- Versioning model: prefix routes with `/v1.23/...`; unsupported version returns HTTP `400`.
- Transport modes:
  - Standard REST JSON for most endpoints.
  - Connection hijack / upgraded TCP for `attach`, `logs`, exec streaming.
  - Raw stream frame format (8-byte header + payload, stream types `0/1/2`).
- Core object families and routes:
  - Containers: lifecycle (`create/start/stop/restart/kill/remove`), inspect/top/logs/stats/archive/exec.
  - Images: list/build/pull/push/tag/remove/search/load/save.
  - Volumes and Networks: CRUD + connect/disconnect network membership.
  - Misc: `/info`, `/version`, `/_ping`, `/events`, `/auth`, `/commit`.
- Key request headers:
  - `Content-Type` (`application/json`, `application/x-tar`).
  - Registry auth headers (`X-Registry-Auth`, `X-Registry-Config`) for pull/push/build.

### Dependencies / Assumptions
- Docker daemon socket defaults (`unix:///var/run/docker.sock`), optional TCP bind.
- Logging endpoint depends on container log driver (`json-file` or `journald`).
- `top` not supported on Windows.
- Kernel/cgroup/network features gate behavior of resource and networking options.
- Archive/build/load flows depend on TAR streams and filesystem semantics inside containers.

### Integration Role
- Acts as a compatibility anchor for clients pinned to API 1.23.
- Documents daemon-side behavior expected by tooling around:
  - container lifecycle orchestration,
  - image supply chain operations,
  - runtime observability (`stats`, `events`, `logs`),
  - network/volume management.
- “Inside docker run” section explains canonical call sequence, useful for reproducing CLI semantics in SDK/client code.

### Risks / Pitfalls
- Extremely broad `HostConfig` surface: easy to misconfigure memory/swap/cpu/capabilities/security options.
- Hijacked stream handling is error-prone; wrong frame parsing can corrupt stdout/stderr handling.
- Some endpoints are deprecated (`/containers/.../copy`) and can create maintenance debt.
- Security exposure risk if daemon is bound to TCP without strict auth/network controls.
- Inconsistencies/typos in docs (example/status wording) mean implementations should validate against daemon behavior, not docs alone.

### Study Notes
- Focus first on:
  - container create schema (`Config`, `HostConfig`, `NetworkingConfig`),
  - attach/exec stream protocol,
  - events schema and filter model,
  - archive endpoints (`HEAD/GET/PUT`) and `X-Docker-Container-Path-Stat`.
- Treat this file as historical API contract documentation, not modern best-practice guidance.

---

## FILE: `sources/virtualization-containers/moby/api/docs/v1.24.md`

### Purpose
Defines Docker Engine API v1.24, expanding v1.23 with clearer error conventions and major new orchestration-era surfaces (Swarm, Services, Tasks, Nodes, Plugins experimental).

### Important Symbols / Configuration
- Added explicit error body convention:
  - `{"message":"..."}`
- Container API additions:
  - `Healthcheck` object in create.
  - `HostConfig` additions like `Sysctls`, `StorageOpt`, Windows-specific `CpuPercent`, IO max fields.
  - extra filters (e.g., container list includes `network`).
- Image/search/list filter expansion:
  - image list adds `before`/`since`;
  - search adds `limit` and filter map.
- Volume/network response/filter enrichment:
  - volume `Scope`, `Status`, richer filtering.
  - network filters add `driver`, `label`.
- New major endpoint groups:
  - Plugins (`/plugins`, pull/inspect/enable/disable/remove) marked experimental.
  - Swarm control (`/swarm/*`), Nodes (`/nodes`), Services (`/services`), Tasks (`/tasks`).

### Dependencies / Assumptions
- Many new APIs require swarm mode membership; non-swarm nodes return `406`.
- Plugin and swarm features depend on daemon version/capabilities and cluster state.
- Same transport assumptions as v1.23 for hijack/streaming and tar-based endpoints.
- Registry-backed operations still depend on `X-Registry-Auth` semantics.

### Integration Role
- Transitional API from standalone container engine toward orchestrator-capable engine.
- Enables one client surface for:
  - local container/image ops,
  - cluster/node/service/task lifecycle management,
  - plugin lifecycle management.
- Useful for tooling that must support Docker 1.12-era swarm-mode features through API rather than shelling out to CLI.

### Risks / Pitfalls
- Mixed maturity: stable core endpoints plus experimental plugin API in same spec.
- Backward-compatibility hazards for clients coded to v1.23 assumptions (new fields/filters/events).
- Swarm update endpoints require version-index concurrency control; stale versions cause conflicts.
- Security sensitivity increases (join tokens, swarm CA config, registry auth headers).
- Documentation examples include occasional JSON formatting issues/typos; strict parsers should not rely on examples verbatim.

### Study Notes
- Highest-value deep dives:
  - v1.23→v1.24 schema deltas (`Healthcheck`, `Sysctls`, `StorageOpt`, new filters).
  - swarm object model: `NodeSpec`, `ServiceSpec`, `Task`, `Swarm Spec`, versioned updates.
  - event model expansion (`health_status`, `exec_detach`, daemon `reload`, image `load/save`).
- For client implementation, model route capability by API version and swarm membership to avoid runtime surprises.
