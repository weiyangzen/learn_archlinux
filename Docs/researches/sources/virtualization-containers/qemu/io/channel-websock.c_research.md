# Research: sources/virtualization-containers/qemu/io/channel-websock.c

Source group: `group-036467-3074baa8c132`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/io/channel-buffer.c`
- **Purpose:** In-memory `QIOChannel` backend for byte-buffer I/O, useful for testing/adapters without OS FDs.
- **Important symbols/config:** `QIOChannelBuffer` fields (`data`, `capacity`, `usage`, `offset`); class hooks `io_readv/io_writev/io_seek/io_close/io_create_watch`.
- **Dependencies:** QOM object model, GLib allocation, `io/channel-watch.h` for `GSource`.
- **Integration role:** Drop-in `QIOChannel` implementation that always reports `G_IO_IN|G_IO_OUT` readiness.
- **Risks:** `seek()` ignores `whence`; write path appends via `usage` rather than writing at `offset` (non-file-like semantics); no synchronization for concurrent access.
- **Study notes:** Good reference for minimal channel subclass + custom `GSource` lifecycle and object ref/unref ownership.

### `sources/virtualization-containers/qemu/io/channel-command.c`
- **Purpose:** `QIOChannel` over a spawned external command’s stdio pipes, with child-process lifecycle ownership.
- **Important symbols/config:** `qio_channel_command_new_spawn`, `qio_channel_command_abort`, `io_set_aio_fd_handler`, `io_create_watch`; spawn flags use `G_SPAWN_CLOEXEC_PIPES|DO_NOT_REAP_CHILD`.
- **Dependencies:** GLib process spawning, POSIX/Win32 process APIs, channel util/watch helpers.
- **Integration role:** Bridges subprocesses into QEMU async I/O and event loop abstractions.
- **Risks:** `close()` blocks waiting for child exit; finalize may kill process unexpectedly; Windows has custom poll emulation and different behavior.
- **Study notes:** Shows robust EINTR/EAGAIN handling and split read/write FD watcher wiring.

### `sources/virtualization-containers/qemu/io/channel-file.c`
- **Purpose:** File-descriptor/path-backed `QIOChannel`.
- **Important symbols/config:** `qio_channel_file_new_fd/new_dupfd/new_path`; optional `io_preadv/io_pwritev` under `CONFIG_PREADV`; seekable feature set via `lseek(..., SEEK_CUR)`.
- **Dependencies:** `qemu_open/qemu_create/qemu_close`, `qemu_set_blocking`, channel util/watch.
- **Integration role:** Generic file I/O adapter used where channel API is expected.
- **Risks:** Win32 nonblocking not implemented; partial write/read expected by callers (must use `_all` helpers if full transfer needed).
- **Study notes:** Clean example of capability gating (`QIO_CHANNEL_FEATURE_SEEKABLE`) and conditional class method registration.

### `sources/virtualization-containers/qemu/io/channel-null.c`
- **Purpose:** `/dev/null`-like channel: reads EOF, writes succeed/discard data.
- **Important symbols/config:** `closed` flag; `io_writev` returns `iov_size`; `io_readv` returns `0`; custom always-ready watch source.
- **Dependencies:** `qemu/iov.h`, GLib source machinery.
- **Integration role:** Sink/source stub for tests, placeholders, and no-op wiring.
- **Risks:** Watch source always ready (`prepare/check` true) can cause busy-loop if caller continuously re-arms.
- **Study notes:** Minimal implementation of channel contract without FDs/AIO handlers.

### `sources/virtualization-containers/qemu/io/channel-socket.c`
- **Purpose:** Socket-backed channel with connect/listen/accept/dgram, fd passing (Unix), shutdown, and optional zero-copy send support.
- **Important symbols/config:** `QIO_CHANNEL_FEATURE_*` setup (`SHUTDOWN`, `LISTEN`, `FD_PASS`, `READ_MSG_PEEK`, `WRITE_ZERO_COPY`); `SOCKET_MAX_FDS=16`; Linux `MSG_ZEROCOPY` path and flush via error queue.
- **Dependencies:** socket helpers (`socket_connect/listen/dgram`), QAPI `SocketAddress`, channel util/watch, platform-specific syscalls.
- **Integration role:** Core transport channel used by higher layers (TLS/websocket/listener).
- **Risks:** Complex platform branches; zero-copy path depends on kernel semantics and error queue handling; fd passing limited to Unix and capped at 16.
- **Study notes:** Key file for advanced channel features and async task-based network setup.

### `sources/virtualization-containers/qemu/io/channel-tls.c`
- **Purpose:** TLS wrapper channel layered over another `QIOChannel` (`master`), including async handshake and TLS close (`bye`).
- **Important symbols/config:** `qio_channel_tls_new_client/server`, handshake state machine (`QCRYPTO_TLS_HANDSHAKE_*`), relaxed EOF handling via `QIO_CHANNEL_READ_FLAG_RELAXED_EOF` and shutdown bits.
- **Dependencies:** `QCryptoTLSSession`, `QIOTask`, GLib `GSource`, atomic ops.
- **Integration role:** Composes secure transport while preserving channel API (blocking/delay/cork/shutdown delegated to master).
- **Risks:** Handshake/bye watcher bookkeeping must be correct to avoid leaks/callback-after-free; premature termination policy can mask peer truncation when relaxed.
- **Study notes:** Good model for protocol-layer channel wrapper and child source for “pending decrypted data” readiness.

### `sources/virtualization-containers/qemu/io/channel-util.c`
- **Purpose:** Small utility layer for channel creation from raw FD and unified AIO fd-handler setup.
- **Important symbols/config:** `qio_channel_new_fd`, `qio_channel_util_set_aio_fd_handler`.
- **Dependencies:** `fd_is_socket`, file/socket channel constructors, `aio_set_fd_handler`.
- **Integration role:** Shared helper reducing duplication across channel backends.
- **Risks:** Assumes caller passes valid contexts/fds; split read/write handler setup can be misused if contexts differ unexpectedly.
- **Study notes:** Central helper to understand how read/write handlers are coalesced when fd/context are shared.

### `sources/virtualization-containers/qemu/io/channel-watch.c`
- **Purpose:** Generic `GSource` factories for channel readiness watches on single FD, FD pair, and Win32 socket special case.
- **Important symbols/config:** `qio_channel_create_fd_watch`, `qio_channel_create_fd_pair_watch`, `qio_channel_create_socket_watch`.
- **Dependencies:** GLib main loop APIs, QOM refs, Win32 select/event plumbing.
- **Integration role:** Common event-loop adapter used by channel subclasses’ `io_create_watch`.
- **Risks:** Win32 path relies on non-blocking socket assumption; incorrect condition masks may trigger missed or extra callbacks.
- **Study notes:** Defines callback contract (`QIOChannelFunc`) propagation and object lifetime via `object_ref/unref`.

### `sources/virtualization-containers/qemu/io/channel-websock.c`
- **Purpose:** WebSocket protocol channel wrapper for server side, including HTTP upgrade handshake and frame encode/decode.
- **Important symbols/config:** strict handshake constants (HTTP GET `/`, version `13`, protocol `binary`), max internal buffer `8192`, frame opcode/mask handling, close/ping/pong behavior.
- **Dependencies:** crypto hash (SHA1+base64 accept key), channel core APIs, buffer helpers, tracing.
- **Integration role:** Adapts websocket clients (e.g., VNC over web) to raw binary channel semantics.
- **Risks:** Strict handshake requirements may reject compatible variants; buffer limits can backpressure quickly; frame parsing complexity (fragmentation/control rules) is bug-prone.
- **Study notes:** Important for protocol-state handling and asynchronous handshake via watch re-registration.

### `sources/virtualization-containers/qemu/io/channel.c`
- **Purpose:** Base `QIOChannel` API/dispatch layer: feature checks, read/write wrappers, “read/write all” loops, coroutine/main-loop waiting, watch helpers.
- **Important symbols/config:** `QIOChannelClass` virtuals; `QIO_CHANNEL_ERR_BLOCK`; feature gates (`FD_PASS`, `READ_MSG_PEEK`, `WRITE_ZERO_COPY`, `SEEKABLE`); coroutine wake/yield plumbing.
- **Dependencies:** AIO/coroutines/main-loop, iov helpers, error API.
- **Integration role:** Central contract that all channel backends conform to.
- **Risks:** High coupling point; subtle concurrency interactions around coroutine fd handlers; `qio_channel_get_peerpid` ignores backend return value and always returns `0` after call.
- **Study notes:** Critical file for semantics of partial I/O, EOF handling, and blocking emulation.

### `sources/virtualization-containers/qemu/io/dns-resolver.c`
- **Purpose:** DNS/address resolution service object with sync and threaded async APIs.
- **Important symbols/config:** singleton resolver (`g_once`), `qio_dns_resolver_lookup_sync[_inet|_nop]`, async worker/result extraction.
- **Dependencies:** `getaddrinfo/getnameinfo`, QAPI `SocketAddress` clone/free, `QIOTask`.
- **Integration role:** Pre-resolves network addresses for listener/socket setup with uniform `SocketAddress` outputs.
- **Risks:** Only `SOCK_STREAM` hints for inet resolution; async worker manually `object_unref`s resolver (ownership assumptions are important).
- **Study notes:** Demonstrates cloning QAPI structs across threads and returning result bundles through task result pointers.

### `sources/virtualization-containers/qemu/io/meson.build`
- **Purpose:** Build manifest for the `io` subsystem sources.
- **Important symbols/config:** `io_ss.add(files(...))` enumerates channel, resolver, listener, task units plus generated headers.
- **Dependencies:** Meson source set (`io_ss`), `genh`.
- **Integration role:** Defines compilation/unit inclusion order for this module.
- **Risks:** Omitted file here silently drops functionality at build time.
- **Study notes:** Useful checklist when adding/removing I/O backend files.

### `sources/virtualization-containers/qemu/io/net-listener.c`
- **Purpose:** Multi-address listening abstraction that accepts client sockets and dispatches callbacks via GMainContext or AioContext.
- **Important symbols/config:** `QIONetListenerSource`, lock-protected callback config, `qio_net_listener_open_sync`, watch/unwatch machinery, `wait_client`.
- **Dependencies:** DNS resolver, socket channel accept/listen APIs, main-loop/AIO contexts, mutex guards.
- **Integration role:** Higher-level server acceptor used by network services to manage multiple bound sockets uniformly.
- **Risks:** Context/thread assumptions (notably AioContext path) are strict; watch refcount logic is subtle and easy to break.
- **Study notes:** Good reference for dynamically switching callback context and safely rebuilding watchers.

### `sources/virtualization-containers/qemu/io/task.c`
- **Purpose:** Generic async task object for running work in detached threads and reporting completion in main context.
- **Important symbols/config:** `QIOTask`, `qio_task_run_in_thread`, `qio_task_wait_thread`, result/error propagation APIs.
- **Dependencies:** QEMU threading primitives, GLib idle sources, QOM object refs.
- **Integration role:** Shared async primitive used by socket connect/listen/dgram and DNS resolver.
- **Risks:** Lifecycle is delicate (thread completion source, destroy callbacks, locking); misuse can leak result pointers or double free if ownership unclear.
- **Study notes:** Key to understanding async control flow in this subsystem.

### `sources/virtualization-containers/qemu/io/trace-events`
- **Purpose:** Tracepoint definitions for task, channel backends, net listener.
- **Important symbols/config:** Events for lifecycle/state transitions (`handshake_*`, `listen_*`, `abort/wait`, etc.).
- **Dependencies:** QEMU tracing generation (`trace/trace-io.h`).
- **Integration role:** Observability layer for debugging runtime I/O state machines.
- **Risks:** Format string or argument mismatch can break trace builds/runtime diagnostics.
- **Study notes:** Map tracepoints to critical transitions when debugging hangs/timeouts.

### `sources/virtualization-containers/qemu/io/trace.h`
- **Purpose:** Include bridge to generated trace header.
- **Important symbols/config:** `#include "trace/trace-io.h"`.
- **Dependencies:** Generated tracing artifacts.
- **Integration role:** Single include used by I/O source files to emit tracepoints.
- **Risks:** Build dependency on generated header; missing generation breaks compile.
- **Study notes:** Minimal but required glue for trace instrumentation.

