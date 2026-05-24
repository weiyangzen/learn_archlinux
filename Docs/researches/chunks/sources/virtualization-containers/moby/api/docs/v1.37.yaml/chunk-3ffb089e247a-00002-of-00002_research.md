## `sources/virtualization-containers/moby/api/docs/v1.37.yaml` (CHUNK `chunk-3ffb089e247a-00002-of-00002`)

### Purpose
This chunk defines a large mid/late section of the Docker Engine API v1.37 OpenAPI spec: `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and experimental `Session` endpoints (plus tail of `Exec inspect`).

### Important symbols and configuration
- Core contract keys:
  - `operationId` values such as `VolumeList`, `NetworkCreate`, `PluginPull`, `SwarmUpdate`, `ServiceUpdate`, `TaskLogs`, `SecretUpdate`, `ConfigUpdate`, `DistributionInspect`, `Session`.
  - Shared error schema: `#/definitions/ErrorResponse`.
  - Domain schemas: `#/definitions/Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, etc.
- Repeated filter pattern:
  - Query `filters` is JSON-encoded `map[string][]string` across list/prune APIs.
- Concurrency control:
  - `version` query param required on update endpoints (`NodeUpdate`, `SwarmUpdate`, `ServiceUpdate`, `SecretUpdate`, `ConfigUpdate`) to prevent conflicting writes.
- Auth/security-sensitive inputs:
  - `X-Registry-Auth` header on plugin/service image operations.
  - Swarm token/key operations: join tokens, unlock key retrieval, unlock endpoint.
- Streaming/hijack behavior:
  - `ServiceLogs` / `TaskLogs`: optional `101` upgrade and raw stream.
  - `/session` experimental endpoint: HTTP connection hijack to `h2c`.

### Dependencies
- Heavy internal dependency on shared `#/definitions/*` models not shown in this chunk.
- Behavioral dependency on daemon runtime features:
  - Swarm mode availability (`503` when not in swarm).
  - Logging driver support (`json-file`/`journald`) for logs endpoints.
  - Experimental daemon flag for `/session`.
- External registry dependency for plugin/image-distribution operations.

### Integration role
- Acts as canonical API contract for:
  - daemon-server route behavior and response semantics,
  - client SDK/codegen shape,
  - CLI/API compatibility expectations (status codes, body formats, required params).
- Covers most cluster/orchestration lifecycle surfaces (swarm/services/tasks/secrets/configs), so this section is central for orchestration tooling compatibility.

### Risks and sharp edges
- Backward-compatibility risk if changing:
  - status codes (`200/201/204/503` patterns),
  - required query/body fields (`version`, `name`, `id`),
  - stream upgrade semantics.
- Data-loss/destructive toggles:
  - `force` on volume/network/node/plugin/swarm leave paths.
- Security risks:
  - mishandling `X-Registry-Auth`, join/unlock tokens, plugin privileges acceptance.
- Spec consistency edge case:
  - `SwarmJoin` example shows `RemoteAddrs` as list while schema type appears `string` in this excerpt; worth verifying in full file/history.
- Update constraints easily missed:
  - secret/config update docs indicate effectively label-only mutation.

### Study notes
- Cross-check this chunk against neighboring API versions to identify contract deltas (especially swarm/service/log streaming and plugin lifecycle).
- Build a matrix of all `*Update` endpoints and their required `version` behavior.
- Validate which endpoints return `204` vs `200` vs `201` for idempotency/client handling.
- Treat `/session` and log streaming as protocol-level cases (not plain JSON request/response).
