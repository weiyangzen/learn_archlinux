# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/dispatcher/assignments.go

Source group: `group-033800-2a2d536e706b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `assignments.go` (manager/dispatcher)
**Purpose**
- Maintains per-node assignment state (`assignmentSet`) and computes incremental/full `api.AssignmentChange` messages for tasks, secrets, configs, and volumes.
- Tracks dependency fan-out so shared resources are assigned once and removed only when last consumer disappears.

**Important symbols / configuration**
- `typeAndID`: composite key `(ResourceType, ID)` for maps.
- `assignmentSet`: core state holder (`tasksMap`, `volumesMap`, `tasksUsingDependency`, `changes`, `nodeID`, `dp`).
- `addOrUpdateTask` / `removeTask`: task lifecycle hooks that also add/release dependencies.
- `addOrUpdateVolume` / `removeVolume`: node-specific volume assignment handling using `PublishStatus`.
- `secret(...)`: fetches raft-stored secret or resolves external-driver secret; validates payload; returns `doNotReuse` to trigger task-scoped secret IDs via `identity.CombineTwoIDs`.

**Dependencies**
- SwarmKit API/types: `api`, `equality`, `validation`.
- Store reads: `store.GetTask/GetSecret/GetConfig/GetVolume`.
- Secret driver integration: `drivers.DriverProvider`.
- Logging: `log`, `logrus`.

**Integration role**
- Used by `Dispatcher.Assignments` stream loop to build `COMPLETE` and `INCREMENTAL` assignment messages.
- Bridges scheduler/orchestrator task state with agent-consumable assignment payloads.
- Encodes resource dedup + reference counting behavior across tasks and volume secret usage.

**Risks**
- `assignSecret(..., t=nil)` is intentionally used for volume secrets; driver-backed secrets may fail or behave unexpectedly without task context (code comment acknowledges limitation).
- Dependency tracking map is shared for tasks and volumes keyed by ID strings; collision is assumed astronomically unlikely, but model relies on that invariant.
- For `doNotReuse` secrets, rewritten task-specific IDs complicate release semantics and auditing if consumers assume original secret IDs.
- `message()` iterates map order; change ordering is non-deterministic.

**Study notes**
- Dependency tracking is reference-count style: add in `addTaskDependencies`/volume path, remove through `releaseDependency`.
- Task updates suppress noisy resends via `equality.TasksEqualStable`, except for low states where agent still needs updates.
- Volume assignment message uses `api.VolumeAssignment` (node-specific publish context), not raw `api.Volume`.

---

## `dispatcher.go` (manager/dispatcher)
**Purpose**
- Implements Swarm dispatcher control plane: node session lifecycle, heartbeats, task/assignment streaming, and batched persistence of node/task/volume status updates.

**Important symbols / configuration**
- Timing/batching constants: `DefaultHeartBeatPeriod`, `maxBatchItems`, `maxBatchInterval`, `modificationBatchLimit`, `batchingWaitTime`, `defaultNodeDownPeriod`.
- `Dispatcher` struct: concurrency gates (`mu`, `rpcRW`), runtime maps/queues, stores, node stores (`nodes`, `downNodes`), update buffers.
- `Run` / `Stop`: startup, watchers, update loop, coordinated shutdown.
- RPC handlers: `Session`, `Heartbeat`, `Tasks`, `Assignments`, `UpdateTaskStatus`, `UpdateVolumeStatus`.
- `processUpdates`: drains buffered updates and commits batch transactions.

**Dependencies**
- Store/watch/event system: `store`, `watch`, `github.com/docker/go-events`.
- Security/identity: `ca.RemoteNode`, TLS node ID (`securityConfig.ClientTLSCreds.NodeID()`).
- API/equality/protobuf/time: `api`, `equality`, `ptypes`, `gogotypes`.
- Driver provider passthrough for assignment secret resolution (`dp`).
- Metrics: `go-metrics` timer for NEW→RUNNING scheduling delay.

**Integration role**
- Central manager-side gRPC service connecting workers to cluster state.
- Converts worker-reported status into raft store updates and broadcasts manager/CA/network key updates via session stream.
- Feeds assignment computation by coupling with `assignmentSet` from `assignments.go`.

**Risks**
- In `processUpdates` volume branch: if `store.GetVolume` returns `nil`, code logs error but still dereferences `volume.PublishStatus` and later updates volume; this is a likely nil-pointer panic path.
- `markNodeReady` waits on `processUpdatesCond`; shutdown ordering is carefully handled, but any missed broadcast/ordering regression can deadlock registration/session flows.
- Quadratic loop noted in code (`unpublishedVolumes` x `PublishStatus`) may degrade with larger node/volume counts.
- Multiple background watchers + mutable shared fields (`lastSeenManagers`, keys, cert) rely on lock discipline; regressions here could produce stale session messages.

**Study notes**
- Session model: node must present valid `(nodeID, sessionID)`; re-registration rotates session IDs and invalidates old streams.
- Dispatcher intentionally batches writes for throughput and wakes blocked registration waiters after commit via `processUpdatesCond.Broadcast()`.
- `Assignments` stream sends initial `COMPLETE`, then batched `INCREMENTAL` deltas keyed by sequence (`AppliesTo` / `ResultsIn` chain).

---

## `nodes.go` (manager/dispatcher)
**Purpose**
- In-memory registry of active dispatcher node sessions and heartbeat expirations (`nodeStore` + `registeredNode`).

**Important symbols / configuration**
- `registeredNode`: `SessionID`, `Heartbeat`, registration timestamp/attempts, `Disconnect` channel.
- `nodeStore` fields: heartbeat period chooser, grace multipliers (`normal`, `unknown`), rate-limit period, map of nodes.
- `rateLimitCount = 3`: max rapid registration attempts before `Unavailable`.
- Core methods: `Add`, `AddUnknown`, `GetWithSession`, `Heartbeat`, `Delete`, `Disconnect`, `Clean`, `updatePeriod`.

**Dependencies**
- Heartbeat helper: `manager/dispatcher/heartbeat`.
- Session ID generation: `identity.NewID`.
- gRPC status/codes for consistent RPC errors.

**Integration role**
- Used by dispatcher RPCs to validate sessions, manage heartbeat liveness, and trigger disconnect/expiry behavior.
- Serves as local, non-raft session authority distinct from persisted node objects.

**Risks**
- `Disconnect` closes channel directly; repeated calls for same node without replacement would panic, so correctness depends on current call patterns.
- `CheckRateLimit` only applies if node already exists in `nodeStore`; behavior depends on lifecycle timing between store membership and registration attempts.
- Heartbeat period/grace updates are global on `updatePeriod`; in-flight nodes immediately inherit new timing behavior, which may affect sensitivity.

**Study notes**
- Unknown-state nodes get a longer grace window (`*2`) than normal nodes.
- `GetWithSession` delegates to `registeredNode.checkSessionID`, enforcing stream invalidation when session rotates.

---

## `period.go` (manager/dispatcher)
**Purpose**
- Provides randomized heartbeat period selection with jitter (`periodChooser`) to avoid synchronized heartbeats.

**Important symbols / configuration**
- `periodChooser{period, epsilon, rand}`.
- `newPeriodChooser(period, eps)` seeds an RNG with `time.Now().UnixNano()`.
- `Choose()` returns `period ± epsilon` random adjustment.

**Dependencies**
- Standard library `math/rand`, `time`.

**Integration role**
- Used by `nodeStore` to set heartbeat response periods and timeout windows.

**Risks**
- `Choose()` currently calls package-level `rand.Int63n(...)` instead of `pc.rand.Int63n(...)`; this bypasses the struct RNG, reducing determinism of encapsulation and making the `rand` field effectively unused.
- No explicit synchronization inside `periodChooser`; safe today because package-level `rand` funcs are concurrency-safe, but intended per-instance RNG usage would require locking if shared across goroutines.

**Study notes**
- Jitter range is symmetric in `[-epsilon, +epsilon)`.
- If `epsilon <= 0`, chooser returns fixed `period`.

