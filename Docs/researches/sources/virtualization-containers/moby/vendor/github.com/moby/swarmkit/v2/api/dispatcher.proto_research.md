# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/dispatcher.proto

Source group: `group-033774-4232bfcfe325`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/ca.pb.go`

- **Purpose**
  - Generated Go bindings for `ca.proto`: CA/NodeCA message types, gRPC client/server stubs, protobuf marshal/unmarshal/size methods.
  - Includes generated auth wrappers and raft-leader proxy wrappers used to route CA RPCs to the current Swarm manager leader.

- **Important symbols/configuration**
  - RPC data types: `IssueNodeCertificateRequest/Response`, `NodeCertificateStatus*`, `GetRootCACertificate*`, `GetUnlockKey*`.
  - Service interfaces: `CAClient/CAServer`, `NodeCAClient/NodeCAServer`.
  - Auth wrappers: `NewAuthenticatedWrapperCAServer`, `NewAuthenticatedWrapperNodeCAServer`.
  - Raft proxy wrappers: `NewRaftProxyCAServer`, `NewRaftProxyNodeCAServer`, `pollNewLeaderConn`, redirect metadata guard (`redirect` key).
  - Security behavior in wrapper methods:
    - `GetUnlockKey` enforces `swarm-manager`.
    - `GetRootCACertificate`, `IssueNodeCertificate`, `NodeCertificateStatus` do not enforce role in wrapper (intended by proto options).

- **Dependencies**
  - `gogo/protobuf` runtime.
  - `google.golang.org/grpc` (transport + status/codes).
  - Swarmkit internals: `api/deepcopy`, `manager/raftselector`, health RPC types from same API package.

- **Integration role**
  - Core certificate issuance/status/retrieval API boundary between agents/managers and CA logic.
  - Adds transparent leader forwarding so followers can proxy CA requests.

- **Risks**
  - Generated file: manual edits are brittle and will be overwritten.
  - Leader failover retry logic relies on string matching gRPC error text (`"is closing"`, `"connection is unavailable"`), which is fragile.
  - `GetRootCACertificate` and NodeCA methods are intentionally insecure at auth-wrapper layer; exposure depends on outer transport/policy.

- **Study notes**
  - Treat `.proto` files as source of truth; this file is implementation artifact.
  - For behavior debugging, focus on wrapper/proxy code paths (`authorize`, `LeaderConn`, redirect metadata, health poll loop).

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/ca.proto`

- **Purpose**
  - Defines CA-related public RPC contract for Swarmkit managers/nodes.

- **Important symbols/configuration**
  - Services:
    - `CA`: `GetRootCACertificate` (insecure), `GetUnlockKey` (role-gated: `swarm-manager`).
    - `NodeCA`: `IssueNodeCertificate`, `NodeCertificateStatus` (both insecure in proto auth option).
  - Key messages:
    - Join/cert flow: `IssueNodeCertificateRequest` (`csr`, `token`, `availability`, deprecated `role`).
    - Status/query: `NodeCertificateStatusRequest/Response`.
    - Cluster secrets: `GetUnlockKeyResponse` includes non-nullable `Version`.
  - Plugin option usage:
    - `docker.protobuf.plugin.tls_authorization` drives generated auth wrapper policy.
    - `gogoproto` options (`customname` for `CSR`, non-nullable `Version`).

- **Dependencies**
  - Imports `types.proto`, `specs.proto`, `gogo.proto`, plugin proto.

- **Integration role**
  - Contract for node bootstrap and cluster CA trust material distribution.

- **Risks**
  - Deprecated `role` still present; mixed-version clients may still send it.
  - Insecure endpoints depend on other trust boundaries (mTLS/channel controls).

- **Study notes**
  - Compare auth expectations directly with generated wrapper checks in `ca.pb.go` to verify policy realization.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/control.proto`

- **Purpose**
  - Defines manager control-plane RPC surface for cluster object CRUD and orchestration operations.

- **Important symbols/configuration**
  - Single `Control` service with broad API families:
    - Nodes, tasks, services, networks, clusters.
    - Secrets/configs/extensions/resources/volumes.
    - Aggregate helper: `ListServiceStatuses`.
  - Security: essentially all RPCs require `swarm-manager` role via plugin TLS authorization option.
  - Repeated `Filters` nested messages standardize name/id-prefix/label-based listing patterns.
  - Uses `google.protobuf.Any` for extensibility (`appdata`, resource payloads).

- **Dependencies**
  - Imports `specs.proto`, `objects.proto`, `types.proto`, `gogo.proto`, `any.proto`, plugin proto.

- **Integration role**
  - Main administrative API contract that manager-side control services implement and CLI/API clients consume.

- **Risks**
  - Very large surface area increases compatibility and authorization regression risk.
  - Filter semantics and optional fields can diverge across handlers if not consistently implemented.
  - `Any` payloads shift validation burden to runtime logic.

- **Study notes**
  - For behavior tracing, map each RPC to corresponding manager handler and store transaction path.
  - Watch message naming consistency (`extension_id` comments vs earlier casing references) when auditing clients.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/dispatcher.pb.go`

- **Purpose**
  - Generated Go implementation for dispatcher protocol: node sessioning, heartbeats, task/assignment streams, and status updates.
  - Includes auth wrappers and raft leader proxy wrappers for dispatcher RPC forwarding.

- **Important symbols/configuration**
  - Session/control messages: `SessionRequest`, `SessionMessage`, `Heartbeat*`.
  - Status update payloads: `UpdateTaskStatusRequest` and nested `TaskStatusUpdate`; `UpdateVolumeStatusRequest` and nested `VolumeStatusUpdate`.
  - Assignment streaming model:
    - `Assignment` oneof (`Task`, `Secret`, `Config`, `VolumeAssignment`).
    - `AssignmentChange` with enum `UPDATE/REMOVE`.
    - `AssignmentsMessage` with consistency chain fields `AppliesTo`/`ResultsIn`, type `COMPLETE/INCREMENTAL`.
  - Auth wrapper enforces roles `swarm-worker` and `swarm-manager` on all dispatcher RPCs.
  - Raft proxy supports unary and streaming forwarding; stream wrappers replace context for local path.

- **Dependencies**
  - `gogo/protobuf` + duration helpers (`github.com/gogo/protobuf/types`).
  - gRPC packages.
  - Swarmkit `deepcopy`, `raftselector`, and health RPC client.

- **Integration role**
  - Critical agent-manager control channel for live orchestration state and node liveness.

- **Risks**
  - Same retry fragility via error-string matching in proxy.
  - Stream forwarding does not include explicit reconnect loop on remote stream failure.
  - Generated oneof handling can panic if callers assume wrong concrete assignment type without nil/type checks.

- **Study notes**
  - Prefer analyzing session lifecycle and assignment chain semantics in `.proto`; use this file to understand runtime forwarding/auth behavior.
  - `Tasks` API is marked deprecated in generated client comments; `Assignments` is the modern state stream.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/dispatcher.proto`

- **Purpose**
  - Defines manager-to-agent dispatcher protocol used by Swarm nodes to register, receive work, and report execution/volume status.

- **Important symbols/configuration**
  - Service `Dispatcher` RPCs:
    - Streaming: `Session`, `Tasks` (deprecated), `Assignments`.
    - Unary: `Heartbeat`, `UpdateTaskStatus`, `UpdateVolumeStatus`.
  - Auth config: every RPC requires TLS role `swarm-worker` or `swarm-manager`.
  - Session identity design:
    - `session_id` is explicit in payloads and central to duplicate/compromise detection semantics.
  - Assignment consistency model:
    - `AssignmentsMessage.Type` (`COMPLETE` vs `INCREMENTAL`).
    - `applies_to`/`results_in` chaining for loss detection and re-sync trigger.
  - Duration config:
    - `HeartbeatResponse.period` uses `google.protobuf.Duration` with `gogoproto.stdduration` and non-nullable mapping.

- **Dependencies**
  - Imports `types.proto`, `objects.proto`, `gogo.proto`, plugin proto, `duration.proto`.

- **Integration role**
  - Contract that defines the node control loop behavior and manager failover-compatible task distribution semantics.

- **Risks**
  - Session misuse (persisting/reusing stale `session_id`) can cause invalidation and reconnect churn.
  - Incremental assignment chain mismatch requires robust client re-subscribe logic.
  - Deprecated `Tasks` stream may still be consumed by old agents; compatibility burden persists.

- **Study notes**
  - Key areas to validate in implementations: session rotation handling, heartbeat TTL updates, and incremental assignment chain integrity checks.

