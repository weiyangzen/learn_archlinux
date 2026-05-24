## `sources/virtualization-containers/moby/api/docs/v1.35.yaml` (chunk `c975e527fc15-00002-of-00002`)

### Purpose
This chunk defines a large middle-to-late portion of Docker Engine API v1.35 surface area, focused on cluster/runtime management APIs: `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `Distribution`, and experimental `Session`.

### Important symbols and configuration
- Core REST paths and operation IDs:
  - Volumes: `VolumeCreate`, `VolumeInspect`, `VolumeDelete`, `VolumePrune`
  - Networks: `NetworkList|Inspect|Create|Delete|Connect|Disconnect|Prune`
  - Plugins: `PluginList|Pull|Inspect|Delete|Enable|Disable|Upgrade|Create|Push|Set` + `GetPluginPrivileges`
  - Swarm/Node: `NodeList|Inspect|Delete|Update`, `SwarmInspect|Init|Join|Leave|Update|Unlockkey|Unlock`
  - Services/Tasks: `ServiceList|Create|Inspect|Delete|Update|Logs`, `TaskList|Inspect|Logs`
  - Secrets/Configs: CRUD + `Update` endpoints
  - Registry metadata: `DistributionInspect`
  - Experimental interactive RPC tunnel: `Session`
- Reused schema refs tie behavior to shared model definitions:
  - `#/definitions/ErrorResponse`, `Volume`, `Network`, `Plugin`, `Node`, `Swarm`, `Service`, `Task`, `Secret`, `Config`, `ServiceSpec`, `SwarmSpec`, `NodeSpec`, `EndpointSettings`, `IPAM`, etc.
- Query/body controls that matter operationally:
  - Optimistic concurrency: required `version` on `.../update` for node/swarm/service/secret/config.
  - Registry auth: `X-Registry-Auth` on plugin/service operations.
  - Destructive toggles: `force` on volume/node/plugin disable/delete/swarm leave.
  - Streaming/log transport: `follow=true` gives `101` + hijacked/raw stream.
  - Filtering is consistently JSON-encoded `map[string][]string` in `filters` query params.

### Dependencies
- Depends on upstream shared definitions in same OpenAPI file (`#/definitions/*`) for payload shapes and validation.
- Assumes daemon runtime capabilities:
  - Swarm-enabled daemon for node/service/task/secret/config APIs (many return `503` otherwise).
  - Logging driver constraints (`json-file`/`journald`) for service/task logs.
  - Plugin subsystem + registry connectivity for plugin lifecycle.
  - Experimental mode required for `/session`.

### Integration role
- This is a contract file used by:
  - Engine API documentation generation.
  - Client SDK/codegen behavior (operation IDs, request/response schema, status handling).
  - Compatibility expectations across Docker tooling (CLI, libraries, orchestration integrations).
- It encodes nuanced runtime semantics (swarm membership gates, pre-defined network protection, label filters, stream upgrades) that client implementations must honor.

### Risks and sharp edges
- Transport complexity:
  - `101` upgrade/hijack endpoints (`logs`, `/session`) can break naive HTTP clients.
- Safety and availability:
  - Many endpoints expose `force` deletion/disconnect semantics that can disrupt running workloads.
- Concurrency correctness:
  - Missing/stale `version` on updates causes conflicts; clients need read-modify-write discipline.
- Scope/feature gating:
  - Frequent `503 node is not part of a swarm` and experimental-only session endpoint create environment-dependent failures.
- Spec consistency concern in this chunk:
  - `/swarm/join` shows `RemoteAddrs` described as addresses and example uses array, but schema type appears as `"string"` in snippet; likely a schema mismatch clients should verify before strict codegen.

### Study notes
- Read these APIs by lifecycle:
  1. Resource CRUD (`create/list/inspect/delete`)
  2. Membership/attachment (`network connect/disconnect`, swarm join/leave)
  3. Mutable updates (`.../update` + `version`)
  4. Observability (`.../logs`, task/service state)
- Track recurring patterns across resource families (`filters`, `ErrorResponse`, `404/500/503` conventions) to implement generic client helpers.
- Treat `/session` and log streaming as separate protocol work, not ordinary JSON REST calls.
