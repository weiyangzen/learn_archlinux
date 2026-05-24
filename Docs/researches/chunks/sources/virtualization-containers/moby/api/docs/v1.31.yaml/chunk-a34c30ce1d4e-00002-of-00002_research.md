## CHUNK Notes — `sources/virtualization-containers/moby/api/docs/v1.31.yaml` (chunk-a34c30ce1d4e-00002-of-00002)

### Purpose
This chunk documents a large Swarm-era portion of Docker Engine API v1.31: cluster lifecycle (`/swarm/*`), orchestrated workloads (`/services/*`, `/tasks/*`), secret/config objects (`/secrets/*`, `/configs/*`), registry distribution introspection (`/distribution/{name}/json`), and experimental interactive session bootstrap (`/session`).

### Important Symbols / Configuration
- Swarm join/init networking fields:
  - `ListenAddr`, `AdvertiseAddr`, `DataPathAddr` (management vs data-plane separation).
  - `ForceNewCluster` for swarm re-bootstrap.
  - `JoinToken`, `RemoteAddrs` for node admission.
- Optimistic concurrency controls:
  - Required `version` query in `SwarmUpdate`, `ServiceUpdate`, `SecretUpdate`, `ConfigUpdate`.
- Credential and auth knobs:
  - `X-Registry-Auth` header for service image pulls.
  - `registryAuthFrom` (`spec` / `previous-spec`) in service update.
- Service/task logging semantics:
  - `/services/{id}/logs` and `/tasks/{id}/logs` support `follow`, `since`, `tail`, `stdout`, `stderr`, `timestamps`.
  - Stream mode uses HTTP `101` + hijacked raw stream.
- Mutability constraints:
  - `SecretUpdate` and `ConfigUpdate` note only `Labels` are effectively mutable; other fields must match inspect output.
- Experimental protocol upgrade:
  - `/session` upgrades/hijacks to `h2c` for callback-style advanced capabilities.

### Dependencies
- Heavy `$ref` linkage to shared schema definitions (`SwarmSpec`, `ServiceSpec`, `Task`, `Secret`, `Config`, `ErrorResponse`, etc.).
- Relies on daemon runtime/state:
  - Many endpoints return `503` when node is not in swarm.
- Logging endpoints depend on logging driver support (`json-file` or `journald`).
- Distribution inspect depends on registry communication/auth.

### Integration Role
This section is the orchestration/control-plane contract for Docker API clients (CLI/SDK/UI):
- Manage cluster membership and keys.
- Create/update/delete services and inspect underlying tasks.
- Manage sensitive/runtime config objects.
- Query image manifest/platform metadata from registries.
- Establish advanced bidirectional session channels (experimental).

### Risks / Gotchas
- `RemoteAddrs` appears typed as `"string"` but example shows array; client generation may mis-handle this inconsistency.
- Stream/hijack behavior (`101`, raw-stream, connection upgrade) is easy to break in proxies/HTTP client stacks.
- `version` is mandatory for several updates; stale reads cause conflicts.
- Secret/config update semantics are strict; sending changed immutable fields can fail.
- `force` leave and token/key rotation operations are operationally sensitive.
- `/session` is explicitly experimental; compatibility may drift.

### Study Notes
- Track recurring API patterns: `filters` as JSON-encoded `map[string][]string`, `404`/`409`/`503` error taxonomy, and object lifecycle triad (`list`/`inspect`/`create|update|delete`).
- Compare service/task log endpoint behavior with container attach/log endpoints to understand shared stream framing/hijack model.
- Review referenced definitions (`ServiceSpec`, `Task`, `SecretSpec`, `ConfigSpec`) to fully understand field-level validation not visible in this chunk.
