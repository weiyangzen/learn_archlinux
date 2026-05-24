## `sources/virtualization-containers/moby/api/docs/v1.48.yaml` (chunk `...00002-of-00002`)

**Purpose**
- This chunk defines a large portion of Docker Engine API v1.48 OpenAPI paths and related schema fragments.
- It covers operational APIs across container lifecycle, images/build, system info/events, exec, volumes, networks, plugins, swarm, services/tasks, secrets/configs, distribution, and session hijacking.

**Important symbols / configuration**
- Schema fragment at top extends image-manifest metadata with `Kind` (`image|attestation|unknown`), availability flags, and size accounting (`Total`, `Content`, unpacked size).
- Heavy use of `operationId` (for SDK/codegen stability), e.g. `ContainerCreate`, `ImageBuild`, `SystemEvents`, `ServiceUpdate`.
- Many endpoints share `filters` as JSON-encoded `map[string][]string` query input.
- Streaming + hijack contracts are explicit:
  - Attach/exec/session endpoints use upgraded/hijacked connections.
  - Multiplexed stream frame format is documented (8-byte header with stream type + big-endian size).
- Auth headers are central for registry/plugin flows: `X-Registry-Auth`, `X-Registry-Config`.
- Multi-platform behavior is explicit in many image endpoints via JSON-encoded OCI platform selectors.
- Build behavior is configurable via classic vs BuildKit (`version=1|2`), `outputs`, cache/prune controls, and resource limits.
- Swarm-scoped APIs consistently document `503` when node is not part of swarm.
- Deprecation note present: build-prune `keep-storage` renamed to `reserved-space`, removal planned in API `v1.52`.

**Dependencies / cross-references**
- Path schemas depend extensively on `#/definitions/*` objects (container/image/network/swarm/service/etc.), so this file is tightly coupled to the global definitions section.
- Behavioral references link endpoints together (e.g., logs/attach stream format, save/load format compatibility).
- API semantics depend on daemon/runtime capabilities:
  - BuildKit support and builder selection.
  - Logging driver constraints (`json-file`, `journald`, `local`) for logs endpoints.
  - cgroup v1/v2 differences in `/containers/{id}/stats`.
  - Swarm mode availability for node/service/task/secret/config APIs.

**Integration role**
- This chunk is effectively the authoritative contract for Docker Engine client/server interoperability in v1.48.
- It drives generated clients, request validation, docs rendering, and compatibility behavior (status codes, defaults, enum values, wire formats).
- It also encodes protocol-level expectations beyond plain REST (streaming, hijack, websocket attach).

**Risks / pitfalls**
- Query-parameter typing inconsistencies (`boolean` vs string-encoded booleans/JSON blobs) can cause client bugs.
- Streaming/hijack endpoints are easy to mishandle through proxies/load balancers.
- Platform fallback behavior (when `platform` omitted) can produce non-obvious image selection and warnings.
- Swarm-only endpoints require robust capability/error handling (`503`) in generic clients.
- Backward-compat + deprecation churn (`keep-storage`, old builder v1 defaulting behavior) can break older automation.
- Security-sensitive headers (`X-Registry-Auth`) and streaming channels require careful redaction/logging discipline.

**Study notes**
- Prioritize understanding three protocol families:
  - Standard JSON request/response CRUD.
  - Long-lived JSON streams (`events`, `stats`).
  - Hijacked raw/multiplexed streams (`attach`, `exec start`, `session`).
- Build/image flow is a major subsystem: `build`, `create/pull/import`, `push`, `save/load`, `prune`, plus platform selectors.
- For robust client implementation, treat `filters` encoding, status-code branching (`204/304/409/503`), and swarm capability checks as first-class concerns.
- This chunk is a partial file view; full interpretation still depends on earlier definitions and top-level spec metadata not shown here.
