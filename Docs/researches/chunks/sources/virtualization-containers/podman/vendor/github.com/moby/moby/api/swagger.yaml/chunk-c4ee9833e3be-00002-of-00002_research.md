## `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/swagger.yaml` (CHUNK `chunk-c4ee9833e3be-00002-of-00002`)

### Purpose
This chunk documents a large portion of the Docker Engine API contract (Swagger/OpenAPI v2) used by vendored Moby code: container/image/system/exec/volume/network/plugin/swarm/service/task/secret/config/distribution/session operations, plus related schemas for cluster volumes and image manifest metadata.

### Important symbols and configuration
- `ClusterVolumeSpec` and related topology/capacity/access fields model Swarm CSI-backed cluster volumes, with strict enums like `AccessMode.Scope`, `Sharing`, and `Availability`.
- `ImageManifestSummary` adds multi-platform/manifest-level metadata (`Descriptor`, `Kind`, `ImageData`, `AttestationData`, size breakdowns).
- Path groups define operational API surface:
  - Containers: lifecycle, logs, attach/hijack, stats, archive copy, prune.
  - Images/build: list/inspect/history/push/pull/tag/delete, build/build-prune, load/save, distribution inspect.
  - Exec, volumes, networks, plugins, nodes/swarm, services/tasks, secrets/configs, system info/events/df/ping/auth.
- Repeated parameter patterns:
  - `filters` as JSON-encoded `map[string][]string`.
  - `version` query parameter for optimistic concurrency on update endpoints.
  - `platform` as OCI-style JSON (or string) for multi-platform selection.
  - Stream/hijack flags (`stdout`, `stderr`, `stream`, `follow`, `tty`, `detachKeys`).
  - Registry auth headers (`X-Registry-Auth`, `X-Registry-Config`).

### Dependencies
- Heavy `$ref` reuse to shared definitions: `ErrorResponse`, `Container*`, `Image*`, `Service*`, `Swarm*`, etc. (some likely defined in earlier chunk).
- External semantic dependencies:
  - CSI concepts (`Topology`, publish/accessibility behavior).
  - OCI descriptors/platform/image-layout.
  - HTTP upgrade/hijack stream behavior (`raw-stream`, multiplexed frames, websocket/h2c session).

### Integration role
- Serves as canonical API contract for Docker-compat behavior in this vendored Moby tree.
- Likely feeds client/server compatibility checks, docs generation, and possibly code generation for typed models.
- Critical for Podman’s Docker API interoperability expectations in this repository context.

### Risks and sharp edges
- Very broad API surface; drift between implementation and spec is high-risk.
- Mixed/legacy parameter typing (boolean-like strings, JSON-in-query) can cause client parsing bugs.
- Streaming/hijack protocols are easy to implement incorrectly (frame parsing, TTY mode differences, upgrade handling).
- Update endpoints relying on `version` are race-prone if clients skip fresh inspect/version reads.
- Security-sensitive auth headers and secret/config endpoints require careful handling.
- Deprecated paths (`/session`, legacy builder behaviors) remain present and may confuse consumers.

### Study notes
- Track endpoint families by tag (`Container`, `Image`, `System`, `Swarm`, etc.) to reduce cognitive load.
- Pay special attention to:
  - `/containers/{id}/attach` stream framing rules.
  - `/containers/{id}/stats` cgroup v1/v2 differences and CPU/memory formulas.
  - Multi-platform behavior across image inspect/push/save/load/history/delete.
  - Swarm-only constraints and 503 behavior for non-swarm nodes.
- Because this is chunk 2/2, cross-check referenced definitions and global Swagger settings in chunk 1/2 for full context.
