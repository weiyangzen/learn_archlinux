## File: `sources/virtualization-containers/moby/api/docs/v1.50.yaml` (CHUNK `a23c0f8c138e-00002-of-00002`)

### Purpose
This chunk defines a large middle/end portion of Docker Engine API v1.50 (Swagger 2.0): container lifecycle/IO, image build/distribution, system endpoints, exec, volumes, networks, plugins, swarm, services/tasks, secrets/configs, distribution inspect, and session hijacking.

### Important symbols and configuration
- `operationId` is the stable method key for client generation (`ContainerCreate`, `ImageBuild`, `ServiceUpdate`, etc.).
- `tags` partition API domains: `Container`, `Image`, `System`, `Exec`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, `Session`.
- Repeated `id`/`name` path params and `version` query params implement object addressing plus optimistic concurrency for swarm objects.
- Many list/prune/event endpoints use `filters` as JSON-encoded `map[string][]string` in query strings.
- Streaming/hijack endpoints:
  - Raw/multiplexed stream media types for logs/attach/exec/service/task logs.
  - HTTP connection upgrade/hijack semantics (`attach`, `session`).
  - Multiplex frame format described (8-byte header with stream type + payload size).
- Build/image controls:
  - `POST /build` supports classic builder vs BuildKit (`version=1|2`) and advanced BuildKit `outputs`.
  - Platform-aware operations appear across create/build/pull/push/save/load/inspect/history.
- Auth-sensitive headers:
  - `X-Registry-Auth`, `X-Registry-Config`.
- Explicit deprecations and compatibility notes:
  - `build/prune keep-storage` deprecated in favor of `reserved-space`.
  - cgroup v1/v2 stats differences.
  - mutual exclusivity (`manifests` vs `platform` in image inspect).

### Dependencies
- Heavy use of local `$ref` schemas (`#/definitions/*`), so this chunk depends on earlier definitions not shown.
- Protocol-level dependencies on HTTP upgrade, websocket, tar streams, and OCI platform/image layout concepts.
- Runtime behavior assumptions depend on daemon mode/capabilities: swarm membership, logging driver, cgroup version, Windows vs Unix features.

### Integration role
- Acts as the API contract used by:
  - Docker CLI and SDKs for request/response shape and status handling.
  - Tooling that generates clients or validates daemon behavior.
  - Orchestrator integrations (Swarm services/tasks/secrets/configs/nodes).
- Encodes operational workflows end-to-end:
  - Container create → start → attach/logs/stats/exec → stop/remove.
  - Image build/pull/tag/push/save/load/prune.
  - Swarm/service/task lifecycle with versioned updates and logs.

### Risks and edge cases
- Stream protocol misuse can corrupt output handling (`raw` vs `multiplexed`, TTY on/off differences).
- Filter encoding (`map[string][]string` JSON in query) is easy to misformat.
- Platform selection rules are nuanced; mismatches can yield warnings/errors depending on endpoint/state.
- Update endpoints requiring `version` are race-prone if callers use stale inspect data.
- Some endpoints are daemon-mode or driver-gated (`swarm`, logging driver support, Windows/Unix differences).
- Destructive endpoints (`prune`, force delete/disable) can remove active resources if filters are wrong.

### Study notes
- Learn by domain flow rather than endpoint-by-endpoint memorization:
  - Containers: lifecycle + attach/logs/stats/archive + exec.
  - Images: build/pull/push/inspect/history/export/import/prune.
  - Swarm: node/swarm/service/task + secrets/configs + versioned updates.
- Pay special attention to transport semantics (`101 UPGRADED`, hijack, multiplex framing) and concurrency semantics (`version` query).
- Treat this as contract-first: status codes and required params often encode behavior constraints more clearly than prose.
