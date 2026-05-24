# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/role_manager.go

Source group: `group-033794-6b036a1d7bc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/apihooks.go`
- **Purpose**: Bridges control API network read paths to optional network-allocator hooks so allocator-specific metadata can be attached/decoded when returning `api.Network` objects.
- **Important symbols/config**:
  - `Manager.networkAllocator()`: mutex-protected accessor for `m.allocator.NetworkAllocator()`.
  - `OnGetNetwork(...)`: single-network hook passthrough.
  - `OnListNetworks(...)`: applies same hook over a slice.
  - Type assertion target: `networkallocator.OnGetNetworker`.
- **Dependencies**: `api.Network`, `networkallocator.NetworkAllocator`/`OnGetNetworker`, manager’s internal `allocator` field and `mu`.
- **Integration role**: `Manager` is assigned as `baseControlAPI.NetworkHooks` in `manager.go`, so network GET/LIST operations can enrich network objects via allocator logic.
- **Risks**:
  - Silent no-op if allocator is nil or does not implement `OnGetNetworker` (feature capability depends on concrete allocator).
  - `OnListNetworks` aborts on first per-item hook error.
- **Study notes**: Follow implementations of `OnGetNetworker` in allocator backends to understand what `appdataTypeURL/appdata` carry.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/deks.go`
- **Purpose**: Manages raft DEK lifecycle in TLS key PEM headers: serialization/encryption, KEK rotation handling, pending DEK generation, and rotation signaling.
- **Important symbols/config**:
  - PEM header keys: `raft-dek`, `raft-dek-pending`, `raft-dek-needs-rotation`.
  - `RaftDEKData` embeds `raft.EncryptionKeys` (`CurrentDEK`, `PendingDEK`), plus `NeedsRotation`, `FIPS`.
  - `compareKEKs(...)`: KEK version/value gate for rotation decisions.
  - `RaftDEKManager`: `kw ca.KeyWriter`, `rotationCh`, `FIPS`.
  - `MaybeUpdateKEK`, `GetKeys`, `UpdateKeys`, `NeedsRotation`.
  - `encodePEMHeaderValue` / `decodePEMHeaderValue` use `encryption.Defaults(kek,fips)` and base64.
- **Dependencies**: `ca` key/header interfaces and `KEKData`, `raft.EncryptionKeys`, `encryption` package, subtle constant-time compare.
- **Integration role**: Constructed in `Manager.New` and passed as raft `KeyRotator`; reacts to cluster unlock-key (KEK) changes and drives DEK rotation workflow for raft data-at-rest.
- **Risks**:
  - `GetKeys` returns original keys on any update/read error (fail-safe but can mask rotation failures unless logged elsewhere).
  - `rotationCh` is buffered size 1; repeated unread notifications could block sender if unlocked→locked were triggered again.
  - Header/data type mismatch (`errNotUsingRaftDEKData`) can disable rotation if key writer state changes unexpectedly.
- **Study notes**: Trace `KeyWriter.ViewAndUpdateHeaders`/`ViewAndRotateKEK` semantics to confirm atomicity and persistence guarantees.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/dirty.go`
- **Purpose**: Detects whether raft state is “dirty” (contains user/operational objects beyond bootstrap baseline).
- **Important symbols/config**:
  - `Manager.IsStateDirty()`.
  - Uses `MemoryStore().Save` to snapshot `api.StoreSnapshot`.
  - Baseline exceptions: local node ID, cluster org ID, and `Networks` slice.
  - Reflection whitelist approach over all `StoreSnapshot` slice fields.
- **Dependencies**: `api.StoreSnapshot`, `store.MemoryStore`, manager TLS creds (`NodeID`, `Organization`), `reflect`.
- **Integration role**: Utility for workflows that need to know if state is pristine vs modified (e.g., recovery/cluster bootstrap decisions).
- **Risks**:
  - Panics if `StoreSnapshot` gains a non-slice field (intentional strictness, but brittle to upstream struct changes).
  - Behavior intentionally allows networks; this is looser than the top comment wording and may surprise readers.
- **Study notes**: Validate expected “clean” state assumptions against actual bootstrap objects (ingress/predefined networks).

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/doc.go`
- **Purpose**: Package doc stub only (`package manager`), no functional code.
- **Dependencies/Integration**: None directly; just anchors package-level docs if added later.
- **Risks**: None.
- **Study notes**: Real package behavior is in `manager.go` and subsystem files.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/manager.go`
- **Purpose**: Core manager lifecycle and orchestration: config, bootstrap, gRPC wiring, raft startup, leadership transitions, subsystem start/stop, and cluster object initialization.
- **Important symbols/config**:
  - `Config`: security, control/remote API bind settings, raft join/new-cluster knobs, autolock/unlock key, FIPS, network config/provider.
  - `Manager` struct: owns raft node, gRPC servers, subsystem instances, listeners, lifecycle locks/channels.
  - `New(...)`: creates state dirs, raft node, DEK manager, servers/listeners, bind endpoints.
  - `Run(...)`: auth setup, API/proxy registration, start listeners, join/start raft, wait leader/cluster, watch cluster updates.
  - Leadership paths: `handleLeadershipEvents`, `becomeLeader`, `becomeFollower`.
  - Shutdown path: `Stop(...)` with graceful+forced timeout.
  - KEK flow: `watchForClusterChanges` + `updateKEK`.
  - Cluster/node/network bootstrap helpers: `defaultClusterObject`, `managerNode`, `newIngressNetwork`, `newPredefinedNetwork`.
- **Dependencies**: broad SwarmKit subsystems (`raft`, `store`, `allocator`, orchestrators, scheduler, dispatcher, CA, logbroker, watch, CSI, keymanager), gRPC, TLS, metrics, auth wrappers/proxies.
- **Integration role**: Central composition root for manager node behavior; binds control plane RPCs to raft-backed state and leader-only controllers.
- **Risks**:
  - In `becomeLeader`, condition `if err != nil && (err != store.ErrExist || err != store.ErrNameConflict)` is logically always true for non-nil `err`; likely over-logs expected create conflicts.
  - Many subsystem goroutines log errors but don’t trigger coordinated fail-fast; partial degradation possible.
  - Local proxy auth bypass is intentional for trusted local socket; correctness depends on strict local transport trust boundary.
- **Study notes**: Best next read is API server handlers (`controlapi`, `resourceapi`) and raft proxy wrappers to map request paths to leader/follower behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/role_manager.go`
- **Purpose**: Reconciles node desired roles with raft membership, handling promotions, demotions, and deleted-node eviction with periodic retries.
- **Important symbols/config**:
  - Retry timing: `roleReconcileInterval = 5s`, `removalTimeout = 5s`.
  - Queues: `pendingReconciliation` (role changes), `pendingRemoval` (deleted nodes).
  - Main loop: `Run(...)` with `ViewAndWatch` on `EventUpdateNode` / `EventDeleteNode` plus ticker retries.
  - Actions: `reconcileRole`, `evictRemovedNode`, `removeMember`.
  - Quorum/leadership safety: `raft.CanRemoveMember`, self-demotion leadership transfer.
- **Dependencies**: raft membership APIs, memory store transactions/watcher, node role fields in `api.Node`, clock abstraction (testability).
- **Integration role**: Leader-side controller started in `becomeLeader`, stopped in `becomeFollower`; enforces consistency between store intent and raft cluster topology.
- **Risks**:
  - Retry is periodic and best-effort; prolonged quorum issues can leave nodes pending.
  - Eventual consistency windows: node role and raft membership may temporarily diverge.
  - Shared maps are unguarded but currently single-goroutine accessed within `Run`; future concurrent access changes would require synchronization.
- **Study notes**: Compare with control-plane role update endpoints to see how desired role transitions are initiated and validated before this reconciler runs.

