## CHUNK Notes — `sources/virtualization-containers/moby/api/docs/v1.46.yaml` (bytes `262144-434925`)

### Purpose
This chunk documents a large mid/late section of Docker Engine API v1.46 (OpenAPI YAML), primarily operational endpoints for:
- Container runtime control (`start/stop/restart/kill/pause/unpause/attach/wait/archive/exec`)
- Image lifecycle (`build/pull/push/tag/delete/search/prune/save/load/inspect/history`)
- System and daemon introspection (`/_ping`, `/info`, `/version`, `/events`, `/system/df`, `/auth`)
- Orchestrator resources (volumes, networks, plugins, swarm, services, tasks, secrets, configs, distribution, session)

### Important Symbols / Configuration
- Frequent `operationId` anchors: `ContainerAttach`, `ImageBuild`, `ExecStart`, `SystemEvents`, `ServiceUpdate`, `SwarmUpdate`, etc.
- Common reusable schemas via `$ref` (e.g., `ErrorResponse`, `ServiceSpec`, `SwarmSpec`, `Volume`, `Task`), indicating shared contract types across subsystems.
- Stream/hijack media types and semantics:
  - `application/vnd.docker.raw-stream`
  - `application/vnd.docker.multiplexed-stream`
  - Connection upgrade/hijack patterns (`Upgrade: tcp`, `Upgrade: h2c`).
- Cross-cutting query patterns:
  - `filters` as JSON-encoded `map[string][]string`
  - optimistic concurrency fields like `version` on update endpoints
  - time-window params (`since`, `until`, `tail`, `follow`) for logs/events.
- Auth headers: `X-Registry-Auth`, `X-Registry-Config` on registry-facing operations.

### Dependencies
- External registry/auth ecosystem (pull/push/distribution inspect/plugin pull/upgrade).
- Build backend split (`version=1` classic vs `version=2` BuildKit), plus BuildKit-specific `outputs`.
- Swarm mode state gates many endpoints (`503 node is not part of a swarm`).
- Linux/container runtime primitives are exposed by API concepts (cgroups freezer, TTY resizing, signal handling, tar archive copy semantics).

### Integration Role
This section is the operational backbone for API clients/SDKs:
- Defines how clients manage live container I/O (attach, exec, logs) including binary framing behavior.
- Encodes lifecycle workflows across engine objects (create/update/delete with conflict/error semantics).
- Specifies orchestration-safe update flows via `version` and explicit `rollback`/token-rotation controls.
- Acts as contract surface for CLI parity (`docker build`, `push`, `service update`, `swarm init/join`, etc.).

### Risks / Gotchas
- Hijacked and multiplexed streams are easy to mis-handle (frame parsing, TTY vs non-TTY mode differences).
- Many destructive endpoints (`prune`, delete with `force`) can reclaim data aggressively if filters are malformed.
- Auth material in headers is sensitive; mishandling base64 payloads can leak credentials.
- Swarm update endpoints require version matching; stale version usage causes write conflicts.
- Ambiguous parameter types exist in places (`pull` shown as string, some booleans as strings for legacy parsing), which can trip strict client generators.

### Study Notes
- Treat this chunk as “behavioral contract” rather than just route list: status codes and defaults encode real control-flow.
- Prioritize learning stream endpoints (`attach`, `exec/start`, service/task logs, `/session`) because they differ from normal request/response APIs.
- Map recurring patterns once (filters JSON, `id|name`, `version` concurrency, registry auth headers), then apply across resource groups.
- For client implementation/testing, build endpoint families by domain: Containers → Images → System → Swarm resources, reusing common error/schema handling.
