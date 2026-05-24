## `sources/virtualization-containers/moby/api/docs/v1.54.yaml` (chunk `00002/00002`)

### Purpose
This chunk defines a large middle-to-late portion of Docker Engine API v1.54 OpenAPI spec:
- Schema definitions for cluster volumes/topology and image manifest summaries.
- Major REST paths for `Container`, `Image`, `System`, `Exec`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and deprecated `Session`.

### Important symbols and configuration
- Core schema blocks:
  - `ClusterVolumeSpec`, `Topology`, `ImageManifestSummary` (+ `ImageData`, `AttestationData`).
  - Volume access controls: `Scope`, `Sharing`, `Availability`, CSI-oriented fields (`PublishContext`, `AccessibilityRequirements`, `CapacityRange`).
- API operation IDs (examples): `ContainerList`, `ContainerCreate`, `ImageBuild`, `ImageInspect`, `SystemPing`, `ServiceUpdate`, `SwarmInit`, `PluginPull`.
- Notable protocol/behavior specs:
  - Attach/log stream MIME types (`application/vnd.docker.raw-stream`, `...multiplexed-stream`).
  - HTTP connection hijacking/upgrade semantics (`attach`, deprecated `/session`).
  - Query-encoded JSON filters (`map[string][]string`) used widely.
  - Swarm/volume/config/secret update concurrency via required `version` query args.
  - Multi-platform image handling via JSON-encoded OCI `platform` parameters; some options explicitly mutually exclusive (`manifests` vs `platform` on image inspect).

### Dependencies and references
- Heavy internal `$ref` dependency on shared `#/definitions/*` types (`ErrorResponse`, `ContainerConfig`, `HostConfig`, `ServiceSpec`, etc.), many outside this chunk.
- External conceptual dependencies:
  - OCI image concepts (descriptor/platform/layout).
  - CSI topology/volume semantics for swarm cluster volumes.
  - BuildKit/classic builder split (`version=1|2` on `/build`).

### Integration role
- This is the contract surface for daemon-client compatibility (CLI, SDKs, API clients).
- It binds low-level daemon behavior (streaming, pruning, lifecycle ops, swarm orchestration) to stable operation names, params, and response schemas.
- Cross-domain cohesion is visible: container/image/network/volume operations and swarm objects are represented in one versioned API document.

### Risks and sharp edges
- Streaming/hijack endpoints are easy to misimplement (framing differs by TTY mode; upgrade optional in some paths).
- Many endpoints overload query strings with JSON-encoded filters/platforms; encoding/parsing bugs are likely.
- Backward-compatibility complexity:
  - cgroup v1/v2 stat differences are explicitly documented.
  - Optional/nullability (`x-nullable`, `x-omitempty`) can create codegen/client mismatch.
- Concurrency and state-race risks in update endpoints requiring object `version`.
- Deprecated surfaces (`/session`) may remain in clients longer than server support.

### Study notes
- Treat this file as normative API behavior, not just schema: descriptions include operational rules and compatibility caveats.
- For implementation/client work, prioritize:
  1. stream framing + content-type handling,
  2. filter/platform JSON query encoding,
  3. optimistic concurrency (`version`) and swarm-only constraints (`503` cases),
  4. multi-platform image semantics and builder version selection.
