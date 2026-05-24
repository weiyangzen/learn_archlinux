### `sources/virtualization-containers/moby/api/docs/v1.49.yaml` (chunk `00002-of-00002`)

**Purpose**
- This chunk defines the bulk of Docker Engine API v1.49 path contracts (OpenAPI/Swagger), covering runtime control (`Container`, `Exec`), image lifecycle (`Image`, `Build`, `Distribution`), host/system (`System`, `Session`), storage/network (`Volume`, `Network`), plugins, and Swarm objects (`Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`).
- It also includes OCI-related manifest metadata fields (`Kind`, `ImageData`, `AttestationData`, size accounting), indicating multi-platform/content-store awareness.

**Important symbols / configuration**
- High-signal `operationId`s: `Container*`, `Image*`, `BuildPrune`, `System*`, `Network*`, `Plugin*`, `Swarm*`, `Service*`, `Task*`, `Secret*`, `Config*`, `DistributionInspect`, `Session`.
- Repeated filter encoding pattern: query `filters` as JSON `map[string][]string`.
- Streaming/hijack protocols:
  - Attach/log/exec/service/task logs use `application/vnd.docker.raw-stream` or `application/vnd.docker.multiplexed-stream`.
  - `attach` documents multiplex framing (8-byte header with stream type + big-endian size).
  - `/session` upgrades to `h2c` for bidirectional advanced features.
- Platform selection is pervasive (`platform` query in create/inspect/history/push/save/load/build), with explicit multi-platform behavior and some mutual exclusions (`manifests` vs `platform` in image inspect).
- Auth headers:
  - `X-Registry-Auth`, `X-Registry-Config` for pull/push/build/plugin flows.
- Notable evolution flags:
  - Builder backend version (`version=1|2`, BuildKit noted).
  - Deprecated `build/prune keep-storage` renamed to `reserved-space`.
  - cgroup v1/v2 stats differences explicitly documented.

**Dependencies**
- Heavy `$ref` dependency on shared `#/definitions/*` schemas (errors, summaries, specs, configs, resources, swarm/service/task models).
- Semantic dependency on OCI and Docker formats:
  - OCI descriptors/platform/image layout.
  - Docker save/load tarball conventions (`manifest.json`, optional `repositories`).
- External behavior assumptions: logging drivers (`json-file`, `journald`, `local`), Swarm membership state, daemon builder configuration.

**Integration role**
- Serves as canonical API contract for daemon-client compatibility and SDK/codegen.
- Encodes cross-domain orchestration points:
  - Container/image primitives feed into Swarm service/task workflows.
  - System endpoints (`/_ping`, `/info`, `/version`, `/events`, `/system/df`) provide capability discovery and telemetry.
  - Plugin/network/volume endpoints define extension and infrastructure control planes.

**Risks / sharp edges**
- Protocol complexity: hijacked connections + multiplexed streams are easy to parse incorrectly.
- Behavioral variance by environment:
  - cgroup v1 vs v2 stats fields differ.
  - Windows vs Unix support differences (`top`, builder defaults).
  - Many Swarm endpoints return `503` when node not in swarm.
- Parameter pitfalls:
  - Mutually exclusive flags (`platform` vs `manifests`).
  - Timestamp/filter parsing accepts multiple formats (potential client inconsistency).
  - `force`/prune/delete operations are high-impact.
- Security-sensitive surfaces:
  - Registry auth headers, plugin privileges, swarm unlock/join tokens, secrets/config APIs.

**Study notes**
- Treat this chunk as the operational core of Engine API v1.49; endpoint groups map directly to Docker CLI domains.
- For client implementations, prioritize:
  1. shared filter serialization,
  2. stream protocol handling,
  3. platform-aware image operations,
  4. robust handling of `404/409/500/503` patterns across resource types.
