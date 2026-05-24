# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/allocator_test_suite_linux.go

Source group: `group-033795-a92684d1ec74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/allocator.go`
- **Purpose**: Defines the top-level allocator runtime loop, lifecycle (`New`, `Run`, `Stop`), event watch wiring, and cross-allocator task voting (`taskBallot`) used before moving tasks to `PENDING`.
- **Important symbols/config**:
  - `Allocator` holds `store`, `taskBallot`, `netCtx`, stop/done channels, and `nwkAllocator`.
  - `allocActor` abstracts one allocator “lane” (`init`, `action`, `taskVoter`); currently only network allocator is registered.
  - `taskAllocateVote(voter, taskID)` enforces “all registered voters must vote” semantics.
- **Dependencies**: `state.Watch` over `store.MemoryStore` watch queue; Swarm `api` events; pluggable `networkallocator.NetworkAllocator`.
- **Integration role**: Orchestrator/glue layer between store event stream and per-domain allocators.
- **Risks**:
  - `Stop()` closes `stopChan`; calling twice would panic.
  - `taskBallot.votes` appears unbounded (no cleanup in this file), potential long-run growth unless cleaned elsewhere.
  - Event handling is single-threaded per actor loop; slow handlers can delay subsequent events.
- **Study notes**: Read with `network.go` to see where task votes are consumed and when tasks become `PENDING`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/allocator_test_suite.go`
- **Purpose**: Comprehensive behavioral regression suite for allocator restore/allocation/deallocation flows across networks, tasks, services, nodes, ports, and restart/leader-change scenarios.
- **Important symbols/config**:
  - `RunAllocatorTests` sets test `retryInterval` to `5ms` to accelerate retry paths.
  - `testSuite.startAllocator` runs allocator in background and synchronously checks `Run` error on stop (race-safe with test lifecycle).
  - Watch helpers (`watchTask`, `watchService`, `watchNetwork`, `watchNode`) assert event-driven eventual state with timeout polarity (`expectTimeout`).
  - Validators: `isValidTask` (expects `TaskStatePending`), `isValidNetwork`, `isValidNode`, endpoint/subnet checks.
- **Dependencies**: `store.MemoryStore`, `state.Watch`, `testify/suite`, `assert`, `require`, allocator package internals.
- **Integration role**: Acts as executable spec for allocator contracts:
  - Restoring preallocated state on startup.
  - Retrying unallocated objects after conflicts resolve.
  - Node attachment lifecycle based on task placement.
  - Service port/VIP consistency and determinism.
- **Risks**:
  - Timeout-based assertions can be flaky under heavy load/slow CI.
  - Some tests rely on ordering assumptions (lexical task IDs, expected watch sequence).
  - Large scope means failures may need deep triage across network/service/task interactions.
- **Study notes**: Start with `TestAllocator`, `TestNodeAllocator`, `TestServicePortAllocationIsRepeatable`; then read helper watchers to understand event expectations.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/allocator_test_suite_linux.go`
- **Purpose**: Linux-specific check that node-local/predefined networks still end up with non-nil `IPAM`.
- **Important symbols/config**: `TestIPAMNotNil` creates ingress + node-local bridge/macvlan networks and verifies three network update events then asserts `ps.IPAM` and `sn.IPAM` are non-nil.
- **Dependencies**: same store/watch/test stack as main suite.
- **Integration role**: Guards platform-specific behavior around network object normalization/allocation side effects.
- **Risks**: Event-count expectation (`watchNetwork` called 3 times) may be sensitive if allocator event emission behavior changes.
- **Study notes**: Pair with `isValidNetwork` logic in main suite to understand why this separate assertion exists.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/doc.go`
- **Purpose**: Package-level design note: allocator is multi-process/concurrent with minimal coordination; primary coordination point is task transition to `PENDING` via `taskBallot`.
- **Important symbols/config**: Conceptual contract around registered voters and per-task voting completion.
- **Dependencies**: Documentation only.
- **Integration role**: High-level architecture guide for reading `allocator.go` + per-resource allocators.
- **Risks**: Can drift from implementation if additional allocator actors/voters are introduced.
- **Study notes**: Treat as intent; verify against current actor list in `Allocator.Run`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/network.go`
- **Purpose**: Core allocation engine for network-related resources: networks, services, tasks, node attachments, init/restore sequencing, retries, and commit/rollback behavior.
- **Important symbols/config**:
  - Constants/errors: `networkVoter`, `allocatedStatusMessage`, `ErrNoIngress`, `errNoChanges`, `retryInterval`.
  - `networkContext`: in-memory allocator state (ingress pointer, port allocator, pending/unallocated sets, retry/deallocation flags).
  - Init flow `doNetworkInit`: restore allocated state first (`existingOnly=true`), then allocate remaining objects (`false`) across networks/nodes/services/tasks.
  - Event dispatcher `doNetworkAlloc`: handles create/update/delete for network/service/node/task + `state.EventCommit` retry cycle.
  - Task path: `taskCreateNetworkAttachments` -> `allocateTask` -> vote -> `TaskStatePending`.
  - Node path: `getNodeNetworks`, `allocateNode`, `reallocateNode`, attachment prune/deallocate logic.
  - Commit functions handle `store.ErrSequenceConflict` merge logic and rollback deallocation where feasible.
- **Dependencies**: `networkallocator.NetworkAllocator`, `portAllocator`, store batch transactions, watch events, logging, protobuf timestamp helper.
- **Integration role**: Main reconciliation loop translating desired state + current store state into allocated runtime network state.
- **Risks**:
  - Retry model is event/interval/deallocation-triggered; prolonged failures may delay convergence.
  - In-memory unallocated maps depend on process lifetime; restart correctness relies on restore logic.
  - Sequence-conflict merge paths update selective fields; subtle drift possible if schema evolves.
  - `deallocateNodeAttachments` logs missing attachment as error even if state races remove it earlier.
- **Study notes**: Follow this order: `doNetworkInit` -> `doNetworkAlloc` -> `procTasksNetwork`; then deep-dive `allocateService` and `allocateNode` for most edge cases.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/portallocator.go`
- **Purpose**: Manages service published-port allocation/deallocation and reconciliation between desired spec and runtime endpoint state.
- **Important symbols/config**:
  - Port ranges:
    - Dynamic: `30000-32767`
    - Master tracking: `1-65535`
  - `portAllocator` holds per-protocol `portSpace` (`TCP/UDP/SCTP`) with two IDMs:
    - `dynamicPortSpace` for auto-assigned ports
    - `masterPortSpace` for global uniqueness
  - `reconcilePortConfigs` preserves sticky dynamic allocations where possible while respecting explicit spec changes.
  - `hostPublishPortsNeedUpdate` + `updatePortsInHostPublishMode` (in `network.go`) cover host publish-mode updates.
  - `isPortsAllocatedOnInit` validates whether restart state is already fully allocated.
- **Dependencies**: Swarm `api.PortConfig`, internal `idm` allocator.
- **Integration role**: Service allocation subcomponent used by `networkContext.allocateService/deallocateService`.
- **Risks**:
  - Correctness depends on careful ordering (user-defined before dynamic in reconciliation/deletion).
  - Port state mismatches across spec/runtime can trigger deallocate/reallocate churn.
  - IDM exhaustion/collision errors bubble up and stall service allocation until retried.
- **Study notes**: Read `reconcilePortConfigs`, `serviceAllocatePorts`, and `isPortsAllocatedOnInit` together; they encode most subtle behavior.

