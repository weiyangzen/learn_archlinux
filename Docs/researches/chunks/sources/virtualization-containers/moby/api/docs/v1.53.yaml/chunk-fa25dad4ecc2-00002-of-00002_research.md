## CHUNK Notes — `sources/virtualization-containers/moby/api/docs/v1.53.yaml` (chunk 2/2)

### Purpose
This chunk is the latter half of Docker Engine API v1.53 OpenAPI/Swagger spec. It defines:
- Advanced schema objects (notably cluster/CSI volume and manifest summaries).
- Most runtime endpoints for containers, images, system, exec, volumes, networks, plugins, swarm/services/tasks, secrets/configs, distribution, and session/hijack flows.

### Important Symbols and Configuration
- `ClusterVolumeSpec`, `Topology`
  - Swarm cluster volume semantics (grouping, access mode, sharing, availability, topology, capacity).
  - Includes CSI-oriented fields (`PublishContext`, `AccessibleTopology`, secrets passed to plugin).
- `ImageManifestSummary`
  - Normalizes manifest-level metadata: `ID`, `Descriptor`, `Available`, `Size`, `Kind`.
  - Kind-specific sub-objects: `ImageData` vs `AttestationData`.
- High-surface API paths:
  - Containers: lifecycle (`create/start/stop/restart/kill/delete`), runtime I/O (`attach/logs/stats/exec/archive`), fs export/import.
  - Images/build: `build`, `build/prune`, `create/pull`, `push/tag/delete`, `load/get`, `distribution/...`.
  - Swarm control plane: `swarm/*`, `services/*`, `tasks/*`, `nodes/*`, `secrets/*`, `configs/*`.
  - Infra resources: `volumes/*`, `networks/*`, `plugins/*`.
- Common parameter patterns:
  - `filters` as JSON-encoded `map[string][]string`.
  - `platform` as OCI platform JSON or `os/arch/variant` string (endpoint-dependent).
  - Optimistic concurrency via required `version` query on update endpoints.
  - Registry auth via `X-Registry-Auth` / `X-Registry-Config`.

### Dependencies
- Internal `$ref` schema graph (`ContainerConfig`, `HostConfig`, `ServiceSpec`, `ErrorResponse`, etc.) from earlier definitions.
- OCI concepts (`OCIDescriptor`, `OCIPlatform`, image layout).
- CSI topology/access model for cluster volumes.
- Stream protocol contracts (`application/vnd.docker.raw-stream`, multiplexed framing).
- Swarm availability/state machine semantics across node/service/task APIs.

### Integration Role
- Acts as the canonical contract layer for daemon/client interoperability.
- Drives SDK/client generation and CLI behavior (content types, status codes, required params).
- Encodes cross-domain consistency (error model, filtering model, auth headers, stream handling).

### Risks / Sharp Edges
- Streaming/hijack complexity:
  - Attach/logs/exec/session rely on upgraded/bidirectional streams and multiplexing rules; easy source of client bugs.
- Platform-selection ambiguity:
  - Different endpoints treat `platform` differently; some mutually exclusive with `manifests`.
- Swarm update race risk:
  - Missing/incorrect `version` yields conflicts; critical for controllers/operators.
- Query typing inconsistency:
  - Some boolean-like fields are typed as `string` (`copyUIDGID`, `noOverwriteDirNonDir`) for legacy parsing.
- Spec hygiene issues visible in chunk:
  - Partial-view indentation anomalies and at least one malformed example key (`DeviceIDs"`), which can break strict generators if present in source.
- Deprecated/legacy paths still present:
  - `/session` marked deprecated; build backend `version=1` described as deprecated.

### Study Notes
- Treat this file as a behavioral spec, not just endpoint inventory; many semantics are in descriptions.
- Prioritize reading around:
  - Stream framing rules (`attach`, `logs`, `exec/start`).
  - Swarm object update/version requirements.
  - `platform` behavior across image endpoints (`inspect/history/push/get/load/delete`).
- For tooling, validate generator tolerance against example/format irregularities before automated client generation.
