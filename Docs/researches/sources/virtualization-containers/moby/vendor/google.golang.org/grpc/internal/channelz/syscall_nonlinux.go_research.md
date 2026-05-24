# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go

Source group: `group-034439-707064ae407f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/channel.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/channel.go)
- Purpose: Defines `Channel` entity lifecycle, child relations (`nestedChans`, `subChans`), trace ownership/refcount, and channel-level metrics.
- Important symbols/configuration: `Channel`, `ChannelMetrics`, `deleteSelfFromTree()`, `deleteSelfFromMap()`, `deleteSelfIfReady()`, `traceRefCount`, testing helpers (`CopyFrom`, `Equal`, `NewChannelMetricForTesting`).
- Dependencies: global `db` lock/map operations, `connectivity.State`, `sync/atomic`, `ChannelTrace`.
- Integration role: Core node in channelz graph; parent for subchannels/nested channels; participates in two-phase deletion and trace reference retention semantics.
- Risks: Deletion correctness depends on `closeCalled` + child emptiness + trace refcount reaching zero; wrong ordering can retain leaked entries. `Trace()` assumes `trace` initialized (true when channelz on). Parent callbacks create cross-entity coupling.
- Study notes: Track the two-phase delete contract and how trace refs block map deletion; this file mirrors subchannel behavior with added nested-channel handling.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/channelmap.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/channelmap.go)
- Purpose: Implements in-memory channelz registry (`channelMap`) for channels, subchannels, sockets, servers, including lookup, paging, tracing, and deletion orchestration.
- Important symbols/configuration: `entry` interface, `channelMap` maps, `removeEntry()`, `deleteEntry()`, `traceEvent()`, pagination helpers (`getTopChannels`, `getServers`, `getServerSockets`), `dummyEntry`.
- Dependencies: `sync.RWMutex`, `sort`, `time`, entity types (`Channel`, `SubChannel`, `Socket`, `Server`).
- Integration role: Central authority behind all public channelz APIs; wires parent-child links during registration and drives recursive cleanup via `deleteSelfIfReady()`.
- Risks: `addSocket()` hard-casts `s.Parent.(entry)` and will panic if caller violates parent invariant; top-level operations can be race-sensitive but are lock-guarded; sorting IDs each query is O(n log n).
- Study notes: Understand lock discipline comment (“methods requiring caller-held lock”) and how `dummyEntry` intentionally absorbs races from real teardown timing.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/funcs.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/funcs.go)
- Purpose: Exposes package-level channelz API for enable/disable, registration/removal, and read access to tracked entities.
- Important symbols/configuration: `TurnOn()`, `IsOn()`, `EntriesPerPage`, global `db`, `IDGen`, `Register*`/`Get*`/`RemoveEntry`, `Identifier`.
- Dependencies: `sync/atomic`, `time`, `google.golang.org/grpc/internal` (testing hook).
- Integration role: Entry point used by gRPC internals to register runtime objects and query channelz state; bridges call sites to `channelMap`.
- Risks: When channelz is off, registration returns partially initialized structs (ID-only or minimal fields), so downstream code must avoid assuming maps/trace are set.
- Study notes: Read this first for lifecycle flow, then drill into `channelmap.go` and entity files for concrete behavior.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/logging.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/logging.go)
- Purpose: Convenience logging wrappers that also emit channel trace events.
- Important symbols/configuration: `logger`, `Info/Infof/Warning/Warningf/Error/Errorf`, all delegating to `AddTraceEvent`.
- Dependencies: `grpclog.DepthLoggerV2`, `TraceEvent`, `CtInfo/CtWarning/CtError`.
- Integration role: Unifies operational logging with channelz trace capture so runtime logs and channelz timelines stay aligned.
- Risks: If callers pass wrong depth or entity, stack attribution or trace association can be misleading.
- Study notes: Thin facade; main semantics live in `trace.go`’s `AddTraceEvent`.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/server.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/server.go)
- Purpose: Defines `Server` entity, server metrics, socket child bookkeeping, and server deletion rules.
- Important symbols/configuration: `Server`, `ServerMetrics`, `addChild()` socket-type split (`Normal` vs `Listen`), `deleteSelfIfReady()`, `ListenSockets()`.
- Dependencies: `sync/atomic`, `channelMap`, `SocketType`.
- Integration role: Root-ish channelz entity for server-side graph; owns both active and listen sockets and disappears only after close + no children.
- Risks: Correct cleanup depends on socket teardown invoking parent `deleteChild`; missed removal can keep server pinned.
- Study notes: Compare deletion logic with `Channel`/`SubChannel` to see which entities use trace-ref-gated deletion (servers do not).

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/socket.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/socket.go)
- Purpose: Defines `Socket` entity plus stable/ephemeral socket metrics and transport metadata (addresses, security, options).
- Important symbols/configuration: `SocketMetrics`, `EphemeralSocketMetrics`, `SocketType` constants, `Socket` fields, `triggerDelete()`.
- Dependencies: `net.Addr`, `credentials.ChannelzSecurityValue`, `channelMap`.
- Integration role: Leaf entity in channelz graph; on delete it removes itself from map then notifies parent child list.
- Risks: Parent must implement `entry` and be non-nil; otherwise runtime panic via type assertion. `deleteSelfIfReady()` is intentionally invalid for sockets.
- Study notes: Distinguish immutable descriptive fields vs rapidly changing counters; ephemeral metrics are callback-based, not atomically stored in struct.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/syscall_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/syscall_linux.go)
- Purpose: Linux-specific socket-option extraction for channelz diagnostics.
- Important symbols/configuration: `SocketOptionData` (`Linger`, timeouts, `TCPInfo`), `Getsockopt(fd)`, `GetSocketOption(socket any)`.
- Dependencies: `golang.org/x/sys/unix`, `syscall.Conn`, raw FD control path.
- Integration role: Supplies low-level transport metadata attached to `Socket.SocketOptions`.
- Risks: Best-effort only; individual getsockopt failures are silently ignored, yielding partial data; non-`syscall.Conn` inputs return `nil`.
- Study notes: Useful for production TCP debugging; check callers for nil-safe handling.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go)
- Purpose: Non-Linux stub for socket-option support.
- Important symbols/configuration: build tag `!linux`, empty `SocketOptionData`, `GetSocketOption(any) *SocketOptionData` always `nil`, one-time warning path in `Getsockopt`.
- Dependencies: `sync.Once`, package logger.
- Integration role: Keeps API surface consistent across OSes while signaling unsupported capability.
- Risks: Feature parity gap; consumers must tolerate missing socket option diagnostics outside Linux.
- Study notes: Warning path requires `Getsockopt` invocation; common call path returns nil directly.

## [sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/trace.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/channelz/trace.go)
- Purpose: Implements channel/subchannel trace buffer, trace event model, severity/type enums, and logging-to-trace bridge.
- Important symbols/configuration: `maxTraceEntry` (default 30), `SetMaxTraceEntry()`, `ChannelTrace.append()`, `ChannelTrace.clear()`, `AddTraceEvent()`, `TraceEvent`, `traceEvent`, `Severity`, `RefChannelType`.
- Dependencies: `sync`, `atomic`, `time`, `grpclog`, global `db/channelMap`.
- Integration role: Core observability mechanism; supports parent-referenced events and refcount-based retention/deletion safety.
- Risks: On buffer eviction, referenced child cleanup is asynchronous (goroutine) and ordering-sensitive; disabling traces (`maxTraceEntry=0`) keeps logs but drops stored trace history.
- Study notes: Key invariant is trace refcount balance (`incr` on parent reference append, `decr` on eviction/clear); verify this when debugging leaked channelz entries.

