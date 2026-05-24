### CHUNK Notes — `sources/virtualization-containers/moby/api/docs/v1.43.yaml` (bytes `262144-425051`)

**Purpose**
- This chunk defines a large middle/late portion of Docker Engine API v1.43 OpenAPI paths.
- It documents operational endpoints across `Container`, `Image`, `System`, `Exec`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and `Session`.

**Important symbols / configuration**
- Core `operationId`s in this chunk include:
  - Container lifecycle/IO: `ContainerPause`, `ContainerUnpause`, `ContainerAttach`, `ContainerAttachWebsocket`, `ContainerWait`, `ContainerDelete`, `ContainerArchiveInfo`, `ContainerArchive`, `PutContainerArchive`, `ContainerPrune`, `ContainerExec`
  - Image/build: `ImageList`, `ImageBuild`, `BuildPrune`, `ImageCreate`, `ImageInspect`, `ImageHistory`, `ImagePush`, `ImageTag`, `ImageDelete`, `ImageSearch`, `ImagePrune`, `ImageGet`, `ImageGetAll`, `ImageLoad`, `ImageCommit`
  - System: `SystemAuth`, `SystemInfo`, `SystemVersion`, `SystemPing`, `SystemPingHead`, `SystemEvents`, `SystemDataUsage`
  - Exec control: `ExecStart`, `ExecResize`, `ExecInspect`
  - Orchestration objects: `Volume*`, `Network*`, `Plugin*`, `Node*`, `Swarm*`, `Service*`, `Task*`, `Secret*`, `Config*`
  - Registry/session: `DistributionInspect`, `Session`
- Repeated API patterns:
  - Path IDs: `{id}` / `{name}` with strict `required: true`.
  - Filtering uses JSON-encoded `map[string][]string` in query `filters`.
  - Optimistic concurrency via `version` query params (e.g., volumes/nodes/swarm/services/secrets/configs updates).
  - Streaming/hijack protocols:
    - Raw/multiplexed streams (`application/vnd.docker.raw-stream`, `application/vnd.docker.multiplexed-stream`)
    - HTTP upgrade for attach/session (`Upgrade: tcp` / `Upgrade: h2c`).
  - Registry auth headers: `X-Registry-Auth`, `X-Registry-Config`.
  - Build backend switch: `version` enum `1` (classic) vs `2` (BuildKit).

**Dependencies**
- Heavy `$ref` dependency on shared schemas not shown in this chunk (`ErrorResponse`, `ImageSummary`, `ServiceSpec`, `SwarmSpec`, etc.).
- Semantically depends on daemon subsystems:
  - container runtime and cgroups (pause/unpause),
  - image store/registry,
  - BuildKit/classic builder,
  - swarm mode control-plane,
  - plugin manager,
  - logging drivers for service/task logs.

**Integration role**
- This section is a contract layer for clients/SDKs/CLI generation:
  - Encodes endpoint behavior, request/response shapes, and protocol expectations.
  - Bridges low-level daemon features (hijacked streams, tar transfer, streaming events) to stable HTTP API surface.
- Central to compatibility: clients key off `operationId`, status codes, headers, and content-types defined here.

**Risks / sharp edges**
- Protocol complexity:
  - Attach/exec/session hijacking and multiplexed frame parsing are easy client-implementation failure points.
- Query parameter inconsistency:
  - Some booleans/flags are typed as `string` in places (`pull`, some archive flags), increasing parsing ambiguity.
- Security-sensitive headers and payloads:
  - Registry auth headers and secret/config data require careful handling and redaction.
- Concurrency/update hazards:
  - Missing or stale `version` on update endpoints leads to conflicts/races.
- Swarm-gated behavior:
  - Many endpoints can return `503` when node is not in swarm; clients must branch correctly.

**Study notes**
- Study by protocol family, not by tag:
  1. Stream/hijack endpoints (`attach`, `exec start`, `session`) and multiplex format rules.
  2. Tar-based transfer endpoints (`/build`, image export/import, container archive).
  3. Swarm object lifecycle + versioned updates (`service`, `node`, `secret`, `config`, `volume` cluster updates).
- Build a matrix of:
  - endpoint → auth header requirements,
  - endpoint → stream vs JSON,
  - endpoint → swarm requirement (`503` cases),
  - endpoint → conflict/version semantics.
