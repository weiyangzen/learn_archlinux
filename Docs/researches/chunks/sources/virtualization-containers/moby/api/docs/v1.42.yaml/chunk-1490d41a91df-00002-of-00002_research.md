## `sources/virtualization-containers/moby/api/docs/v1.42.yaml` (chunk 2/2)

### Purpose
This chunk defines a large mid-to-late portion of Docker Engine API v1.42, covering runtime/container lifecycle extensions and most higher-level platform APIs: `Image`, `System`, `Exec`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and `Session`.

### Important symbols and configuration
- **Operation IDs** are the stable semantic anchors for clients/generators (examples: `ContainerAttach`, `ImageBuild`, `SystemEvents`, `ServiceUpdate`, `SwarmInit`).
- **Common response contract**: heavy reuse of `#/definitions/ErrorResponse` plus resource-specific schemas (`ImageInspect`, `Service`, `Task`, etc.).
- **Streaming/hijack protocols**:
  - `POST /containers/{id}/attach`, `POST /exec/{id}/start`, logs endpoints, and `POST /session`.
  - Distinguishes raw vs multiplexed streams via `application/vnd.docker.raw-stream` and `application/vnd.docker.multiplexed-stream`.
  - Explicit frame format for multiplexed non-TTY attach (8-byte header with stream type + big-endian payload size).
- **Concurrency/version guards**:
  - Update endpoints require `version` query parameters (`VolumeUpdate`, `NodeUpdate`, `SwarmUpdate`, `ServiceUpdate`, `SecretUpdate`, `ConfigUpdate`) to prevent conflicting writes.
- **Swarm-only surfaces**:
  - Many endpoints can return `503 node is not part of a swarm`.
- **Filter convention**:
  - Repeated use of JSON-encoded `map[string][]string` in `filters` query parameters.
- **Auth headers**:
  - `X-Registry-Auth` and `X-Registry-Config` for pulls/pushes/builds/plugins.
- **Destructive controls**:
  - `force`, `prune`, `all`, and `keep-storage` style flags across image/container/volume/network/build-cache operations.

### Dependencies
- Internal schema dependencies on many `#/definitions/*` models declared elsewhere in the same OpenAPI file.
- External behavior dependencies:
  - Registry auth/token flows.
  - Build backend selection (`version=1` classic vs `version=2` BuildKit).
  - Swarm control-plane state.
  - Logging driver capabilities (`service/task logs` note local/json-file/journald only).
  - Network/volume/plugin drivers.

### Integration role
This chunk is the primary contract surface for advanced Docker clients/orchestrators:
- Core CRUD + lifecycle APIs for runtime objects.
- Long-lived streaming channels for attach/logs/events/session.
- Cluster orchestration APIs (swarm/services/tasks/nodes/secrets/configs).
- Registry/distribution interactions and plugin lifecycle management.

### Risks and edge cases
- **Protocol complexity**: attach/exec/logs/session require correct upgrade/hijack and stream demux handling.
- **Accidental data loss**: prune/remove endpoints with broad filters or `force`.
- **Security exposure**: registry auth headers and secret/config management need strict handling.
- **State-dependent failures**: paused/stopped/not-in-swarm cases produce frequent `409/503`.
- **API drift risk in clients**: partial parameter typing quirks (`pull` typed as string, boolean-like string query flags) can cause generator/client bugs.

### Study notes
- Treat this as a **contract taxonomy**: by tag (`Container`, `Image`, `System`, etc.) and by interaction type (CRUD, stream, cluster-control).
- Build a reusable client layer for:
  1. JSON filter encoding,
  2. optimistic concurrency (`version`),
  3. stream transport abstraction (raw vs multiplexed),
  4. standardized error decoding from `ErrorResponse`.
- For this chunk specifically, cross-reference definitions of models (`ServiceSpec`, `Task`, `SwarmSpec`, etc.) from earlier/later file sections before implementation.
