## CHUNK Notes — `sources/virtualization-containers/moby/api/docs/v1.47.yaml` (bytes `262144-440914`)

### Purpose
This chunk defines a large middle/later portion of Docker Engine API v1.47 (OpenAPI-style YAML), covering operational endpoints for containers, images/build, system, exec, volumes, networks, plugins, swarm, services/tasks, secrets/configs, distribution, and session hijacking.

### Important symbols and configuration
- Core API shape:
  - `paths` entries with HTTP methods, `operationId`, `parameters`, `responses`, `tags`.
  - Shared error schema reference: `#/definitions/ErrorResponse`.
- High-signal operation groups in this chunk:
  - Container runtime/control: `/containers/{id}/stats|start|stop|restart|kill|update|attach|wait|archive|exec`.
  - Image lifecycle/build: `/images/*`, `/build`, `/build/prune`, `/commit`, `/distribution/{name}/json`.
  - System introspection/events: `/_ping`, `/info`, `/version`, `/events`, `/system/df`, `/auth`.
  - Cluster/swarm and orchestrator objects: `/swarm/*`, `/nodes/*`, `/services/*`, `/tasks/*`, `/secrets/*`, `/configs/*`.
  - Infrastructure objects: `/volumes/*`, `/networks/*`, `/plugins/*`.
- Protocol/content-type details:
  - Stream/hijack endpoints use `application/vnd.docker.raw-stream` and `application/vnd.docker.multiplexed-stream`.
  - Tar-based import/export endpoints use `application/x-tar` or octet-stream.
  - Registry auth headers: `X-Registry-Auth`, build auth config: `X-Registry-Config`.
- Control/query conventions:
  - Heavy use of JSON-encoded `filters` query (`map[string][]string`) across list/prune endpoints.
  - Swarm/object updates require `version` query for optimistic concurrency.
  - Many operations expose `platform`, `detachKeys`, `timeout`, and `force` variants.

### Dependencies and cross-references
- Strong coupling to `#/definitions/*` models (e.g., `ServiceSpec`, `SwarmSpec`, `ImageSummary`, `Task`, `Volume`, `Network`, etc.).
- In-doc cross-links to related operations (`ContainerCreate`, `ImageGet`) and Docker docs.
- Semantics depend on daemon/runtime capabilities:
  - cgroup v1/v2 differences in container stats fields.
  - Build backend selection (`version=1|2`, classic vs BuildKit).
  - Swarm-specific endpoints returning `503` when node is not in swarm.
  - Logging endpoint behavior depends on log drivers (`local`, `json-file`, `journald`).

### Integration role
- Acts as the contract source for:
  - SDK/client generation.
  - CLI-daemon interaction behavior (streaming, attach, build output, auth flows).
  - Validation of request/response schemas and status-code handling.
- Encodes operational edge behavior (conflict, paused/stopped states, immutable-update constraints) needed by robust automation tooling.

### Risks and gotchas
- Streaming/hijack complexity:
  - Clients must correctly handle HTTP upgrade/hijacked TCP and multiplexed frame parsing.
- Backward/forward compatibility risks:
  - `stats` fields vary by cgroup mode; consumers must not assume all fields exist.
  - Some fields/endpoints note deprecations or conditional support.
- Query encoding pitfalls:
  - `filters`, `buildargs`, `outputs`, and platform JSON require careful URI encoding.
- Auth/security handling:
  - Mismanagement of base64 auth headers can leak credentials.
- Concurrency and mutability:
  - Swarm/config/secret/node/service update endpoints rely on version checks; stale versions fail.
- Operational safety:
  - Force delete/disable/prune endpoints can cause destructive side effects if filters are wrong.

### Study notes
- Read by `tag` families (`Container`, `Image`, `System`, `Swarm`, etc.) to build mental API map.
- For client implementation, prioritize:
  - Common response patterns (`404`, `409`, `500`, swarm `503`),
  - stream endpoints (`attach`, logs, session),
  - JSON filter encoding helpers,
  - optimistic-concurrency update wrappers.
- Treat this chunk as behavior spec, not just schema: descriptions include required formulas, protocol framing, and backend constraints that codegen alone will not enforce.
