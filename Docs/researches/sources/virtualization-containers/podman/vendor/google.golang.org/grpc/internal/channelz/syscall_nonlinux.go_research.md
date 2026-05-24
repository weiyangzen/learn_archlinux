# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go

Source group: `group-035955-11804ee08828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `channel.go`
- **Purpose**: Defines `Channel` entity state for channelz, including hierarchy links, lifecycle/delete logic, trace retention, and per-channel metrics.
- **Important symbols/config**:
  - `Channel` fields: `ID`, `RefName`, `Parent`, `nestedChans`, `subChans`, `trace`, `traceRefCount`, `closeCalled`.
  - `ChannelMetrics` atomics: `State`, `Target`, call counters, `LastCallStartedTimestamp`.
  - Lifecycle methods: `triggerDelete()`, `deleteSelfFromTree()`, `deleteSelfFromMap()`, `deleteSelfIfReady()`.
  - Test helpers: `CopyFrom`, `Equal`, `NewChannelMetricForTesting`.
- **Dependencies**: `connectivity.State`, global `db` lock/map from `channelmap.go`, `ChannelTrace` from `trace.go`, atomics.
- **Integration role**: Concrete `entry` implementation used by registration/query/deletion APIs in `funcs.go`; participates in parent/child graph and trace-reference GC protocol.
- **Risks**:
  - Deletion relies on strict ordering (`tree` then `map`) and `traceRefCount`; misuse can leak entries or delete too early.
  - Maps are protected via global `db.mu`; direct unsynchronized access elsewhere would race.
- **Study notes**: `traceRefCount` is the key coupling to `trace.go`; channel object can outlive closure until all referencing trace events roll off/clear.

## `channelmap.go`
- **Purpose**: Central in-memory database (`channelMap`) for all channelz entities and graph relationships, with global synchronization and pagination/query helpers.
- **Important symbols/config**:
  - `entry` interface defines lifecycle contract for all entity types.
  - `channelMap` maps: `channels`, `subChannels`, `sockets`, `servers`, `topLevelChannels`.
  - Add/remove paths: `addChannel`, `addSubChannel`, `addServer`, `addSocket`, `removeEntry`, `deleteEntry`.
  - Trace plumbing: `traceEvent`, `decrTraceRefCount`, `tracedChannel`.
  - Paging/sorting: `getTopChannels`, `getServers`, `getServerSockets`, `int64Slice`.
  - `dummyEntry` for missing/racy parent-child cases.
- **Dependencies**: `sync.RWMutex`, `sort`, `time`, concrete entity types, logger.
- **Integration role**: Backing store used by public package functions (`funcs.go`) and trace logic (`trace.go`); coordinates cascading deletions across entity graph.
- **Risks**:
  - Global lock can become contention point under heavy tracing/churn.
  - `dummyEntry` suppresses hard failures into logs; operational races may be hidden unless logs are monitored.
  - Trace parent event writes and refcount increments must stay consistent to avoid refcount drift.
- **Study notes**: Read this file with `channel.go`/`subchannel.go` delete code together; behavior is distributed across entity + map methods.

## `funcs.go`
- **Purpose**: Public internal API surface for toggling channelz, registering/removing entities, and querying snapshots.
- **Important symbols/config**:
  - Globals: `IDGen`, `db`, `EntriesPerPage` (default 50), `curState`.
  - Feature gate: `TurnOn()`, `IsOn()`, test hook via `internal.ChannelzTurnOffForTesting`.
  - Registration APIs: `RegisterChannel`, `RegisterSubChannel`, `RegisterServer`, `RegisterSocket`.
  - Query APIs: `GetTopChannels`, `GetServers`, `GetServerSockets`, `GetChannel`, `GetSubChannel`, `GetSocket`, `GetServer`.
  - `IDGenerator` atomic increment/reset.
- **Dependencies**: `sync/atomic`, `time`, `google.golang.org/grpc/internal` (test hook), entity constructors.
- **Integration role**: Entry point used by gRPC internals to populate/query channelz; enforces “no-op when off” semantics while still allocating IDs.
- **Risks**:
  - IDs advance even when channelz is off, which may surprise tests assuming dense IDs only for tracked entities.
  - Callers may get minimally initialized structs when off (e.g., channel with only `ID`), so downstream code must tolerate missing internals.
- **Study notes**: Lifecycle is “register while on, remove by ID”; object pointers returned are not deep snapshots.

## `logging.go`
- **Purpose**: Convenience wrappers that log via `grpclog` and also emit channelz trace events with severity.
- **Important symbols/config**:
  - `logger = grpclog.Component("channelz")`.
  - Wrapper funcs: `Info/Infof`, `Warning/Warningf`, `Error/Errorf`.
  - All wrappers route through `AddTraceEvent(...)` with depth offset `1`.
- **Dependencies**: `fmt`, `grpclog`, `AddTraceEvent` from `trace.go`.
- **Integration role**: Unifies operational logging and trace timeline capture for entities.
- **Risks**: Wrong `depth` values at call sites can skew source locations in logs; trace recording still depends on global channelz/trace settings.
- **Study notes**: Thin layer; most semantics live in `trace.go`.

## `server.go`
- **Purpose**: Defines `Server` entity representation and server metrics, including child socket bookkeeping and delete conditions.
- **Important symbols/config**:
  - `Server` fields: `ID`, `RefName`, `sockets`, `listenSockets`, `closeCalled`, `cm`.
  - `ServerMetrics` atomics for started/succeeded/failed/last-started.
  - Child routing by `SocketType` in `addChild`.
  - Deletion gate: only delete when `closeCalled` and both socket maps empty.
- **Dependencies**: atomics, `channelMap`, `Socket`/`SocketType`.
- **Integration role**: Root-like entry in server-side channelz tree; queried via `GetServers`/`GetServerSockets`.
- **Risks**: If child delete notifications are missed, server entry persists indefinitely.
- **Study notes**: `ListenSockets()` returns copy under global `db` lock; map exposure is safe.

## `socket.go`
- **Purpose**: Defines socket entity model and socket metrics exposed through channelz, including immutable connection metadata.
- **Important symbols/config**:
  - `SocketMetrics` atomics for streams/messages/keepalive/timestamps.
  - `EphemeralSocketMetrics` for fast-changing flow-control windows (external callback).
  - `SocketType`: `SocketTypeNormal`, `SocketTypeListen`.
  - `Socket` fields: `Parent`, `LocalAddr`, `RemoteAddr`, `RemoteName`, `SocketOptions`, `Security`.
  - `triggerDelete()` immediately removes socket from map and parent child-list.
- **Dependencies**: `net`, `sync/atomic`, `credentials.ChannelzSecurityValue`, `channelMap`.
- **Integration role**: Leaf nodes under server or subchannel/channel parent entities; primary transport-level telemetry surface.
- **Risks**:
  - `Parent.(entry)` type assertion assumes valid parent wiring; malformed parent will panic.
  - `deleteSelfIfReady()` is intentionally invalid for sockets; misuse logs errors.
- **Study notes**: Comments mention “listen socket” in some error strings though type handles both socket kinds; behavior is still leaf-only.

## `subchannel.go`
- **Purpose**: Implements `SubChannel` entity with child socket map, channel-like metrics, tracing, and two-phase deletion logic.
- **Important symbols/config**:
  - Fields: `ID`, `RefName`, `parent`, `sockets`, `trace`, `traceRefCount`, `closeCalled`, `ChannelMetrics`.
  - Child acceptance: only `*Socket` with `SocketTypeNormal`.
  - Deletion gates mirror `Channel`: tree detach when closed and no sockets; map delete only with zero trace refs.
- **Dependencies**: atomics, global `db`, `ChannelTrace`, `Socket`.
- **Integration role**: Intermediate node between channel and normal sockets; used in channel tracing reference model.
- **Risks**:
  - Same refcount consistency risk as `Channel`.
  - Parent link is required; methods assume non-nil `parent`.
- **Study notes**: Structurally parallel to `Channel`; useful to compare method-by-method for lifecycle understanding.

## `syscall_linux.go`
- **Purpose**: Linux-specific socket option extraction for channelz socket diagnostics.
- **Important symbols/config**:
  - `SocketOptionData` fields: `Linger`, `RecvTimeout`, `SendTimeout`, `TCPInfo`.
  - `Getsockopt(fd uintptr)` gathers available options best-effort (ignores per-call errors).
  - `GetSocketOption(socket any)` requires `syscall.Conn`, obtains `RawConn`, runs `Control`.
- **Dependencies**: `syscall`, `golang.org/x/sys/unix`.
- **Integration role**: Populates `Socket.SocketOptions` with low-level transport details for observability.
- **Risks**:
  - Silent partial population when individual `getsockopt` calls fail.
  - Requires platform support and concrete socket type implementing `syscall.Conn`.
- **Study notes**: No retries/backoff; intentionally lightweight diagnostic probe.

## `syscall_nonlinux.go`
- **Purpose**: Non-Linux stub for socket-option support.
- **Important symbols/config**:
  - Build tag `//go:build !linux`.
  - Empty `SocketOptionData`, no-op `GetSocketOption` returns `nil`.
  - `Getsockopt` warns once via `sync.Once`.
- **Dependencies**: `sync`, logger.
- **Integration role**: Keeps cross-platform build compatibility while explicitly disabling socket-option diagnostics.
- **Risks**: Feature disparity across OSes; tooling consuming socket options must handle `nil`.
- **Study notes**: Warning text says non-linux; practical behavior is “unsupported outside Linux”.

## `trace.go`
- **Purpose**: Channel/subchannel trace event model, bounded storage, severity taxonomy, and log+trace insertion path.
- **Important symbols/config**:
  - Limits: `defaultMaxTraceEntry = 30`, mutable via `SetMaxTraceEntry`, `ResetMaxTraceEntryToDefault`.
  - Core types: `traceEvent` (internal), `TraceEvent` (API), `ChannelTrace`.
  - `ChannelTrace.append`: bounded queue, evicts oldest, asynchronously decrements referenced entity refcount on eviction.
  - `ChannelTrace.clear`: one-time cleanup of all referenced-entity refcounts.
  - Enums: `Severity` (`CtInfo/CtWarning/CtError`) and `RefChannelType`.
  - `AddTraceEvent`: always logs; records in channelz only when tracing enabled and channelz on.
- **Dependencies**: `sync`, `sync/atomic`, `time`, `grpclog`, `channelMap`.
- **Integration role**: Bridges runtime logs to structured per-entity trace timelines and drives trace-based retention semantics used by entity deletion.
- **Risks**:
  - Async refcount decrement goroutine introduces eventual, not immediate, cleanup timing.
  - `clearCalled` is not atomic; correctness relies on call patterns under map lock during deletion.
  - `getMaxTraceEntry()==0` disables trace persistence but logging still occurs.
- **Study notes**: Most subtle correctness logic in this package is here: eviction/clear must stay matched with `incrTraceRefCount` in `channelmap.traceEvent`.

