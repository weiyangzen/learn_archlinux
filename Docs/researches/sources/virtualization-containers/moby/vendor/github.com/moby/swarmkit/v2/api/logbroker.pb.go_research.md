# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/logbroker.pb.go

Source group: `group-033775-661637c3b60b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/health.pb.go`

- **Purpose**
  - Generated Go bindings for `health.proto`: protobuf models, gRPC client/server stubs, marshal/unmarshal, plus SwarmKit-specific auth and Raft leader proxy wrappers.
- **Important symbols / config**
  - `HealthCheckRequest{Service string}`, `HealthCheckResponse{Status}`.
  - Enum `HealthCheckResponse_ServingStatus`: `UNKNOWN`, `SERVING`, `NOT_SERVING`.
  - Service contracts: `HealthClient`, `HealthServer`, unary RPC `Check`.
  - Security wrapper: `NewAuthenticatedWrapperHealthServer` enforces role `swarm-manager`.
  - Raft routing: `NewRaftProxyHealthServer`, `pollNewLeaderConn` (500ms ticker), redirect metadata key `redirect`.
- **Dependencies**
  - gogo protobuf runtime (`proto`, generated marshal/unmarshal paths).
  - gRPC core (`grpc`, `codes`, `status`, `metadata`, `peer`).
  - SwarmKit Raft selector (`raftselector.ConnProvider`, `ErrIsLeader`).
- **Integration role**
  - Health endpoint is both a user-facing liveness API and an internal primitive used during leader handoff checks.
  - Proxy layer routes health requests to leader or local server depending on Raft role.
- **Risks**
  - Generated file: manual edits are fragile and will be overwritten.
  - Error handling for reconnect relies on substring matching (`"is closing"`, `"connection error"`), brittle across gRPC versions/messages.
  - Redirect loop protection depends on metadata propagation correctness.
- **Study notes**
  - Compare with `health.proto` to distinguish schema intent vs generated transport/runtime mechanics.
  - Raft proxy pattern here is reused in other APIs (same redirect checker + leader polling shape).

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/health.proto`

- **Purpose**
  - Canonical schema for SwarmKit health RPC, aligned with gRPC health semantics, with Swarm TLS authorization extension.
- **Important symbols / config**
  - `service Health` with unary `Check`.
  - TLS auth option on RPC: `(docker.protobuf.plugin.tls_authorization) = { roles: "swarm-manager" }`.
  - `HealthCheckRequest.service` and `HealthCheckResponse.ServingStatus`.
- **Dependencies**
  - `gogoproto/gogo.proto` for codegen behavior.
  - Swarm plugin proto for custom TLS authorization option.
- **Integration role**
  - Defines wire/API contract consumed by generated Go code and manager health implementation.
  - Authorization policy is embedded at proto layer, then materialized in generated wrappers.
- **Risks**
  - Any field/enum change is API/wire-impacting and must be coordinated with all components.
  - Auth role changes here affect cluster access control behavior broadly.
- **Study notes**
  - This file is the source of truth; treat `health.pb.go` as derived artifact.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/logbroker.pb.go`

- **Purpose**
  - Generated Go implementation for log subscription/brokering APIs: message types, stream RPC stubs, deepcopy helpers, auth wrappers, and Raft-aware proxying.
- **Important symbols / config**
  - Core enum: `LogStream` (`Unknown`, `Stdout`, `Stderr`).
  - Query/filter types: `LogSubscriptionOptions` (`Streams`, `Follow`, `Tail`, `Since`), `LogSelector`.
  - Data plane types: `LogMessage`, `SubscribeLogsMessage`, `PublishLogsMessage`.
  - Services:
    - `Logs.SubscribeLogs` (server-streaming to manager clients).
    - `LogBroker.ListenSubscriptions` (server-streaming to workers/managers).
    - `LogBroker.PublishLogs` (client-streaming back to manager).
  - Auth wrappers:
    - `SubscribeLogs` requires `swarm-manager`.
    - `ListenSubscriptions`/`PublishLogs` require `swarm-worker` or `swarm-manager`.
  - Raft proxies: `raftProxyLogsServer`, `raftProxyLogBrokerServer`, same redirect metadata and leader polling via health check.
- **Dependencies**
  - gogo protobuf + `types.Timestamp`.
  - Swarm deepcopy utility for safe `CopyFrom` on nested/repeated fields.
  - gRPC streaming interfaces, metadata/peer/status codes.
  - Raft selector for leader connection discovery.
- **Integration role**
  - Implements cluster log fanout/fanin plumbing:
    - Manager clients subscribe via `Logs`.
    - Nodes receive work via `ListenSubscriptions`.
    - Nodes return matched log batches via `PublishLogs`.
  - Proxying ensures requests are handled on the current leader without exposing leadership details to callers.
- **Risks**
  - Generated code volume increases maintenance/debug complexity.
  - Streaming paths can amplify backpressure/resource issues if consumers are slow.
  - Same brittle connection-error substring checks during leader transitions.
  - Mixed local/remote context modifiers can cause subtle auth/metadata bugs if misconfigured.
- **Study notes**
  - Focus on service flow first (`SubscribeLogs` vs `ListenSubscriptions` vs `PublishLogs`), then inspect message serialization details only if debugging wire issues.
  - `CopyFrom` implementations are important for mutation safety in async pipelines.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/logbroker.proto`

- **Purpose**
  - Defines the log retrieval and broker protocol between managers and nodes in SwarmKit.
- **Important symbols / config**
  - `LogStream` enum with gogoproto custom names/prefix behavior.
  - `LogSubscriptionOptions.tail` semantics are explicitly non-Docker-like (negative values are end-relative with offset rules).
  - `LogMessage` includes `context`, nullable `timestamp`, `stream`, raw `data`, and repeated non-nullable `attrs`.
  - `Logs.SubscribeLogs` RPC with TLS role `swarm-manager`.
  - `LogBroker.ListenSubscriptions` and `PublishLogs` RPCs with roles `swarm-worker` and `swarm-manager`.
- **Dependencies**
  - `gogoproto`, `google.protobuf.Timestamp`, and Swarm plugin proto extensions.
- **Integration role**
  - Contract for distributed log collection:
    - Manager issues subscriptions.
    - Workers/managers fulfill and publish matching log data.
  - Proto auth annotations drive generated authorization wrappers.
- **Risks**
  - Tail/since semantics are nuanced; client misinterpretation can produce surprising outputs.
  - Streaming RPC misuse can leak subscriptions or leave dangling publishers.
  - Schema changes affect both manager and worker sides simultaneously.
- **Study notes**
  - Keep this as behavioral reference when validating log CLI/API behavior, especially `tail` and `follow`.
  - Compare gogoproto options with generated naming in `logbroker.pb.go` when tracing symbol mappings.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/objects.proto`

- **Purpose**
  - Major schema file for first-class SwarmKit cluster objects and their persisted/runtime fields.
- **Important symbols / config**
  - Shared metadata: `Meta{version, created_at, updated_at}`.
  - Top-level objects shown: `Node`, `Service`, `Task`, `Network`, `Cluster`, `Secret`, `Config`, `Resource`, `Extension`, `Volume`.
  - Widespread `store_object` plugin options with `watch_selectors` for indexed watch/filter behavior.
  - Operational flags: multiple `pending_delete` fields for deferred cleanup workflows.
  - Network/cluster settings include `VXLANUDPPort`, address pools/subnet size, encryption key material, FIPS toggle.
  - Extensibility fields: `google.protobuf.Any` (`Network.extra`, `Resource.payload`).
- **Dependencies**
  - Internal Swarm API schemas (`types.proto`, `specs.proto`), `gogoproto`, `timestamp.proto`, `any.proto`, plugin proto options.
- **Integration role**
  - Core data model for control-plane persistence, watch APIs, orchestration state transitions, and agent distribution payloads.
  - Watch selector config implies tight coupling with store/query subsystem behavior.
- **Risks**
  - Very high blast radius for schema evolution; field changes can affect storage, watch indexing, orchestration, and wire compatibility.
  - Deprecated fields (`Node.attachment`) must be handled carefully to avoid regressions.
  - Security-sensitive fields (certs, keys, blacklists, FIPS) demand strict compatibility and validation.
- **Study notes**
  - Treat as foundational domain model; map each object to its controller/orchestrator path before modifying.
  - Pay special attention to comments describing desired vs observed state (`Node.spec.role` vs `Node.role`, task immutability, deletion lifecycle).

