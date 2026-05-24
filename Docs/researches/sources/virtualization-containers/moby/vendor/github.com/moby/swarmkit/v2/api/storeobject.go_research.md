# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/storeobject.go

Source group: `group-033778-2bbf9789cc9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/specs.proto`

- **Purpose**: Defines SwarmKit “desired state” spec messages used for create/update APIs (node/service/task/network/cluster/secret/config/volume). Comments emphasize specs should preserve user intent verbatim.
- **Important symbols/config**: `NodeSpec`, `ServiceSpec` (mode `oneof`: replicated/global/job variants), `TaskSpec` (runtime `oneof`), `ContainerSpec` (security/runtime-heavy fields), `EndpointSpec`, `NetworkSpec`, `ClusterSpec`, `SecretSpec`, `ConfigSpec`, `VolumeSpec`. Notable enums: node availability/membership, endpoint resolution mode, container isolation, volume availability.
- **Dependencies**: Imports shared types from `types.proto` plus `google.protobuf` (`Duration`, `Any`, wrapper types) and `gogoproto` options for Go codegen behavior.
- **Integration role**: Core API contract consumed by manager/orchestrator/scheduler and converted into runtime objects/tasks; also anchors compatibility behavior (e.g., deprecated service-level `networks` fallback).
- **Risks**: Backward-compat pressure from deprecated-but-retained fields; many optional/nullable duration/wrapper semantics; permissive fields (`sysctls`, capabilities, seccomp/apparmor options) can be unsafe if upstream validation is weak.
- **Study notes**: Track how each spec is validated and transformed into store/runtime objects; pay attention to `oneof` handling and fields explicitly documented as “ignored by runtimes that don’t support it”.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/storeobject.go`

- **Purpose**: Defines store-facing interfaces and helper logic for event matching/indexing glue around API objects.
- **Important symbols/config**: `StoreObject` interface (`GetID`, `GetMeta`, `CopyStoreObject`, `EventCreate/Update/Delete`), `Event` interface (`Matches(events.Event)`), marker interfaces `EventCreate/EventUpdate/EventDelete`. Helpers: `customIndexer`, `fromArgs`, `prefixFromArgs`, `checkCustom`, `checkCustomPrefix`.
- **Dependencies**: `github.com/docker/go-events`, `Annotations`/index structures from API types, standard `errors/fmt/strings`.
- **Integration role**: Supports watch/filter/index machinery by converting annotation indices to byte keys and by matching custom index selectors.
- **Risks**: Index key encoding uses `|` and `\x00` delimiters; correctness depends on consistent encoding/decoding conventions elsewhere. `checkCustom*` only handles exactly one selector index, which can surprise callers expecting multi-index matching.
- **Study notes**: Follow call sites for `customIndexer` and `checkCustom*` to confirm query semantics and conflict handling (`errConflictingFilters`, `errNoKindSpecified`, etc.).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/types.proto`

- **Purpose**: Shared foundational schema for SwarmKit objects/specs: metadata, resources, placement, lifecycle states, security, CA/raft/dispatcher config, and CSI volume model.
- **Important symbols/config**: `Annotations`, `Resources/ResourceRequirements`, `Mount`, `RestartPolicy`, `UpdateConfig/UpdateStatus`, `TaskState` + `TaskStatus`, `Placement`, `PortConfig`, `CAConfig`, `RaftConfig`, `Privileges`, `JobStatus`, extensive CSI-related messages (`VolumeAccessMode`, `VolumePublishStatus`, `TopologyRequirement`, etc.).
- **Dependencies**: `google.protobuf` time/duration/wrappers and `gogoproto` customizations (`customname`, `customtype`, nullable/stdduration choices).
- **Integration role**: Cross-cutting type layer used by `specs.proto`, object definitions, watch APIs, orchestrator logic, scheduler constraints, and node/volume subsystems.
- **Risks**: Enum/value invariants are critical (notably monotonic `TaskState` numeric ordering used like Lamport progression). Many nullable duration/wrapper fields can cause subtle default-vs-explicit behavior bugs. Security-sensitive payload fields (certs/keys/profiles/secrets) require strict handling.
- **Study notes**: Keep a map of fields with documented compatibility constraints or TODOs; verify generated Go naming from gogoproto options when tracing code.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/watch.pb.go`

- **Purpose**: Generated Go implementation for `watch.proto`: message structs, marshal/unmarshal, gRPC client/server stubs, deep-copy helpers, and proxy/auth wrappers.
- **Important symbols/config**: `WatchActionKind` bitmap enum; `Object` oneof wrapper; `SelectBy` selectors; `WatchRequest`/`WatchMessage`; `NewAuthenticatedWrapperWatchServer`; `raftProxyWatchServer` with leader redirection metadata and local/remote context modifiers.
- **Dependencies**: `gogo/protobuf`, `grpc`, SwarmKit `deepcopy`, `raftselector`, plugin registration packages, health client types.
- **Integration role**: Concrete transport/runtime layer for watch streaming, selector encoding, auth enforcement (`swarm-manager` role), and leader-proxy behavior in raft setups.
- **Risks**: Generated file should not be hand-edited; source-of-truth is `.proto`. Proxy path depends on leader connectivity and stream continuity; error handling is pass-through with limited recovery in shown path.
- **Study notes**: Focus manual reading on non-generated custom additions in this file (auth wrapper, raft proxy, copy helpers); ignore most codec boilerplate unless debugging wire compatibility.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/watch.proto`

- **Purpose**: Defines the watch service contract for streaming datastore changes with type/action/filter selection.
- **Important symbols/config**: `service Watch` with streaming `rpc Watch(WatchRequest) returns (stream WatchMessage)`; `WatchRequest.WatchEntry`; `SelectBy` oneof filter model; `WatchMessage.Event`; `WatchActionKind` bitmap (`CREATE/UPDATE/REMOVE`).
- **Dependencies**: Imports `specs.proto`, `objects.proto`, `types.proto`, `gogoproto`, and plugin TLS authorization options.
- **Integration role**: Public/internal API boundary for subscribers (managers/components) to observe object changes; defines OR semantics across entries and AND semantics across filters.
- **Risks**: `SelectBy` exposes many internal index concepts (explicitly called out in TODO), increasing API stability burden. Clients must honor startup empty-message handshake and resume semantics (`resume_from` can fail after log compaction).
- **Study notes**: Cross-check selector combinations against server-side validation/matching logic (`storeobject.go` and watch handling code) to understand unsupported or conflicting filter cases.

