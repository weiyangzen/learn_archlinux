# Research: sources/virtualization-containers/qemu/nbd/client-connection.c

Source group: `group-036521-6fe9d2103818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/nbd/client-connection.c`
- **Purpose:** Async connection manager for NBD client sockets, including optional negotiation, TLS channel handoff, background retry, and coroutine wake/cancel behavior.
- **Important symbols/config:** `NBDClientConnection`; lifecycle APIs `nbd_client_connection_new()`, `nbd_client_connection_release()`; async entry `nbd_co_establish_connection()`; cancel hook `nbd_co_establish_connection_cancel()`; retry toggle `nbd_client_connection_enable_retry()`; backoff in `connect_thread_func()` (`1..16s`).
- **Dependencies:** QEMU threading/mutex/coroutines (`QemuThread`, `QemuMutex`, `aio_co_wake`, `qemu_coroutine_yield`), socket/channel APIs (`QIOChannelSocket`, `qio_channel_shutdown`), negotiation in `nbd_receive_negotiate()`.
- **Integration role:** Sits above raw socket connect and below block layer open path; provides reusable “attempt in background then steal success channel” semantics for `nbd` block driver connection establishment.
- **Risks:** Single-waiter contract (`assert(!conn->wait_co)`); subtle ownership transfer between `sioc`/`ioc` during TLS success/failure; cancellation only wakes waiter, does not stop thread directly.
- **Study notes:** `updated_info` intentionally clears string input pointers after negotiation; detached cleanup path is split between thread and caller to avoid races.

## `sources/virtualization-containers/qemu/nbd/client.c`
- **Purpose:** NBD client protocol implementation: option negotiation, TLS upgrade, export/meta-context discovery, request encode, and reply decode.
- **Important symbols/config:** `nbd_receive_negotiate()`, `nbd_start_negotiate()`, `nbd_opt_info_or_go()`, `nbd_receive_export_list()`, `nbd_send_request()`, `nbd_receive_reply()`; mode ladder `NBD_MODE_*`; option fallback behavior (`GO` -> `LIST` -> `EXPORT_NAME`).
- **Dependencies:** `nbd-internal.h` wire constants/helpers, QIO channels/TLS, GLib main loop for TLS handshake completion callback, Linux ioctls (`NBD_SET_*`, `NBD_DO_IT`) under `__linux__`.
- **Integration role:** Primary client-side protocol engine used by higher-level block driver code; also contains Linux kernel NBD handoff helpers.
- **Risks:** Many protocol branches and fallbacks; strict length/format checks can disconnect on malformed replies; mixed simple/structured/extended header acceptance trades interoperability vs stricter enforcement.
- **Study notes:** Error handling is intentionally verbose and uses `NBD_OPT_ABORT` as a courtesy on many negotiation failures; meta-context negotiation currently has a “simple” dirty-bitmap hack called out by TODO.

## `sources/virtualization-containers/qemu/nbd/common.c`
- **Purpose:** Shared NBD utility code: dropping bytes from channel, enum/code lookup helpers, errno translation, and Unix socket send-buffer tuning.
- **Important symbols/config:** `nbd_drop()`, `nbd_opt_lookup()`, `nbd_rep_lookup()`, `nbd_info_lookup()`, `nbd_cmd_lookup()`, `nbd_reply_type_lookup()`, `nbd_errno_to_system_errno()`, `nbd_mode_lookup()`, `nbd_set_socket_send_buffer()`.
- **Dependencies:** QIO read helpers, trace hooks, platform guards for send-buffer tuning on `AF_UNIX` for Linux/macOS.
- **Integration role:** Support layer used by both client and server for diagnostics, protocol decoding logs, and performance tuning.
- **Risks:** `nbd_drop()` behavior depends on `nbd_read` return semantics; lookup defaults to `"<unknown>"` can mask unsupported additions if tracing isn’t watched.
- **Study notes:** Send-buffer optimization is explicitly empirical (2 MiB) and only applied to Unix stream sockets.

## `sources/virtualization-containers/qemu/nbd/meson.build`
- **Purpose:** Build wiring for NBD sources.
- **Important symbols/config:** `block_ss` includes `client.c`, `client-connection.c`, `common.c`; `blockdev_ss` includes `server.c`.
- **Dependencies:** QEMU Meson subsystem split between generic block code and block device server code.
- **Integration role:** Defines compilation/link placement boundaries for client/common vs server.
- **Risks:** Misplacement here can create missing symbol/link issues across `block_ss` and `blockdev_ss`.
- **Study notes:** Clear separation suggests server code is only needed in blockdev-enabled builds.

## `sources/virtualization-containers/qemu/nbd/nbd-internal.h`
- **Purpose:** Internal NBD protocol constants and shared declarations.
- **Important symbols/config:** Request/reply sizes (`NBD_REQUEST_SIZE`, `NBD_EXTENDED_REQUEST_SIZE`), magic values (`NBD_INIT_MAGIC`, `NBD_OPTS_MAGIC`, etc.), Linux ioctl constants, inline `nbd_write()`, declarations for `nbd_drop()` and `nbd_set_socket_send_buffer()`.
- **Dependencies:** Public `block/nbd.h`, block backend and TLS channel headers, endian helpers.
- **Integration role:** Central contract between `client.c`, `server.c`, and `common.c` for wire format and helper API.
- **Risks:** Any mismatch in size/magic constants causes protocol breakage; ioctl constants are platform-sensitive.
- **Study notes:** Comments anchor protocol reference to external NBD spec repo; header mixes cross-platform protocol values with Linux-specific control-plane constants.

## `sources/virtualization-containers/qemu/nbd/server.c`
- **Purpose:** Full NBD server implementation: export lifecycle, negotiation/TLS/options, request parsing, coroutine-based execution, and reply generation (simple/structured/extended).
- **Important symbols/config:** Core structs `NBDExport`, `NBDClient`, `NBDMetaContexts`; export driver `blk_exp_nbd`; negotiation handlers (`nbd_negotiate_*`); request path (`nbd_co_receive_request()`, `nbd_handle_request()`); max in-flight requests `MAX_NBD_REQUESTS=16`; block-status extent cap `NBD_MAX_BLOCK_STATUS_EXTENTS`.
- **Dependencies:** Block layer (`blk_*`, `bdrv_*`), coroutine/AioContext scheduling, TLS channel APIs, dirty bitmap APIs, export framework.
- **Integration role:** Bridges QEMU block exports to NBD network protocol; enforces negotiation policy and translates block operations to protocol replies.
- **Risks:** High concurrency complexity (main thread vs export AioContext vs coroutines); quiesce/drain transitions are race-sensitive; payload/length handling for extended/block-status must stay consistent to avoid desync/disconnect.
- **Study notes:** Meta-context negotiation supports `base:allocation`, `qemu:allocation-depth`, and per-bitmap `qemu:dirty-bitmap:*`; structured and extended reply paths share normalization but differ in on-wire width.

## `sources/virtualization-containers/qemu/nbd/trace-events`
- **Purpose:** Tracepoint catalog for NBD client/common/server/connection behavior.
- **Important symbols/config:** Event families for negotiation, option/reply parsing, TLS handshake, request decode, reply send, compliance warnings, and retry sleep (`nbd_connect_thread_sleep`).
- **Dependencies:** Generated tracing backend (`trace/trace-nbd.h`) consumed via `trace.h`.
- **Integration role:** Observability layer critical for debugging protocol mismatch, negotiation fallback, and coroutine/request-flow issues.
- **Risks:** Trace coverage is broad but diagnostic quality depends on runtime trace configuration; no functional guarantees.
- **Study notes:** Includes compliance-oriented events (wrong header, non-compliant payload/alignment) useful for interoperability investigations.

## `sources/virtualization-containers/qemu/nbd/trace.h`
- **Purpose:** Thin include wrapper to generated NBD trace declarations.
- **Important symbols/config:** `#include "trace/trace-nbd.h"`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Standardizes trace include across NBD source files.
- **Risks:** Build-time dependency on generated trace header availability.
- **Study notes:** No logic; purely integration glue for tracing.

