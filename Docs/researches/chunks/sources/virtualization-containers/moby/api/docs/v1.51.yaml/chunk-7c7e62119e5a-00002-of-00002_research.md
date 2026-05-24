## `sources/virtualization-containers/moby/api/docs/v1.51.yaml` (chunk `chunk-7c7e62119e5a-00002-of-00002`)

### Purpose
Defines a large mid-to-late segment of Docker Engine API v1.51 (OpenAPI/Swagger), mainly runtime operations for containers, images/build, system introspection, exec, volumes, networks, plugins, swarm objects, and streaming/hijack endpoints.

### Important symbols and configuration
- Core schema pattern: each route declares `operationId`, `tags`, parameters, response status map, and `$ref` to shared `definitions/*`.
- Container lifecycle set is comprehensive: list/create/inspect/start/stop/restart/kill/update/rename/pause/unpause/wait/delete/archive/stats/logs/attach/exec.
- Streaming media types are explicit: `application/vnd.docker.raw-stream` and `application/vnd.docker.multiplexed-stream`.
- Attach/session endpoints document HTTP connection hijacking (`101 UPGRADED`) and framing protocol details (8-byte header with stream type + big-endian payload size).
- Many list/prune APIs use JSON-encoded `filters` as `map[string][]string`.
- Cross-platform controls are frequent: `platform` (`os[/arch[/variant]]`) and OCI-platform JSON on inspect/history/push/save/load.
- Image build controls include classic vs BuildKit selector: `version` enum `["1","2"]`.
- Builder prune includes deprecation signal: `keep-storage` renamed to `reserved-space` (removal planned in API v1.52).
- Optimistic concurrency appears in swarm/service/node/secret/config/volume update paths via required `version` query param.
- Auth headers are central on registry/plugin ops: `X-Registry-Auth`, `X-Registry-Config`.

### Dependencies
- Depends on shared model definitions such as `ContainerSummary`, `HostConfig`, `ServiceSpec`, `SwarmSpec`, `ErrorResponse`, etc. (not shown in this chunk).
- Depends on Docker daemon runtime capabilities and host mode differences (Unix vs Windows, cgroup v1/v2, swarm membership).
- Depends on registry auth and image distribution backends for pull/push/distribution inspect/plugin pull/upgrade.

### Integration role
- This is the contract layer consumed by Docker CLI/SDKs and third-party orchestrators.
- Encodes behavior that clients must implement correctly: stream decoding, status-code handling (`204/304/409/503`), and platform-selection semantics.
- Serves as compatibility surface across classic daemon features and newer BuildKit/multi-platform behaviors.

### Risks and sharp edges
- Hijacked/streaming endpoints are easy to mis-implement (upgrade handling, multiplex frame parsing, TTY vs non-TTY mode).
- Several operations are destructive (`prune`, delete, force flags); incorrect filter encoding can cause broad data loss.
- Platform/manifests option constraints (`mutually exclusive`) can produce hard-to-debug client errors.
- Build args are explicitly not for secrets; leaking sensitive values via query/logging is a practical risk.
- Swarm-scoped APIs frequently return `503` when node is not in swarm; clients must branch behavior by environment.
- Partial chunk context: starts mid-description, so upstream global metadata/security scheme declarations are not visible here.

### Study notes
- Build a per-tag map (`Container`, `Image`, `System`, `Exec`, `Volume`, `Network`, `Plugin`, `Swarm`, etc.) to speed endpoint discovery.
- Create a client test matrix for: stream vs non-stream, TTY vs multiplexed, cgroup v1/v2 stats fields, and swarm/non-swarm behavior.
- Track deprecations (`keep-storage`) and API-version migration constraints early to avoid future breakage.
