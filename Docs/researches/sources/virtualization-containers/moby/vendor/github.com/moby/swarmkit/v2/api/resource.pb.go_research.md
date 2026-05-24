# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/resource.pb.go

Source group: `group-033776-055eb7be0104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/raft.pb.go`
- **Purpose:** Generated Go bindings for Raft control-plane APIs and messages (`Raft`, `RaftMembership`, membership/state mutation payloads, serialization, gRPC stubs/handlers).
- **Important symbols/config:** `StoreActionKind`; `StoreAction` oneof target (`Node/Service/Task/.../Volume`); `InternalRaftRequest`; `RaftClient`/`RaftServer`; `RaftMembershipClient`/`RaftMembershipServer`; auth wrappers (`NewAuthenticatedWrapper*`) enforcing `swarm-manager`; proxy wrappers (`NewRaftProxy*`) with leader redirection metadata and retry/poll (`500ms`) via health checks.
- **Dependencies:** `gogo/protobuf`, `go.etcd.io/raft/v3/raftpb`, `grpc` (`codes/status/metadata/peer`), `swarmkit/api/deepcopy`, `swarmkit/manager/raftselector`, and in-package health RPC types.
- **Integration role:** Bridge between Swarm managers for Raft message forwarding, membership changes, address resolution, and replication of store actions into raft-applied state.
- **Risks:** Generated file (manual edits lost); proxy retry logic matches error strings (`"is closing"`, `"connection error"`) which is brittle; redirect guard only prevents repeated redirect marker chains, not all loop classes; raft message deepcopy is intentionally disabled for request types (copy semantics differ from other messages).
- **Study notes:** Treat `raft.proto` as source of truth; read proxy paths first (`ProcessRaftMessage`, `StreamRaftMessage`, `ResolveAddress`, `Join`, `Leave`) to understand leader-routing behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/raft.proto`
- **Purpose:** Canonical schema for Raft inter-node RPCs, leader-only membership RPCs, and raft-replicated internal store actions.
- **Important symbols/config:** Services `Raft` and `RaftMembership`; TLS auth plugin options requiring role `swarm-manager`; `ProcessRaftMessageRequest`/`StreamRaftMessageRequest` have `(docker.protobuf.plugin.deepcopy) = false`; `removed_members` uses `[packed=false]`; `StoreActionKind` uses custom enum naming options.
- **Dependencies:** Imports `objects.proto`, `types.proto`, etcd `raftpb/raft.proto`, `gogoproto`, and Swarm protobuf plugin extensions.
- **Integration role:** Defines wire compatibility and plugin-driven codegen behavior consumed by generated `.pb.go` and runtime authorization/proxy wrappers.
- **Risks:** Schema changes are compatibility-sensitive (especially enum/oneof and packed settings); plugin options directly alter generated behavior (auth and deepcopy).
- **Study notes:** Keep this file and generated wrappers aligned when tracing auth/routing anomalies.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/resource.pb.go`
- **Purpose:** Generated Go bindings for `ResourceAllocator` RPCs used by agents to attach/detach network resources.
- **Important symbols/config:** Messages `AttachNetworkRequest{Config,ContainerID}`, `AttachNetworkResponse{AttachmentID}`, `DetachNetworkRequest`, empty `DetachNetworkResponse`; auth wrapper allows `swarm-worker` and `swarm-manager`; raft proxy wrapper forwards to leader with redirect metadata and health-based reconnection polling.
- **Dependencies:** `gogo/protobuf`, `grpc`, `swarmkit/api/deepcopy`, `swarmkit/manager/raftselector`, `metadata/peer/status/codes`, and in-package health client/types.
- **Integration role:** Agent-facing control path to manager-side network allocation lifecycle, with leader-routing similar to other Swarm control services.
- **Risks:** Generated file; retry behavior depends on substring checks in error text; empty detach response limits explicit server feedback beyond RPC status.
- **Study notes:** Compare this proxy/auth pattern with `raft.pb.go` to understand shared leader-forwarding conventions across services.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/resource.proto`
- **Purpose:** Source schema for `ResourceAllocator` service and attach/detach network request/response payloads.
- **Important symbols/config:** TLS authorization plugin options on both RPCs permit roles `swarm-worker` and `swarm-manager`; payload centers on `NetworkAttachmentConfig`, `container_id`, and `attachment_id`.
- **Dependencies:** `types.proto`, `gogoproto`, and Swarm protobuf plugin options.
- **Integration role:** Defines agent-to-manager allocation contract that generated code and auth wrappers enforce.
- **Risks:** Any field/option change affects agent-manager compatibility and authorization behavior.
- **Study notes:** Minimal schema; operational behavior mostly lives in service implementations and generated proxy wrappers.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/snapshot.pb.go`
- **Purpose:** Generated serialization/deepcopy code for persisted snapshot structures (`StoreSnapshot`, `ClusterSnapshot`, `Snapshot`).
- **Important symbols/config:** `Snapshot_Version` enum currently only `V0`; `StoreSnapshot` contains repeated full object sets (`Node`, `Service`, `Network`, `Task`, `Cluster`, `Secret`, `Resource`, `Extension`, `Config`, `Volume`); `ClusterSnapshot` tracks members + removed IDs; `Snapshot` embeds non-pointer membership/store structs.
- **Dependencies:** `gogo/protobuf`, `swarmkit/api/deepcopy`, and object/message types from same API package.
- **Integration role:** Data model used for raft/store snapshot persistence and restore paths (no RPC service definitions here).
- **Risks:** Large full-state marshaling/copying can be memory/CPU heavy; version enum has single value, so future format evolution must be explicit and carefully migrated.
- **Study notes:** Focus on copy/marshal paths for performance analysis; schema intent and constraints are clearer in `snapshot.proto`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/snapshot.proto`
- **Purpose:** Canonical snapshot schema for persisted store state plus raft membership state.
- **Important symbols/config:** `Snapshot.Version` enum (`V0` only); `ClusterSnapshot.removed` uses `[packed=false]`; `membership` and `store` are `(gogoproto.nullable) = false`; TODO notes current all-at-once snapshot assembly is suboptimal and suggests delimited streaming writer for future version.
- **Dependencies:** `objects.proto`, `raft.proto`, and weak `gogoproto`.
- **Integration role:** Defines durable snapshot wire format feeding generated snapshot serialization code.
- **Risks:** Format changes require versioned compatibility strategy; current design may stress memory for large clusters.
- **Study notes:** The embedded TODO is key context for optimization work and explains likely pressure points in snapshot generation/restoration.

