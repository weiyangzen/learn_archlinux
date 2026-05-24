# Research: sources/virtualization-containers/moby/daemon/cluster/listen_addr_others.go

Source group: `group-032400-30ae889c4af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/cluster.go`
- **Purpose:** Core Swarm integration façade (`Cluster`) and lifecycle entry points (`New`, `Start`, `Cleanup`) with concurrency model documentation.
- **Important symbols/configuration:** `Cluster` fields (`mu`, `controlMutex`, `nr`, `configEvent`, `watchStream`, `attachers`), timeouts (`swarmConnectTimeout`, `swarmRequestTimeout`), `defaultRecvSizeForListResponse`, `Config` defaults (`RuntimeRoot`, raft ticks).
- **Dependencies:** Engine backends (`executorpkg` + plugin/image/volume backends), swarmkit node/api clients, libnetwork cluster events.
- **Integration role:** Central gateway used by higher-level cluster operations; exposes node state, manager checks, watch stream, and uniform manager-guarded action helper (`lockedManagerAction`).
- **Risks:** Channel-based APIs marked TODO for multi-caller safety; lock ordering mistakes could deadlock; `Start` logs startup timeout but may continue with partially initialized state.
- **Study notes:** Read this first to understand lock discipline and status semantics before touching any operation file.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/configs.go`
- **Purpose:** Swarm config object CRUD wrappers.
- **Important symbols/configuration:** `GetConfig`, `GetConfigs`, `CreateConfig`, `RemoveConfig`, `UpdateConfig`; list filters via `newListConfigsFilters`; versioned update.
- **Dependencies:** `lockedManagerAction`, `getConfig` helper, `convert` mappers, swarmkit `ControlClient`.
- **Integration role:** Thin API-layer adapter from engine types to swarmkit protobuf requests.
- **Risks:** Update depends on caller-provided `version`; stale version conflicts propagate from swarmkit.
- **Study notes:** Pattern mirrors `secrets.go`; useful template for adding new resource CRUD.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/errors.go`
- **Purpose:** Canonical cluster error messages and typed error wrappers mapping to API semantics.
- **Important symbols/configuration:** `notAllowedError` (`Forbidden`), `notAvailableError` (`Unavailable`), `configError` (`InvalidParameter`), `invalidUnlockKey` (`Unauthorized`), `notLockedError` (`Conflict`).
- **Dependencies:** No imports; relies on interface-based behavior expected by Docker errdefs stack.
- **Integration role:** Shared error vocabulary across init/join/leave/unlock and validation paths.
- **Risks:** Message strings are user-facing contracts; changing text can break UX/tests/scripts.
- **Study notes:** Keep these constants synchronized with CLI expectations and docs.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/filters.go`
- **Purpose:** Parse/validate engine filter args into swarmkit list filter protos.
- **Important symbols/configuration:** `newListNodesFilters`, `newListTasksFilters`, `newListSecretsFilters`, `newListConfigsFilters`; accepted-key maps; enum parsing (`role`, `membership`, `desired-state`); internal `_up-to-date`.
- **Dependencies:** internal `filters.Args`, swarmkit enum maps, `convertKVStringsToMap`.
- **Integration role:** Input sanitation boundary before gRPC list calls.
- **Risks:** Enum parsing is case-normalized but strict; bad values fail request; task filter transform mutates input externally.
- **Study notes:** Compare accepted filter keys with API docs to catch drift.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/filters_test.go`
- **Purpose:** Unit checks for secrets/configs filter validation.
- **Important symbols/configuration:** `TestNewListSecretsFilters`, `TestNewListConfigsFilters`; valid/invalid filter sets.
- **Dependencies:** internal `filters.NewArgs`, filter constructors under test.
- **Integration role:** Guards accepted-key contract and basic parser behavior.
- **Risks:** Coverage is narrow (no nodes/tasks enums, no map content assertions).
- **Study notes:** Extend tests if filter behavior changes, especially enum and transform paths.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/helpers.go`
- **Purpose:** Shared entity lookup/resolution helpers for swarm resources.
- **Important symbols/configuration:** `getNode/getService/getTask/getSecret/getConfig/getNetwork/getVolume/getSwarm`; lookup strategy is full-ID RPC, then name list, then ID-prefix list; ambiguity => `InvalidParameter`, miss => `NotFound`.
- **Dependencies:** swarmkit control client methods, `errdefs`, protobuf `Any` for network appdata.
- **Integration role:** Normalizes ID/name behavior across all CRUD/list APIs.
- **Risks:** “Any error then fallback list” may mask transient `Get*` errors and change failure shape.
- **Study notes:** Important for user-facing ambiguity behavior and consistency.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/listen_addr.go`
- **Purpose:** Address/port resolution and validation for swarm listen/advertise/datapath settings.
- **Important symbols/configuration:** error constants (`errBadListenAddr`, `errMustSpecifyListenAddr`, etc.), `resolveListenAddr`, `resolveAdvertiseAddr`, `resolveDataPathAddr`, `validateDefaultAddrPool`, `getDataPathPort`, `resolveInputIPAddr`, `resolveSystemAddrViaSubnetCheck`.
- **Dependencies:** stdlib networking, `NetworkSubnetsProvider` from `Cluster.Config`.
- **Integration role:** Critical input normalization used by `Init`/`Join`.
- **Risks:** Auto-detection ambiguity across multi-homed hosts; interface with multiple IPs errors out intentionally; subnet-based skipping may hide valid choices.
- **Study notes:** Revisit when debugging swarm init/join failures around addresses.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/listen_addr_linux.go`
- **Purpose:** Linux-specific system-address auto-detection using netlink.
- **Important symbols/configuration:** `resolveSystemAddr` with `nlwrap.LinkList`/`AddrList`; device-type filtering; fallback to subnet-check path when only non-device (e.g., veth in containerized daemon).
- **Dependencies:** `nlwrap`, `vishvananda/netlink`.
- **Integration role:** Preferred autodetection path on Linux before generic fallback.
- **Risks:** Device-type assumptions may miss edge interface setups; multiple global unicast addresses hard-fail.
- **Study notes:** Key file for Linux-only swarm advertise/local IP bugs.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/listen_addr_others.go`
- **Purpose:** Non-Linux fallback for system address resolution.
- **Important symbols/configuration:** `resolveSystemAddr` delegates to `resolveSystemAddrViaSubnetCheck`.
- **Dependencies:** stdlib only.
- **Integration role:** Platform compatibility shim behind build tag.
- **Risks:** Less precise than Linux netlink path on complex networks.
- **Study notes:** Keep behavior parity expectations in mind for cross-platform tests.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/networks.go`
- **Purpose:** Swarm network API + attach/detach orchestration for containers/services.
- **Important symbols/configuration:** `GetNetworks/GetNetworkSummaries/GetNetwork/GetNetworksByName`, `CreateNetwork/RemoveNetwork`, `populateNetworkID`; attachment state machine (`AttachNetwork`, `UpdateAttachment`, `WaitForDetachment`, `DetachNetwork`) using `attachers` map/channels.
- **Dependencies:** swarmkit control + agent resource allocator, convert/netextra helpers, daemon network filter APIs.
- **Integration role:** Bridges manager-side network objects with agent-side runtime attachment flow.
- **Risks:** Attachment map/channel lifecycle is concurrency-sensitive; lost signals/timeouts can leak state or delay detach; relies on manager callback path to deliver `UpdateAttachment`.
- **Study notes:** For network-attach issues, trace `AttachNetwork` -> manager allocation -> `UpdateAttachment`.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/noderunner.go`
- **Purpose:** Long-running supervisor for swarmkit node with restart/backoff and client/socket lifecycle wiring.
- **Important symbols/configuration:** `nodeRunner`, `nodeStartConfig` persistence fields, `Start/start/Stop/State/Ready`, `enableReconnectWatcher`, `handleControlSocketChange`, `watchClusterEvents`, `handleReadyEvent`, `handleNodeExit`.
- **Dependencies:** swarmkit node, container executor, allocator providers, gRPC/status codes, cluster event channel.
- **Integration role:** Operational core beneath `Cluster`; provides live `nodeState` and recovers from failures.
- **Risks:** Reconnect loop/backoff behavior can hide repeated crash causes; shared mutable config (e.g., `joinAddr`, `JoinInProgress`) is subtle; watch stream backpressure depends on bounded channel.
- **Study notes:** Essential for debugging flapping managers/workers and control socket transitions.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/nodes.go`
- **Purpose:** Node list/get/update/remove APIs.
- **Important symbols/configuration:** `GetNodes` filter path, `GetNode`, `UpdateNode` with version, `RemoveNode` with force.
- **Dependencies:** filters builder, helpers, convert, swarmkit control client.
- **Integration role:** Manager-gated node administration endpoints.
- **Risks:** `UpdateNode` creates inner timeout despite outer manager lock timeout, which is fine but can complicate timing diagnostics.
- **Study notes:** Check helper ambiguity behavior when users pass partial node IDs/names.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/secrets.go`
- **Purpose:** Secret CRUD for managed swarm.
- **Important symbols/configuration:** `GetSecret/GetSecrets/CreateSecret/RemoveSecret/UpdateSecret`.
- **Dependencies:** `lockedManagerAction`, `getSecret`, `convert`, list filter builder.
- **Integration role:** Straight-through adapter layer for secret APIs.
- **Risks:** Version conflicts on update; no extra policy checks here (delegated to swarmkit).
- **Study notes:** Structurally parallel to configs; maintain consistency across both.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/services.go`
- **Purpose:** Service list/get/create/update/remove plus service logs subscription and image-digest pinning.
- **Important symbols/configuration:** `GetServices` (mode/runtime/status handling), `CreateService`, `UpdateService` (auth carry-forward, rollback option), `ServiceLogs`, `convertSelector`, `imageWithDigestString`, `digestWarning`.
- **Dependencies:** swarmkit control/logs clients, auth decode, distribution reference parsing, image backend repos/manifests, convert helpers, backend log types.
- **Integration role:** Most feature-rich cluster resource path; combines validation, conversion, registry interaction, and streaming.
- **Risks:** Registry lookups can timeout and mutate context flow; auth-source logic in update is easy to regress; log stream goroutine must honor context to avoid leaks.
- **Study notes:** High-value review target for behavioral regressions and API compatibility.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/swarm.go`
- **Purpose:** Top-level swarm lifecycle/state APIs: init/join/inspect/update/unlock/leave/info/status.
- **Important symbols/configuration:** `Init`, `Join`, `Leave`, `UnlockSwarm`, `Info`, `Status`, request validators, `initClusterSpec`, quorum safety checks.
- **Dependencies:** address resolvers, nodeRunner, swarmkit control/CA APIs, backend container cleanup, opts TCP parsing.
- **Integration role:** Orchestrates all cluster state transitions and user-facing guardrails.
- **Risks:** `validateAddr` intentionally ignores parse errors in one path (commented TODO), which may permit odd input; leave/unlock paths are lock- and state-sensitive; force flags bypass protections.
- **Study notes:** Primary file for control-plane behavior and user-facing error semantics.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/tasks.go`
- **Purpose:** Task list/get APIs with filter transformation.
- **Important symbols/configuration:** `GetTasks`, `GetTask`; `filterTransform` resolves service/node filters to IDs and defaults runtime to container/empty.
- **Dependencies:** helpers (`getService`, `getNode`, `getTask`), filters builder, convert.
- **Integration role:** Task-query endpoint with API-compatible filter semantics.
- **Risks:** In-place mutation of `options.Filters` could surprise callers if reused.
- **Study notes:** Runtime defaulting behavior is easy to miss when investigating “missing” non-container tasks.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/utils.go`
- **Purpose:** Small shared utilities and persistent swarm state management.
- **Important symbols/configuration:** `convertKVStringsToMap`, `loadPersistentState`, `savePersistentState` (atomic writer), `clearPersistentState`, quorum helpers (`removingManagerCausesLossOfQuorum`, `isLastManager`).
- **Dependencies:** filesystem/json + `atomicwriter`.
- **Integration role:** Persistence glue for node restart/rejoin behavior and common map conversion.
- **Risks:** `clearPersistentState` removes all contents under swarm root; must be used carefully; map conversion allows key-only labels (`value=""`) by design.
- **Study notes:** Persistence logic directly impacts daemon restart recovery and join continuation.

## FILE: `sources/virtualization-containers/moby/daemon/cluster/volumes.go`
- **Purpose:** Swarm volume CRUD/update operations.
- **Important symbols/configuration:** `GetVolume/GetVolumes/CreateVolume/RemoveVolume/UpdateVolume`; update currently only adjusts availability mapping.
- **Dependencies:** swarmkit control client, convert volume mappers, containerd errdefs for force-delete not-found behavior.
- **Integration role:** Cluster volume management endpoint adapter.
- **Risks:** `UpdateVolume` sends `VolumeID: nameOrID` (not resolved ID), which may rely on server-side flexibility; post-create fetch failure is wrapped as system error.
- **Study notes:** Verify identifier expectations for `UpdateVolume` in swarmkit API when troubleshooting updates.

