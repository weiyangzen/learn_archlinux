# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go

Source group: `group-029223-c03b2966a6fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/channel.go`
- Purpose: Defines channelz `Channel` entity and per-channel metrics/state, including child relationships, trace retention, and deletion lifecycle.
- Important symbols/configuration: `Channel`, `ChannelMetrics`, `traceRefCount`, `deleteSelfFromTree()`, `deleteSelfFromMap()`, `deleteSelfIfReady()`, `NewChannelMetricForTesting()`.
- Dependencies: Uses global `db` (`channelMap`) lock for safe reads/copies, `connectivity.State`, `sync/atomic`, and `ChannelTrace`.
- Integration role: Core node type for top channels and nested channels; manages subchannel/channel children and coordinates with trace reference counting before final removal.
- Risks: Deletion correctness depends on strict sequencing (`closeCalled` + no children + zero trace refs); wrong child type adds are only logged (not fatal), so misuse can silently degrade tree consistency.
- Study notes: Two-phase delete is central design pattern; metrics are atomic and test helpers (`CopyFrom`, `Equal`) are intended for deterministic assertions.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/channelmap.go`
- Purpose: Implements in-memory channelz registry/tree (`channelMap`) and all add/remove/query/trace fan-out operations.
- Important symbols/configuration: `entry` interface contract, maps for `channels/subChannels/sockets/servers/topLevelChannels`, `removeEntry()`, `deleteEntry()`, `traceEvent()`, pagination helpers (`getTopChannels`, `getServers`, `getServerSockets`), `EntriesPerPage` usage.
- Dependencies: `sync.RWMutex`, `sort`, `time`; depends on entity implementations honoring `entry` semantics.
- Integration role: Global synchronization and ownership layer (`db`) used by public APIs in `funcs.go` and trace/logging paths.
- Risks: Integrity relies on callers respecting lock discipline for methods documented “mu must be held”; `addSocket` uses type assertion `s.Parent.(entry)` and can panic if parent is invalid.
- Study notes: `dummyEntry` is explicit race-tolerant fallback (logs instead of crashing when parent already gone).

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/funcs.go`
- Purpose: Public internal API surface for enabling channelz, registering/removing entities, and querying snapshots.
- Important symbols/configuration: `TurnOn()/IsOn()`, `curState`, global `db`, `EntriesPerPage`, `IDGen`, `Register*` and `Get*` functions.
- Dependencies: `atomic`, `time`, `google.golang.org/grpc/internal` hook (`ChannelzTurnOffForTesting`).
- Integration role: Entry point used by gRPC internals to create/update channelz graph; gates all mutation on `IsOn()`.
- Risks: When off, entities still get IDs but no DB registration, so downstream code must not assume lookup presence.
- Study notes: Registration builds traces with `CreationTime` + preallocated event slice sized by current max trace entry.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/logging.go`
- Purpose: Convenience wrappers that log and simultaneously append channelz trace events.
- Important symbols/configuration: `Info/Infof/Warning/Warningf/Error/Errorf`, package logger `grpclog.Component("channelz")`.
- Dependencies: `grpclog.DepthLoggerV2`, `AddTraceEvent()` from `trace.go`.
- Integration role: Standardizes operational logs so they are both emitted to logs and reflected in channel/subchannel trace history.
- Risks: If callers pass wrong `Entity`, trace attribution is wrong; wrappers do not validate entity lifecycle.
- Study notes: These functions are lightweight adapters; real policy (on/off, max entries, parent event handling) lives in `AddTraceEvent`/`channelMap.traceEvent`.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/server.go`
- Purpose: Defines channelz `Server` entity, server metrics, socket child tracking, and deletion gating.
- Important symbols/configuration: `Server`, `ServerMetrics`, `ListenSockets()`, `addChild()/deleteChild()`, `triggerDelete()/deleteSelfIfReady()`.
- Dependencies: `atomic`, `channelMap` (`cm` pointer for final deletion), socket `SocketType` constants.
- Integration role: Root-like entity for server-side observability; owns normal + listen socket child name maps.
- Risks: Child typing errors are log-only; server removal waits for both socket maps to empty, so leaked child references can block cleanup.
- Study notes: Metrics are atomic and copy-friendly for tests, mirroring channel/subchannel metric style.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/socket.go`
- Purpose: Defines socket entity model and socket-level metric structures (stable + ephemeral).
- Important symbols/configuration: `Socket`, `SocketMetrics`, `EphemeralSocketMetrics`, `SocketTypeNormal/SocketTypeListen`, `triggerDelete()`.
- Dependencies: `net.Addr`, `credentials.ChannelzSecurityValue`, `channelMap`.
- Integration role: Leaf entities attached to server or subchannel parents; removal immediately deletes self then notifies parent to remove child reference.
- Risks: `Parent.(entry)` assertion in delete path can panic if parent contract is violated; unsupported child operations only log errors.
- Study notes: `EphemeralMetrics` callback separates rapidly changing transport state from atomically stored counters.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/subchannel.go`
- Purpose: Defines channelz `SubChannel` entity with socket children, trace, metrics, and two-phase deletion.
- Important symbols/configuration: `SubChannel`, `Sockets()`, `Trace()`, `traceRefCount`, `deleteSelfFromTree()/deleteSelfFromMap()/deleteSelfIfReady()`.
- Dependencies: `atomic`, parent `Channel`, global `db`, `ChannelTrace`.
- Integration role: Intermediate node between channel and normal sockets; participates in trace reference retention like `Channel`.
- Risks: Cleanup stalls if trace refs never decremented (e.g., lingering parent trace references); child add accepts only normal sockets.
- Study notes: Structure intentionally parallels `Channel` for consistent lifecycle and trace semantics.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/syscall_linux.go`
- Purpose: Linux-specific socket option capture for channelz diagnostics.
- Important symbols/configuration: `SocketOptionData` (`Linger`, recv/send timeout, `TCPInfo`), `Getsockopt(fd)`, `GetSocketOption(socket any)`.
- Dependencies: `golang.org/x/sys/unix`, `syscall.Conn`/`RawConn.Control`.
- Integration role: Supplies immutable socket option snapshot stored on `Socket.SocketOptions`.
- Risks: Best-effort collection silently skips fields on per-option failure; callers must handle partial data/nil.
- Study notes: Uses raw fd control callback; designed for observability, not control-plane mutation.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go`
- Purpose: Non-Linux stub for socket option support.
- Important symbols/configuration: build tag `!linux`, empty `SocketOptionData`, `GetSocketOption()` always `nil`, one-time warning in `Getsockopt`.
- Dependencies: `sync.Once`, package logger.
- Integration role: Keeps API shape portable while disabling unsupported option introspection.
- Risks: Feature disparity across OSes can surprise diagnostics tooling expecting `SocketOptions`.
- Study notes: Warning path is guarded to avoid log spam.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/channelz/trace.go`
- Purpose: Implements channel/subchannel trace buffer, severity/types, and log-to-trace ingestion.
- Important symbols/configuration: `SetMaxTraceEntry()`, `ChannelTrace.append()/clear()/copy()`, `TraceEvent`, `Severity`, `RefChannelType`, `AddTraceEvent()`.
- Dependencies: `grpclog`, `sync`, `atomic`, `time`, global `db`.
- Integration role: Core event history mechanism; supports parent-reference events and reference-count-based retention/deletion coupling.
- Risks: On buffer overflow, referenced entity refcount decrement runs in goroutine, introducing asynchronous cleanup timing; ordering-sensitive tests must account for this.
- Study notes: `AddTraceEvent` always logs via `DepthLoggerV2`; channelz storage only happens when tracing enabled (`maxTraceEntry > 0`) and channelz is on.

