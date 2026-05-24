# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go

Source group: `group-037711-677c086b574d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/channel.go`
- **Purpose:** Defines `Channel` entity data model plus lifecycle/deletion logic and `ChannelMetrics` (connectivity, target, call counters, timestamps) for channelz tracking.
- **Important symbols/config:**
  - `Channel` fields: `ID`, `RefName`, `Parent`, child maps (`nestedChans`, `subChans`), `trace`, `traceRefCount`, `closeCalled`.
  - `ChannelMetrics` uses `atomic.Pointer`/`atomic.Int64` for lock-free reads/writes.
  - Deletion pipeline: `triggerDelete()` -> `deleteSelfIfReady()` -> `deleteSelfFromTree()` + `deleteSelfFromMap()`.
- **Dependencies:** Global `db` (`channelMap`) lock for map snapshots and deletion; `connectivity.State`; `ChannelTrace`.
- **Integration role:** Core client-channel node in channelz relation tree; parent of subchannels/nested channels; participates in trace reference counting to prevent premature trace deletion.
- **Risks/edge cases:** 
  - `deleteSelfFromTree()` depends on child maps being empty and `closeCalled`; races rely on global lock discipline in callers.
  - `traceRefCount` correctness is critical; imbalance can leak channel entries or delete too early.
- **Study notes:** Compare this deletion logic with `SubChannel` for symmetry; track where `incrTraceRefCount/decrTraceRefCount` are called (`traceEvent`/trace eviction).

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/channelmap.go`
- **Purpose:** Implements in-memory channelz database (`channelMap`) and global tree/map operations: add/remove/find/paginate/trace propagation.
- **Important symbols/config:**
  - `entry` interface defines lifecycle contracts used by all entity types.
  - `channelMap` stores `channels`, `subChannels`, `sockets`, `servers`, `topLevelChannels` under `sync.RWMutex`.
  - Pagination APIs: `getTopChannels`, `getServers`, `getServerSockets` sorted by ID with `EntriesPerPage`.
  - `traceEvent()` appends child trace and optional parent trace reference; increments child trace refcount when parent references child.
  - `dummyEntry` absorbs missing-entity races with logging.
- **Dependencies:** `sort`, `time`, logger, per-entity implementations (`Channel`, `SubChannel`, `Server`, `Socket`).
- **Integration role:** Central coordinator for registration/removal and cross-entity trace reference maintenance.
- **Risks/edge cases:**
  - Locking contract is split between locked/unlocked methods; misuse can race or deadlock.
  - `addSocket` does `s.Parent.(entry)` type assertion; invalid parent type would panic.
  - Missing parents are tolerated/logged, so tree consistency is best-effort under races.
- **Study notes:** Verify all callers respect “must hold `c.mu`” comments, especially around `decrTraceRefCount` and `deleteEntry`.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/funcs.go`
- **Purpose:** Public/internal package API surface for turning channelz on/off, registering/removing entities, querying entities, and generating IDs.
- **Important symbols/config:**
  - Global state: `db`, `IDGen`, `EntriesPerPage`, `curState`.
  - Feature gate: `TurnOn()`, `IsOn()`, and test hook via `internal.ChannelzTurnOffForTesting`.
  - Registration functions allocate IDs even when channelz is off, but may return minimally populated entities.
- **Dependencies:** `atomic`, `time`, `google.golang.org/grpc/internal` test hook.
- **Integration role:** Entry point used by gRPC internals to populate channelz graph and metrics.
- **Risks/edge cases:**
  - Behavior differs when off: entities may exist in caller but not in DB (important for callers expecting retrievability).
  - `RegisterSubChannel` assumes non-nil `parent` when on (`parent.ID` access).
- **Study notes:** Map how caller code updates metrics after registration; inspect tests around off/on transitions and ID stability.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/logging.go`
- **Purpose:** Convenience wrappers (`Info/Warning/Error` and `*f`) that both log and emit channel trace events.
- **Important symbols/config:** Each wrapper delegates to `AddTraceEvent` with severity mapping (`CtInfo`, `CtWarning`, `CtError`) and depth offset `1`.
- **Dependencies:** `grpclog.DepthLoggerV2`, `fmt`, `AddTraceEvent`.
- **Integration role:** Standardizes channelz-aware logging for entities so operational logs and trace history stay aligned.
- **Risks/edge cases:** Incorrect logger depth usage could affect callsite attribution; severity mismatch would affect trace semantics.
- **Study notes:** Confirm upstream callsites consistently pass the right entity (`e`) so trace links to intended node.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/server.go`
- **Purpose:** Defines `Server` entity and `ServerMetrics`; handles server child socket tracking and deletion lifecycle.
- **Important symbols/config:**
  - Child partitions: `sockets` (normal) vs `listenSockets` (listening).
  - `deleteSelfIfReady()` removes server when `closeCalled` and no child sockets remain.
  - `ServerMetrics` uses atomic counters/timestamps; helper constructors/copy methods are test-oriented.
- **Dependencies:** `channelMap` pointer `cm`, global `db` for snapshot method, `SocketType` values.
- **Integration role:** Root-like node for server-side channelz hierarchy and server call metrics.
- **Risks/edge cases:** Requires `cm` set during registration; manual construction without registration would break deletion path (`s.cm.deleteEntry`).
- **Study notes:** Compare server socket ownership semantics against socket `triggerDelete()` for cascade behavior.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/socket.go`
- **Purpose:** Defines `Socket` entity plus persistent/ephemeral socket metrics and socket metadata (addresses, options, security).
- **Important symbols/config:**
  - `SocketMetrics` atomic counters for streams/messages/keepalive/timestamps.
  - `EphemeralMetrics func() *EphemeralSocketMetrics` allows live window data outside channelz storage.
  - `SocketType` constants: `NormalSocket`, `ListenSocket`.
  - `triggerDelete()` immediately deletes socket entry and removes from parent child map.
- **Dependencies:** `net.Addr`, `credentials.ChannelzSecurityValue`, `channelMap`, parent `Entity` cast to `entry`.
- **Integration role:** Leaf entity for transport-level observability under `Server` or `SubChannel`.
- **Risks/edge cases:**
  - Parent must implement `entry`; otherwise `ls.Parent.(entry)` panics.
  - `addChild/deleteChild/deleteSelfIfReady` log errors because sockets are leaves; misuse indicates logic bug upstream.
- **Study notes:** Track constructors/callers to ensure immutable metadata fields are set once and consistent with socket type.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/subchannel.go`
- **Purpose:** Defines `SubChannel` entity with socket children, trace, metrics, and two-phase deletion similar to `Channel`.
- **Important symbols/config:**
  - Fields: `parent *Channel`, `sockets`, `trace`, `traceRefCount`, `closeCalled`.
  - Child acceptance restricted to normal sockets in `addChild`.
  - Deletion path mirrors channel: tree removal then map removal only when `traceRefCount==0`.
- **Dependencies:** Global `db`, `ChannelTrace`, atomic ops.
- **Integration role:** Intermediate node between channel and transport sockets in client-side hierarchy.
- **Risks/edge cases:** `parent` assumed non-nil (`getParentID`, `String`, `deleteSelfFromTree`); trace refcount imbalance can stall deletion.
- **Study notes:** Validate symmetry with `Channel` for future bug triage; refcount changes originate from trace parent-reference behavior.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/syscall_linux.go`
- **Purpose:** Linux-specific socket option extraction for channelz (`SO_LINGER`, recv/send timeouts, `TCP_INFO`).
- **Important symbols/config:**
  - `SocketOptionData` holds optional pointers to retrieved kernel structs.
  - `Getsockopt(fd uintptr)` intended for `syscall.RawConn.Control`.
  - `GetSocketOption(socket any)` requires `syscall.Conn`; returns `nil` if unsupported/unavailable.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`.
- **Integration role:** Enriches socket diagnostic metadata in channelz on Linux.
- **Risks/edge cases:** Partial population is normal (individual getsockopt failures ignored); callers must handle nil/partial fields safely.
- **Study notes:** Check where `GetSocketOption` result is surfaced/serialized to ensure nil-pointer-safe output paths.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go`
- **Purpose:** Non-Linux stub implementation for socket options.
- **Important symbols/config:**
  - Empty `SocketOptionData`.
  - `Getsockopt` logs one-time warning via `sync.Once`.
  - `GetSocketOption` always returns `nil`.
- **Dependencies:** `sync`, package logger.
- **Integration role:** Preserves cross-platform build compatibility with explicit “unsupported” behavior.
- **Risks/edge cases:** Feature gap on non-Linux; code consuming socket options must tolerate absent data.
- **Study notes:** Confirm UI/API layers do not assume Linux-only fields exist.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/channelz/trace.go`
- **Purpose:** Implements channel/subchannel trace storage, severity/ref enums, max-entry retention, and log+trace ingestion (`AddTraceEvent`).
- **Important symbols/config:**
  - `maxTraceEntry` (default 30) configurable via `SetMaxTraceEntry`; `0` disables tracing.
  - `ChannelTrace.append` evicts oldest event when full; if evicted event references another entity, decrements that entity’s trace refcount asynchronously.
  - `ChannelTrace.clear` decrements refcounts for all referenced events (expects map lock already held).
  - `TraceEvent` supports optional `Parent` event, enabling parent trace linkage.
- **Dependencies:** `grpclog`, `sync`, `atomic`, `time`, global `db`.
- **Integration role:** Core causal-history mechanism tying entity events together while protecting referenced traces from deletion.
- **Risks/edge cases:**
  - Mixed locking model (`ChannelTrace.mu` + `channelMap.mu`) plus async goroutine refcount updates requires careful deadlock/race reasoning.
  - `AddTraceEvent` always logs, but only stores trace when channelz on and max entries > 0.
- **Study notes:** High-value area for concurrency audits; specifically inspect lock ordering and refcount lifecycle across eviction, clear, and entity deletion.

