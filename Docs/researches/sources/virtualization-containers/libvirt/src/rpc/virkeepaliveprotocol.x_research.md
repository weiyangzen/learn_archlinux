# Research: sources/virtualization-containers/libvirt/src/rpc/virkeepaliveprotocol.x

Source group: `group-029642-b0368025f1cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/gendispatch.pl`
- **Purpose:** Perl code generator that parses RPC protocol `.x` files and emits boilerplate for server dispatch bodies/tables, client stubs, ACL helper code, or debug metadata depending on `--mode`.
- **Important symbols/configuration:** `--mode` (`client|server|aclheader|aclbody|aclsym|debug`), `structprefix`, `procprefix`, protocol annotations (`@generate`, `@acl`, `@aclfilter`, `@readstream`, `@writestream`, `@sparseflag`, `@priority`, `insert@`, `alloc@`), and `long_legacy` mapping for historical `hyper -> long` ABI exceptions.
- **Dependencies:** Perl `Getopt::Long`; protocol schema conventions in `remote_protocol.x`/`qemu_protocol.x`-style files; libvirt naming/type conventions (`remote_nonnull_*`, typed params, stream semantics).
- **Integration role:** Central glue between XDR protocol declarations and C RPC layers; controls generated client/server signatures, argument marshalling, object lookups, stream setup, return conversion, and ACL function declarations/implementations.
- **Risks:** Generator is pattern/regex-heavy and fragile to schema drift; missing/incorrect annotations are fatal; special-case lists (`long_legacy`, connection routing heuristics) can silently become stale; many manual “SPECIAL” branches increase maintenance risk.
- **Study notes:** Understand this first when tracing remote API behavior because much RPC C code is generated; pay attention to inserted argument offsets and list bounds checks since they shape runtime safety paths.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/meson.build`
- **Purpose:** Build orchestration for RPC and socket-related static libraries plus protocol code generation.
- **Important symbols/configuration:** `gendispatch_prog`; `rpcgen_prog` custom targets for `virnetprotocol.{h,c}` and `virkeepaliveprotocol.{h,c}`; conditional sources on `libssh`, `libssh2`, `sasl`; `WITH_REMOTE` gate for RPC libs.
- **Dependencies:** Meson, XDR/rpcgen tooling, TLS (`gnutls`), optional SSH/SASL deps, internal `src_dep`, generated dtrace headers.
- **Integration role:** Defines artifact boundaries: `virt_socket`, `virt_net_rpc`, `virt_net_rpc_server`, `virt_net_rpc_client`, and exported `rpc_dep` include dependency for generated headers.
- **Risks:** Feature toggles alter compiled code paths materially; generated headers/sources must stay in sync with protocol files; missing optional deps change runtime transport/auth capability.
- **Study notes:** For link or symbol issues, inspect which libs are built under `WITH_REMOTE` and whether protocol custom targets ran.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virkeepalive.c`
- **Purpose:** Implements keepalive state machine for RPC connections (PING/PONG generation, timeout tracking, dead-connection detection).
- **Important symbols/configuration:** `virKeepAlive` fields (`interval`, `countToDeath`, `lastPacketReceived`, `intervalStart`, timer id, callbacks), `virKeepAliveTimerInternal`, `virKeepAliveCheckMessage`, `KEEPALIVE_PROC_PING/PONG`.
- **Dependencies:** `virNetMessage` encode/decode helpers, event loop timers (`virEventAddTimeout/Update/Remove`), `virObjectLockable`, monotonic time (`g_get_monotonic_time`), keepalive protocol constants.
- **Integration role:** Used by network client/server paths to periodically probe liveness and close stale connections via user-provided callbacks (`sendCB`, `deadCB`, `freeCB`).
- **Risks:** Mixed time sources (`g_get_monotonic_time` vs `time()` in timeout accessor) can cause edge inconsistencies; callback execution occurs outside lock and must be thread-safe; timer lifecycle/refcount correctness is critical.
- **Study notes:** Track transitions around `countToDeath` decrement and timer reset to debug false-positive keepalive disconnects.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virkeepalive.h`
- **Purpose:** Public API for keepalive object creation/control and protocol message handling.
- **Important symbols/configuration:** callback typedefs (`virKeepAliveSendFunc`, `DeadFunc`, `FreeFunc`), `virKeepAliveNew`, `Start/Stop`, `Timeout`, `Trigger`, `CheckMessage`.
- **Dependencies:** `virnetmessage.h`, `virobject.h`.
- **Integration role:** Contract consumed by networking layers (notably `virnetclient`) to plug liveness checks into IO loops.
- **Risks:** API assumes non-null callback/client pointers (enforced with `ATTRIBUTE_NONNULL`); misuse can produce shutdown or UAF issues through callback ownership expectations.
- **Study notes:** `Trigger` is polling-style and `CheckMessage` is receive-path style; both update heartbeat counters.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virkeepaliveprotocol.x`
- **Purpose:** Minimal RPC protocol schema for keepalive program.
- **Important symbols/configuration:** `KEEPALIVE_PROGRAM` (`0x6b656570`), `KEEPALIVE_PROTOCOL_VERSION` (`1`), procedures `KEEPALIVE_PROC_PING/PONG`.
- **Dependencies:** rpcgen/XDR codegen pipeline.
- **Integration role:** Shared wire contract used by keepalive message builder/parser paths.
- **Risks:** Any constant/version mismatch between peers breaks keepalive detection and may cause spurious disconnect behavior.
- **Study notes:** Keep this file and generated headers aligned; it is intentionally tiny but high-impact.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclient.c`
- **Purpose:** Core generic RPC client transport engine: connection setup (UNIX/TCP/SSH/TLS), async/sync message IO, call queueing, stream dispatch, keepalive integration, and close lifecycle.
- **Important symbols/configuration:** `virNetClient` and `virNetClientCall` state; “passing the buck” concurrency model (`haveTheBuck`, `waitDispatch` queue, condvars); `virNetClientIOEventLoop`; close states (`wantClose`, `closeReason`); keepalive registration/start/stop.
- **Dependencies:** sockets/TLS/SASL layers, GLib main loop/context/sources, `virnetclientprogram`, `virnetclientstream`, `virkeepalive`, POSIX signals, SSH helper command composition.
- **Integration role:** Runtime nexus for all client-side RPC traffic, dispatching replies/events/stream packets to appropriate program or stream handlers while coordinating multithreaded callers.
- **Risks:** High complexity and lock choreography make race/deadlock regressions likely; non-blocking call ownership rules are subtle; close/error propagation can interleave with in-flight dispatch; SSH shell command construction is security-sensitive.
- **Study notes:** Start with `virNetClientSendInternal -> virNetClientIO -> virNetClientIOEventLoop` and `virNetClientCallDispatch*` paths; understand queue invariants documented in comments.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclient.h`
- **Purpose:** Public interface for client transport creation, IO, TLS/SASL setup, stream/program registration, keepalive, and closure.
- **Important symbols/configuration:** constructors (`NewUNIX/TCP/SSH/LibSSH2/Libssh/External`), send APIs (`SendWithReply`, `SendNonBlock`, `SendStream`), keepalive APIs, close callback registration, proxy enum (`AUTO/NETCAT/NATIVE`).
- **Dependencies:** TLS, optional SASL, URI/auth structures, program/stream types.
- **Integration role:** Boundary layer consumed by higher-level remote drivers to perform wire RPC operations independent of specific transport.
- **Risks:** Multiple transport constructors expose many auth/path options; inconsistent caller lock or ownership assumptions can break runtime safety.
- **Study notes:** Match each API with behavior in `virnetclient.c` to understand blocking semantics and callback timing.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclientprogram.c`
- **Purpose:** Implements RPC “program” abstraction for request/reply calls and async event dispatch by `(program,version,proc)`.
- **Important symbols/configuration:** `virNetClientProgram` fields (`program`, `version`, event table), `virNetClientProgramDispatch`, `virNetClientProgramCall`, error decode shim `virNetClientProgramDispatchError`.
- **Dependencies:** XDR encode/decode, `virNetMessage`, `virNetClient`, fd duplication (`dup`), close-on-exec handling.
- **Integration role:** Bridges typed XDR payloads and raw message transport; used by drivers to invoke specific RPC procedures and decode typed results/events.
- **Risks:** Legacy error-code remapping logic is compatibility-critical and hard to reason about; FD pass-through requires careful duplication/cleanup on all error paths.
- **Study notes:** For RPC call failures, inspect `VIR_NET_ERROR` handling here plus transport-side message validation in `virnetclient.c`.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclientprogram.h`
- **Purpose:** Declares client-program/event types and call/dispatch APIs.
- **Important symbols/configuration:** `virNetClientProgramEvent` tuple (`proc`, callback, payload length, `xdrproc_t`); `virNetClientProgramCall` signature includes outbound/inbound FD arrays.
- **Dependencies:** RPC/XDR headers and `virnetmessage`.
- **Integration role:** Type contract for event tables and typed RPC invocations.
- **Risks:** Incorrect `msg_len`/`msg_filter` pairing can corrupt decode paths; FD array arguments require strict caller discipline.
- **Study notes:** Event handlers are procedure-indexed, not dynamically introspected; mismatches surface as runtime dispatch errors.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclientstream.c`
- **Purpose:** Client-side stream subsystem for chunked data transfer, stream state/error tracking, sparse-hole handling, and stream event callbacks.
- **Important symbols/configuration:** `virNetClientStream` state (`rx` queue, `incomingEOF`, `closed`, `allowSkip`, `holeLength`, callback timer fields), packet send/recv APIs, hole APIs (`SendHole/RecvHole/InData`).
- **Dependencies:** `virnetclient`, `virnetclientprogram`, `virNetMessage` queues, event timers, `virError`.
- **Integration role:** Handles `VIR_NET_STREAM` and `VIR_NET_STREAM_HOLE` traffic dispatched from `virnetclient.c`, exposing stream-like semantics to higher layers.
- **Risks:** Explicit comment notes unbounded RX buffering risk under some event-load conditions; callback lifecycle (`cbDispatch`, deferred free) is subtle; hole handling order and stop-at-hole semantics can be misused.
- **Study notes:** Distinguish return codes in `RecvPacket` (`-2` nonblocking no data, `-3` stop-at-hole) and understand when dummy receive messages are sent.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetclientstream.h`
- **Purpose:** Stream API declaration for packet IO, sparse-hole operations, callbacks, and state checks.
- **Important symbols/configuration:** `virNetClientStreamClosed` enum, event callback typedef, send/recv/hole methods, callback registration/update/removal.
- **Dependencies:** `virnetclientprogram.h` and indirectly client/message types.
- **Integration role:** Defines stream contract consumed by remote driver stream wrappers.
- **Risks:** API has mixed synchronous/asynchronous behavior and special negative return conventions; callers must honor `allowSkip` capabilities.
- **Study notes:** `virNetClientStreamInData` helps probe queued data/hole state without consuming normal data in some paths.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetdaemon.c`
- **Purpose:** Core daemon controller: server registry, event-loop run/shutdown phases, signal bridging, auto-shutdown policy, and exec-restart state serialization.
- **Important symbols/configuration:** `virNetDaemon` struct; quit-phase state machine (`REQUESTED -> STOPPING/READY -> WAITING -> COMPLETED`); lifecycle callbacks (`stopCb`, `shutdownPrepareCb`, `shutdownWaitCb`); auto-shutdown timer/inhibitions.
- **Dependencies:** `virNetServer` operations, hash/JSON helpers, event loop, threading, systemd notify APIs, POSIX signal pipe/watch (non-Windows).
- **Integration role:** Owns top-level daemon lifecycle and coordinates all registered RPC servers through normal run, graceful shutdown, and restart handoff.
- **Risks:** Shutdown phase transitions are multi-threaded and timer-driven; incorrect callback behavior can force `exit(EXIT_FAILURE)` path; signal pipe/watch failures degrade shutdown/control handling.
- **Study notes:** Follow `virNetDaemonRun` loop carefully; it is the authoritative sequencing for close, stop-thread waiting, prepare/wait callbacks, and timeout escalation.

## FILE: `sources/virtualization-containers/libvirt/src/rpc/virnetdaemon.h`
- **Purpose:** Public daemon orchestration API (creation, server management, run/quit/stop, signal handlers, lifecycle callbacks, restart serialization).
- **Important symbols/configuration:** server add/get/list APIs, auto-shutdown/inhibition APIs, `virNetDaemonSignalFunc`, lifecycle callback contract and documented shutdown sequence.
- **Dependencies:** signal types, JSON, server/program/client headers.
- **Integration role:** Exposes daemon control surface to daemon entrypoints and service-specific management code.
- **Risks:** Lifecycle callbacks are immutable-once-set; misuse can leave daemon in partial shutdown states; signal support differs on Windows (`siginfo_t` shim).
- **Study notes:** The comment block on `virNetDaemonSetLifecycleCallbacks` is the best quick reference for expected shutdown ordering semantics.

