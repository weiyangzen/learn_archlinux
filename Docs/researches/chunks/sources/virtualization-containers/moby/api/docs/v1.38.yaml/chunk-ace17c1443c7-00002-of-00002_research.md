## Chunk Notes: `sources/virtualization-containers/moby/api/docs/v1.38.yaml` (chunk 2/2)

### Purpose
This chunk defines a large portion of Docker Engine API v1.38 resource operations, mainly around runtime control and Swarm orchestration: `Exec`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and experimental `Session`.

### Important Symbols / Configuration
- Core operation IDs: `ExecResize`, `ExecInspect`, `Volume*`, `Network*`, `Plugin*`, `Node*`, `Swarm*`, `Service*`, `Task*`, `Secret*`, `Config*`, `DistributionInspect`, `Session`.
- Common schema dependencies: repeated `$ref` to shared definitions like `ErrorResponse`, `ServiceSpec`, `Task`, `SwarmSpec`, `NodeSpec`, `Volume`, `Network`, `Plugin`, `SecretSpec`, `ConfigSpec`, `IdResponse`, `EndpointSettings`, `IPAM`.
- Optimistic concurrency controls:
  - `version` query is required for mutating `NodeUpdate`, `SwarmUpdate`, `ServiceUpdate`, `SecretUpdate`, `ConfigUpdate`.
- Destructive controls:
  - `force` on delete/disconnect/leave endpoints.
  - prune endpoints for volumes/networks with filter gates.
- Streaming/hijack behaviors:
  - `ServiceLogs` / `TaskLogs`: `101` upgrade + raw stream when `follow=true`.
  - `/session`: explicit connection hijack to `h2c` (experimental).
- Registry auth path:
  - `X-Registry-Auth` header on plugin pull/upgrade and service create/update-related pulls.
- Filter pattern:
  - many list/prune endpoints take JSON-encoded `map[string][]string` in `filters` query string.

### Dependencies
- Depends heavily on shared schema definitions declared elsewhere in the same OpenAPI file (not fully visible in this chunk).
- Behavioral coupling to daemon runtime features:
  - Swarm mode required for node/swarm/service/task/secret/config APIs (`503` otherwise).
  - logs endpoint compatibility depends on logging drivers (`json-file`/`journald`).
  - `/session` requires daemon experimental mode.

### Integration Role
- Serves as canonical HTTP contract for Docker daemon clients/SDKs:
  - Client generation and request validation.
  - Error handling branches (`400/403/404/409/500/503`) for orchestration workflows.
  - High-level lifecycle coverage: create/list/inspect/update/delete + logs + prune + plugin distribution + image distribution metadata.
- Encodes operational semantics needed by CLIs and controllers:
  - network/service/task attachment patterns,
  - secret/config immutable-data-with-label-update model,
  - swarm join/init/update token workflows.

### Risks / Footguns
- Schema inconsistency risk:
  - `SwarmJoin.RemoteAddrs` is typed as `string` but example shows list; can cause client-codegen mismatches.
- Concurrency/update hazards:
  - required `version` fields must be sourced correctly to avoid conflict failures.
- Streaming protocol complexity:
  - `101` upgraded responses and raw multiplexed streams are easy to mishandle.
- Destructive operations:
  - `force` deletes/disconnects and prune APIs can remove active infrastructure if filters are wrong.
- Security-sensitive fields:
  - `X-Registry-Auth`, join/unlock tokens, secret/config payloads require strict handling and redaction in logs.
- Feature-gating drift:
  - experimental `/session` may change across API versions.

### Study Notes
- Treat this file as a contract-first artifact: verify behavior against daemon implementation for edge cases, especially stream/hijack and swarm error paths.
- Map each `*Update` flow to “inspect -> read version -> update” sequence.
- Build test matrix around:
  - swarm enabled/disabled,
  - logging driver compatibility for logs endpoints,
  - prune filters correctness,
  - plugin privilege negotiation and auth headers.
- Pay attention to tag-based grouping (`Exec`, `Volume`, `Network`, etc.) for modular SDK surface design.
