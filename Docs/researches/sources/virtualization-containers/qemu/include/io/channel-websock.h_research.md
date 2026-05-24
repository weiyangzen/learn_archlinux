# Research: sources/virtualization-containers/qemu/include/io/channel-websock.h

Source group: `group-036438-f14c59306797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/io/channel-buffer.h`
- **Purpose:** In-memory `QIOChannel` backend for reading/writing against a growable byte buffer.
- **Important symbols/config:** `TYPE_QIO_CHANNEL_BUFFER`, `QIOChannelBuffer`, fields `capacity/usage/offset/data`, constructor `qio_channel_buffer_new(size_t capacity)`.
- **Dependencies:** `io/channel.h` (base channel contract), `qom/object.h` (QOM type system).
- **Integration role:** Useful for tests, protocol staging, or adapters that need channel semantics without kernel I/O.
- **Risks:** Offset/usage/capacity bookkeeping bugs can cause overruns, truncation, or stale reads if implementation is sloppy.
- **Study notes:** Check corresponding `.c` for resize policy and whether reads consume data or just advance `offset`.

### `sources/virtualization-containers/qemu/include/io/channel-command.h`
- **Purpose:** `QIOChannel` over an external process stdio, enabling I/O to spawned commands.
- **Important symbols/config:** `QIOChannelCommand` (`writefd`, `readfd`, `pid`, optional Win32 `blocking`), `qio_channel_command_new_spawn(argv, flags, errp)`.
- **Dependencies:** `io/channel.h`, `qom/object.h`, GLib process types (`GPid`).
- **Integration role:** Bridges QEMU channel APIs to helper processes/filters.
- **Risks:** Process lifecycle, fd leak risks, and deadlocks if one side blocks; mode flags (`O_RDONLY/O_WRONLY/O_RDWR`) must match intended direction.
- **Study notes:** Verify how close/shutdown handles child termination and whether stderr is captured or ignored.

### `sources/virtualization-containers/qemu/include/io/channel-file.h`
- **Purpose:** File-descriptor-backed channel for regular files, devices, FIFOs, and pipes.
- **Important symbols/config:** `QIOChannelFile` with `fd`; constructors `new_fd`, `new_dupfd`, `new_path`.
- **Dependencies:** `io/channel.h`, `qom/object.h`, POSIX open/dup semantics.
- **Integration role:** Standard adapter from filesystem/device fd world into generic channel APIs.
- **Risks:** Ownership confusion (`new_fd` transfers ownership; `new_dupfd` duplicates); socket use is discouraged for portability/functionality reasons.
- **Study notes:** Confirm which optional channel features this backend advertises (seek, shutdown, etc.) in implementation.

### `sources/virtualization-containers/qemu/include/io/channel-null.h`
- **Purpose:** Sink/source-null channel: drops writes and returns EOF on reads.
- **Important symbols/config:** `QIOChannelNull` with `closed` flag; `qio_channel_null_new()`.
- **Dependencies:** `io/channel.h`, `qom/object.h`.
- **Integration role:** Useful as a dummy endpoint in tests or to disable I/O paths cleanly.
- **Risks:** **Header guard bug:** uses `QIO_CHANNEL_FILE_H` in `#ifndef/#define` instead of null-specific macro; can cause include collisions with `channel-file.h`.
- **Study notes:** Validate close semantics around `closed` and whether write success simulates full write or zero-byte write.

### `sources/virtualization-containers/qemu/include/io/channel-socket.h`
- **Purpose:** Socket transport channel (UNIX/TCP/datagram) with sync/async connect/listen helpers.
- **Important symbols/config:** `QIOChannelSocket` fields include `fd`, cached local/remote addresses, zero-copy counters/state, blocking flag; APIs for `connect_*`, `listen_*`, `dgram_*`, `accept`, address getters, send-buffer tuning.
- **Dependencies:** `io/channel.h`, `io/task.h` (async completion), `qemu/sockets.h`, `qom/object.h`.
- **Integration role:** Primary network channel backend used by higher wrappers (TLS/websock) and listener management.
- **Risks:** Async APIs rely on active main loop/context; zero-copy queue/flush semantics can surprise callers if buffers mutate before send completion.
- **Study notes:** Follow interactions with `qio_channel_flush()` and how zero-copy fallback/error accounting is surfaced.

### `sources/virtualization-containers/qemu/include/io/channel-tls.h`
- **Purpose:** TLS wrapper channel layered over another `QIOChannel` (`master`), acting as client or server.
- **Important symbols/config:** `QIOChannelTLS` with `master`, `QCryptoTLSSession`, shutdown state, handshake/bye tags; constructors `new_server/new_client`; async `handshake`; `bye`; session getter.
- **Dependencies:** `io/channel.h`, `io/task.h`, `crypto/tlssession.h`, `qom/object.h`.
- **Integration role:** Security layer that preserves channel abstraction for encrypted transport.
- **Risks:** Mandatory handshake before I/O; incorrect hostname/ACL setup weakens authentication; shutdown ordering between TLS and master channel can be subtle.
- **Study notes:** Inspect implementation for certificate validation behavior and how handshake errors propagate through `QIOTask`.

### `sources/virtualization-containers/qemu/include/io/channel-util.h`
- **Purpose:** Utility helpers for channel creation and AIO fd handler registration.
- **Important symbols/config:** `qio_channel_new_fd(fd, errp)` auto-selects socket vs file channel; `qio_channel_util_set_aio_fd_handler(...)` sets/clears handlers with separate read/write contexts.
- **Dependencies:** `io/channel.h`, AioContext/IOHandler types from QEMU core.
- **Integration role:** Convenience glue to reduce repeated fd classification and event hookup logic.
- **Risks:** Handler replacement semantics are context-sensitive; passing wrong context/null combination may unintentionally keep or clear callbacks.
- **Study notes:** Compare with `qio_channel_set_aio_fd_handler()` semantics in base channel API.

### `sources/virtualization-containers/qemu/include/io/channel-watch.h`
- **Purpose:** Helper APIs to create `GSource` watches for channel-backed fd/socket readiness.
- **Important symbols/config:** `qio_channel_create_fd_watch`, `..._socket_watch`, `..._fd_pair_watch`.
- **Dependencies:** `io/channel.h`, GLib `GSource`/`GIOCondition`.
- **Integration role:** Shared watch-building primitives used by channel backends.
- **Risks:** Platform differences matter (plain files and Win32 socket limitations called out); wrong watch type can silently fail to notify.
- **Study notes:** Trace which backend uses pair-watch (pipes/unidirectional fds) vs single-fd watch.

### `sources/virtualization-containers/qemu/include/io/channel-websock.h`
- **Purpose:** WebSocket protocol wrapper channel (server-side) over a master channel, intended for VNC/noVNC style usage.
- **Important symbols/config:** `QIOChannelWebsock` buffers (`encinput/encoutput/rawinput`), frame state (`payload_remain`, `pong_remain`, `mask`, `opcode`), task/watch tags, error/eof state; `new_server`; async `handshake`.
- **Dependencies:** `io/channel.h`, `io/task.h`, `qemu/buffer.h`, `qom/object.h`.
- **Integration role:** Protocol translation layer enabling websocket clients to speak to internal channel consumers.
- **Risks:** Explicitly “crude” and not full protocol support; potential interoperability limits and frame-handling edge cases.
- **Study notes:** Review implementation for supported opcodes/extensions and masking/fragmentation behavior.

### `sources/virtualization-containers/qemu/include/io/channel.h`
- **Purpose:** Core abstract I/O channel interface and common utility API across all transports/wrappers.
- **Important symbols/config:** `QIOChannel`, `QIOChannelClass`; feature flags (`FD_PASS`, `SHUTDOWN`, `LISTEN`, `WRITE_ZERO_COPY`, `SEEKABLE`, etc.); error sentinel `QIO_CHANNEL_ERR_BLOCK`; read/write flags; coroutine-aware `*_all` and wait/yield APIs.
- **Dependencies:** QOM (`qom/object.h`), coroutine core, AIO subsystem.
- **Integration role:** Unifies synchronous, non-blocking, coroutine, fd-passing, seek, watch, and shutdown behaviors across diverse backends.
- **Risks:** Contract-heavy API: subclass callbacks must obey blocking/fd-state/thread-safety rules; misuse of contexts/coroutines can deadlock or cause reentrancy issues.
- **Study notes:** This header is the semantic anchor; study it before backend-specific files to understand guarantees and optional capability checks.

### `sources/virtualization-containers/qemu/include/io/dns-resolver.h`
- **Purpose:** DNS resolution service for `SocketAddress`, separated from socket creation.
- **Important symbols/config:** singleton `qio_dns_resolver_get_instance`; sync lookup; async lookup + result extraction via `QIOTask`.
- **Dependencies:** `qapi/qapi-types-sockets.h`, `qom/object.h`, `io/task.h`.
- **Integration role:** Provides portable async DNS path (often via worker threads) for networking modules.
- **Risks:** Caller-owned result arrays require careful freeing; sync lookup can block arbitrarily long.
- **Study notes:** Included examples document intended call patterns and error aggregation across multiple resolved addresses.

### `sources/virtualization-containers/qemu/include/io/net-listener.h`
- **Purpose:** Multi-socket listener manager for accepting clients across one or more listening sockets.
- **Important symbols/config:** `QIONetListener` with array of listener sources, context/aio_context selection, lock-protected callback state; APIs to open/add sockets, register client callback, wait synchronously, disconnect, inspect sockets.
- **Dependencies:** `io/channel-socket.h`, QOM, AIO/GLib contexts, mutex.
- **Integration role:** Higher-level accept loop abstraction handling IPv4/IPv6 and multi-address listening under one object.
- **Risks:** Thread-safety caveat for `set_client_aio_func`; context ownership and callback lifetime need discipline.
- **Study notes:** Review how it transitions between callback-driven mode and `wait_client` blocking mode.

### `sources/virtualization-containers/qemu/include/io/task.h`
- **Purpose:** Generic async task primitive for completion callbacks, error propagation, and optional threaded workers.
- **Important symbols/config:** `QIOTask`, callback/worker typedefs, lifecycle (`new/free/complete`), threaded execution (`run_in_thread`, `wait_thread`), result/error getters/setters.
- **Dependencies:** QOM `Object`, GLib data types/callback conventions, QEMU `Error`.
- **Integration role:** Shared async foundation used by socket/tls/websock/dns and other subsystems.
- **Risks:** Lifetime/order pitfalls: `task` may be freed after completion callback; `wait_thread` has strict thread-context preconditions.
- **Study notes:** The in-header examples are practical and worth mapping to real call sites to understand safe ownership/error patterns.

