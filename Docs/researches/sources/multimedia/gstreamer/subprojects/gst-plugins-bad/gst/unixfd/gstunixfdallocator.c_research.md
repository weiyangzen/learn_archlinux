# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfdallocator.c

Source group: `group-024503-06beb684966d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfd.c`
- **Purpose**: Shared protocol/runtime helpers for `unixfdsink`/`unixfdsrc`: command framing, payload parsing, UNIX socket creation, and plugin registration.
- **Important symbols/config**:
  - `Command { guint32 type, guint32 payload_size }` is fixed to 8 bytes for ABI/protocol stability across 32/64-bit.
  - Static size asserts for `MemoryPayload`, `NewBufferPayload`, `ReleaseBufferPayload` enforce wire-format expectations.
  - `gst_unix_fd_send_command()` sends header (and optional FD control message) then payload bytes.
  - `gst_unix_fd_receive_command()` receives header + optional payload + optional `GUnixFDList`.
  - Parsers: `gst_unix_fd_parse_new_buffer`, `gst_unix_fd_parse_release_buffer`, `gst_unix_fd_parse_caps`.
  - `gst_unix_fd_socket_new()` validates `GUnixSocketAddressType` and creates stream UNIX socket.
- **Dependencies**: GLib/GIO socket APIs, UNIX FD control messages, GStreamer error domain/types, plugin macros.
- **Integration role**: Protocol contract layer used by both source/sink implementations; central point for command compatibility.
- **Risks**:
  - No explicit upper bound on `command.payload_size` before allocation; hostile peer could force large allocations.
  - `send`/`receive` loops assume peer progress; stalled peer can block behavior.
  - Multiple FD control messages are treated as protocol error (strict behavior).
- **Study notes**:
  - Read together with `gstunixfd.h` for wire structs/enums.
  - Any protocol extension must preserve existing struct layout and backward behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfd.h`
- **Purpose**: Public/internal protocol definitions shared by sink/source code.
- **Important symbols/config**:
  - `CommandType`: `NEW_BUFFER`, `RELEASE_BUFFER`, `CAPS`, `EOS`.
  - `MemoryType`: `DEFAULT` vs `DMABUF`.
  - Wire payload structs: `MemoryPayload`, flexible-array `NewBufferPayload`, `ReleaseBufferPayload`.
  - Function declarations for send/receive/parse/socket helpers and element registration declarations.
- **Dependencies**: `gst/gst.h`, `gio/gio.h`, `gio/gunixfdlist.h`.
- **Integration role**: Single source of truth for message schema and helper API between producer (`unixfdsink`) and consumer (`unixfdsrc`).
- **Risks**:
  - Flexible-array payload requires strict length validation everywhere (implemented in parser).
  - Enum/value changes are protocol changes; mismatch breaks interoperability.
- **Study notes**:
  - `n_meta` exists in payload and is consumed by src via `gst_meta_deserialize`, so metadata serialization format compatibility matters.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfdallocator.c`
- **Purpose**: Custom allocator (`GstUnixFdAllocator`) extending `GstShmAllocator` with a reusable memory pool for copy-to-shm fallback.
- **Important symbols/config**:
  - Internal fields: `lock`, `pool` (`GList` of `GstMemory`), `flush`.
  - `gst_unix_fd_allocator_mem_dispose()` intercepts memory disposal and returns memory to pool unless flushing.
  - `gst_unix_fd_allocator_alloc()` reuses sufficiently large pooled memory; otherwise drops smallest undersized block to converge pool sizing.
  - `gst_unix_fd_allocator_flush()` empties pool and disables recycle path.
- **Dependencies**: GStreamer allocator/memory miniobject internals, GLib mutex/list.
- **Integration role**: Used by `unixfdsink` when original buffer memory is not FD-backed and must be copied into shared-memory FD.
- **Risks**:
  - Relies on overriding `GstMiniObject.dispose`; fragile if memory lifecycle assumptions change upstream.
  - Pool strategy is simple (first-fit + smallest eviction), may not be optimal under varied buffer sizes.
- **Study notes**:
  - Flush is used during property/state transitions to avoid stale pooled allocations and lifecycle races.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfdallocator.h`
- **Purpose**: Type declaration and public API for custom allocator.
- **Important symbols/config**:
  - `G_DECLARE_FINAL_TYPE(..., GstShmAllocator)` indicates specialization over shared-memory allocator.
  - API: `gst_unix_fd_allocator_new()`, `gst_unix_fd_allocator_flush()`.
- **Dependencies**: `gst/allocators/allocators.h`.
- **Integration role**: Narrow interface consumed by sink; hides pool/dispose internals.
- **Risks**:
  - Header intentionally minimal; behavior expectations (pooling/flush semantics) are implicit in `.c`.
- **Study notes**:
  - Useful checkpoint when tracing copy fallback path from sink render loop.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfdsink.c`
- **Purpose**: `GstBaseSink` element that publishes FD-backed buffers to multiple UNIX-socket clients with control protocol and backpressure option.
- **Important symbols/config**:
  - Properties:
    - `socket-path`, `socket-type` (mutable in READY),
    - `wait-for-connection` (since 1.26),
    - `min-memory-size` (since 1.28; `<0` disables copy fallback),
    - read-only `num-clients` (since 1.28).
  - Maintains accept loop on dedicated `GMainContext`/thread; each client has command source + buffer-ref table.
  - `copy_to_shm()` converts non-FD memory to shm FD memory via `GstUnixFdAllocator`.
  - `gst_unix_fd_sink_render()` builds `NewBufferPayload`, serializes metas, gathers FDs, enforces all-or-none DMABuf rule, sends to all clients.
  - Handles incoming `RELEASE_BUFFER` from clients to drop per-client retained refs.
- **Dependencies**: GStreamer base sink/core/meta APIs, allocators (`shm`, `fd`, `dmabuf`), GIO sockets/mainloop, GLib threading/sync.
- **Integration role**: Producer side of protocol; bridges normal pipeline buffers to shareable FD transport and broadcasts caps/EOS/frames.
- **Risks**:
  - Uses buffer pointer cast (`guint64 id`) as protocol identifier; assumes process-local pointer uniqueness/lifetime discipline.
  - Network/control errors remove clients mid-stream; behavior is drop-on-disconnect.
  - Blocking mode (`wait-for-connection`) can stall render until connection/unlock path is exercised.
  - Mixed DMABuf/non-DMABuf memory in one buffer is hard error.
- **Study notes**:
  - Timestamp conversion (`to_monotonic`) is key to cross-process clock interpretation; verify with non-monotonic pipeline clocks.
  - Allocator is reset on CAPS and PAUSED->READY transitions, signaling intended reconfiguration boundaries.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/gstunixfdsrc.c`
- **Purpose**: `GstPushSrc` element that connects to sink socket, reconstructs buffers from received FDs/payload, and sends release notifications when memories are no longer referenced.
- **Important symbols/config**:
  - Properties: `socket-path`, `socket-type`.
  - Holds allocator table by `MemoryType` (`fd` and `dmabuf` allocators).
  - `gst_unix_fd_src_create()` command loop:
    - `NEW_BUFFER`: validate payload, steal FDs, rebuild buffer/memory, deserialize metas, restore timestamps/flags/offsets.
    - `CAPS`: parse string and apply to base src.
    - `EOS`: return `GST_FLOW_EOS`.
  - `BufferContext` + weak refs on each received `GstMemory` trigger `release_buffer()` when all memories from a logical buffer are dropped.
  - Supports unlock via `GCancellable` for flushing state transitions.
- **Dependencies**: GStreamer pushsrc/base APIs, fd/dmabuf allocators, meta deserialize, GIO UNIX socket + cancellable.
- **Integration role**: Consumer side of protocol; converts control-plane + ancillary FDs back into pipeline buffers and lifecycle acks.
- **Risks**:
  - Protocol violations (wrong fd count, malformed metas, unknown memory type) are fatal flow errors.
  - Release signaling depends on weak-ref callbacks; lifecycle edge cases can leak until socket close if not reached.
  - Timestamp restoration depends on clock-diff math symmetry with sink.
- **Study notes**:
  - `again:` loop intentionally skips non-buffer commands until actual output buffer or terminal flow result.
  - Stop path explicitly removes weak refs to avoid late callbacks after teardown.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/unixfd/meson.build`
- **Purpose**: Build wiring for `gstunixfd` plugin in `gst-plugins-bad`.
- **Important symbols/config**:
  - Source list includes protocol helpers, allocator, sink, source.
  - Feature gate: `get_option('unixfd').disabled()` short-circuits subdir.
  - Dependency gate: `gio-unix-2.0` required per option; missing dep skips build.
  - Links against `gstbase`, `gstreamer-allocators-1.0`, `gio`, `gio-unix`.
  - Registers doc source mapping in `plugin_sources`.
- **Dependencies**: Meson options + GStreamer/GIO dev packages.
- **Integration role**: Controls whether plugin is compiled/installed and ensures required UNIX FD transport dependency exists.
- **Risks**:
  - Silent `subdir_done()` paths can make feature absence look like runtime missing plugin if build logs are ignored.
- **Study notes**:
  - Check project `meson_options.txt` for `unixfd` default and packaging implications.

