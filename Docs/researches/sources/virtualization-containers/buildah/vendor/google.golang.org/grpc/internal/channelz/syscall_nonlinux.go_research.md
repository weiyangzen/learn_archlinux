# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go

Source group: `group-028177-7dc30566d594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/channel.go`
- **Purpose:** Defines `Channel` entity and `ChannelMetrics`, including child relationships (nested channels, subchannels), trace lifecycle, and deletion gating logic.
- **Important symbols/config:** `Channel`, `ChannelMetrics`, `traceRefCount`, `deleteSelfFromTree()`, `deleteSelfFromMap()`, `deleteSelfIfReady()`, `NewChannelMetricForTesting()`.
- **Dependencies:** Uses global `db` (`channelMap`) lock discipline, `connectivity.State`, `atomic` primitives, `ChannelTrace`, and `copyMap()`.
- **Integration role:** Core node type for client-side channelz graph; parent of `SubChannel`/nested `Channel`; participates in trace reference accounting when other traces point to it.
- **Risks:**  
  - Deletion depends on both `closeCalled` and empty children; stale children can delay cleanup indefinitely.  
  - Trace refcount imbalance (`incr`/`decr`) can prevent map deletion.  
  - `ChannelMetrics.State`/`Target` are pointer atomics; nil handling is required in consumers.
- **Study notes:** Understand the two-phase delete (tree removal then map removal) and why trace references block final deletion.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/channelmap.go`
- **Purpose:** Central in-memory registry for all channelz entities with relationship management, pagination, lookup, trace propagation, and deletion orchestration.
- **Important symbols/config:** `channelMap`, `entry` interface, `tracedChannel` interface, `add*`/`removeEntry`/`deleteEntry`, `traceEvent()`, pagination methods (`getTopChannels`, `getServers`, `getServerSockets`), `dummyEntry`.
- **Dependencies:** `sync.RWMutex`, `sort`, `time`; entity types `Channel`, `SubChannel`, `Socket`, `Server`; global logger.
- **Integration role:** Shared backend used by public APIs in `funcs.go`; enforces parent-child links and graceful handling of races via `dummyEntry`.
- **Risks:**  
  - Correctness depends on strict lock usage (some methods require caller-held `mu`).  
  - `dummyEntry` race handling logs and drops operations; can hide sequencing bugs if ignored.  
  - `traceEvent` increments child trace refcount when parent event references child; leaks possible if not decremented later.
- **Study notes:** Focus on lock boundary comments (“must be held by caller”) and the trace reference lifecycle tied to event retention.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/funcs.go`
- **Purpose:** Public/internal package API surface for enabling channelz, registering/removing entities, and querying snapshots.
- **Important symbols/config:** `TurnOn()`, `IsOn()`, `EntriesPerPage` (default 50), `Register*` functions, `RemoveEntry()`, `IDGenerator`.
- **Dependencies:** `atomic`, `time`, `google.golang.org/grpc/internal` test hook (`ChannelzTurnOffForTesting`), global `db`.
- **Integration role:** Entry point used by gRPC internals to wire channel/server/socket lifecycle into channelz map; feature flag gates all mutation.
- **Risks:**  
  - When channelz is off, registration returns minimal structs (IDs only in some cases), so callers must tolerate missing maps/trace internals.  
  - Global mutable `EntriesPerPage` and ID generator can affect test determinism.
- **Study notes:** Registration semantics differ slightly by type when disabled; verify caller assumptions on returned object completeness.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/logging.go`
- **Purpose:** Convenience wrappers that log via `grpclog` and attach channel trace events with severity.
- **Important symbols/config:** `Info/Infof`, `Warning/Warningf`, `Error/Errorf`, component logger `grpclog.Component("channelz")`.
- **Dependencies:** `AddTraceEvent()` in `trace.go`, `grpclog.DepthLoggerV2`.
- **Integration role:** Unified path for operational logging + channelz trace capture, preserving severity mapping.
- **Risks:** Wrapper correctness depends on `AddTraceEvent` behavior (depth handling, channelz-on/off branching).
- **Study notes:** Useful seam for observing parity between normal logs and channel trace events.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/server.go`
- **Purpose:** Defines `Server` entity, server call metrics, socket ownership, and server deletion gating.
- **Important symbols/config:** `Server`, `ServerMetrics`, `ListenSockets()`, `addChild()` socket-type split, `deleteSelfIfReady()`.
- **Dependencies:** `atomic`, `channelMap`, `SocketTypeNormal/Listen`.
- **Integration role:** Root-like entity for server-side channelz tree; owns both listen and normal socket lists.
- **Risks:** Server deletion waits for both socket sets to empty; orphaned socket tracking can block cleanup.
- **Study notes:** Compare with channel/subchannel delete flow; server has simpler no-trace-refcount deletion criteria.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/socket.go`
- **Purpose:** Defines socket entity and socket metric structs (persistent + ephemeral), plus socket-specific metadata.
- **Important symbols/config:** `Socket`, `SocketMetrics`, `EphemeralSocketMetrics`, `SocketType` constants, `triggerDelete()`.
- **Dependencies:** `net.Addr`, `credentials.ChannelzSecurityValue`, `channelMap`.
- **Integration role:** Leaf-ish entity attached to `Server` or `SubChannel`/`Channel` parents; carries transport-level observability data.
- **Risks:**  
  - Uses type assertion `ls.Parent.(entry)` in delete path; invalid parent type would panic.  
  - `deleteSelfIfReady()` intentionally invalid for sockets; misuse logs errors.
- **Study notes:** Distinguish immutable connection metadata fields from live atomic counters and callback-based ephemeral metrics.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/subchannel.go`
- **Purpose:** Defines `SubChannel` entity mirroring channel behavior for child sockets, traces, and deferred deletion.
- **Important symbols/config:** `SubChannel`, `Sockets()`, `Trace()`, `traceRefCount`, two-phase deletion (`deleteSelfFromTree`/`Map`).
- **Dependencies:** `atomic`, `ChannelTrace`, global `db`, `SocketTypeNormal`.
- **Integration role:** Intermediate node between `Channel` and normal sockets in client transport hierarchy.
- **Risks:** Same trace refcount leak/block risk as `Channel`; parent delete call ordering must be correct to avoid stuck entries.
- **Study notes:** Very close structural twin of `Channel`; good target for diff-based understanding of shared lifecycle rules.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/syscall_linux.go`
- **Purpose:** Linux-specific socket option extraction for channelz socket diagnostics.
- **Important symbols/config:** `SocketOptionData` fields (`Linger`, `RecvTimeout`, `SendTimeout`, `TCPInfo`), `Getsockopt(fd)`, `GetSocketOption(socket)`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall.Conn` / `RawConn.Control`.
- **Integration role:** Populates immutable-ish socket option snapshot data used by channelz reporting.
- **Risks:** Best-effort getters silently ignore per-option errors; partial data is normal and must be handled.
- **Study notes:** `GetSocketOption` returns `nil` for non-`syscall.Conn` types or `SyscallConn` failure.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/syscall_nonlinux.go`
- **Purpose:** Non-Linux stub for socket option support.
- **Important symbols/config:** Empty `SocketOptionData`, no-op `GetSocketOption(any) -> nil`, one-time warning via `sync.Once`.
- **Dependencies:** `sync.Once`, package logger.
- **Integration role:** Build-tagged compatibility layer ensuring callers compile cross-platform.
- **Risks:** No socket-option visibility outside Linux; diagnostics differ by platform.
- **Study notes:** Warning is emitted only if `Getsockopt` is called; direct `GetSocketOption` currently returns nil without warning.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/channelz/trace.go`
- **Purpose:** Implements per-channel/subchannel trace buffers, severity/type enums, trace event insertion, and reference-count cleanup semantics.
- **Important symbols/config:** `SetMaxTraceEntry`, `ChannelTrace.append()`, `ChannelTrace.clear()`, `TraceEvent`, `traceEvent`, `Severity`, `RefChannelType`, `AddTraceEvent()`.
- **Dependencies:** `sync`, `atomic`, `time`, `grpclog`, global `db`.
- **Integration role:** Bridges runtime logging with channelz observability; enforces bounded trace storage and deferred cleanup of referenced entities.
- **Risks:**  
  - Eviction path decrements referenced entity refcount asynchronously in a goroutine; timing races are expected.  
  - `clear()` expects caller already holds `channelMap` lock when it calls back into `decrTraceRefCount`.
- **Study notes:** Key invariant: referenced child entities must stay alive while any retained trace event points to them; this is why refcount/deletion logic spans `trace.go`, `channel.go`, `subchannel.go`, and `channelmap.go`.

