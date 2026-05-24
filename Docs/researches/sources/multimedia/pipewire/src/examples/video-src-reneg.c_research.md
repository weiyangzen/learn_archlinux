# Research: sources/multimedia/pipewire/src/examples/video-src-reneg.c

Source group: `group-025618-9b55b0fc3986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/examples/video-src-reneg.c`

- **Purpose**: Demonstrates a PipeWire video producer that periodically renegotiates output format (alternating `640x480` and `320x240`) while streaming.
- **Core symbols**:
  - `struct data`: stream state, timers (`timer`, `reneg_timer`), negotiated format, stride, animation state.
  - `on_process()`: fills frame data, updates metadata (`Header`, `VideoDamage`, `VideoCrop`, `Cursor`), queues buffer.
  - `on_stream_param_changed()`: parses `SPA_PARAM_Format`, computes stride, sends `SPA_PARAM_Buffers` + metadata requirements.
  - `on_reneg_timeout()`: sends new `SPA_PARAM_EnumFormat` to trigger renegotiation.
- **Configuration/negotiation details**:
  - Uses `PW_STREAM_FLAG_ALLOC_BUFFERS` and explicitly allocates `MemFd` buffers in `on_stream_add_buffer()`.
  - Buffer params request 1 block, `MemFd` data type, buffer count range `2..MAX_BUFFERS` default `8`.
  - Metadata requested: `SPA_META_Header`, `SPA_META_VideoDamage`, `SPA_META_VideoCrop`, `SPA_META_Cursor`.
- **Dependencies**:
  - PipeWire: `pw_thread_loop`, `pw_stream_*`, timer/signal APIs.
  - SPA: video format parsing/building, metadata structs, pod builder.
  - OS: `memfd_create` (guarded), `ftruncate`, `mmap`, `fcntl` seals, `close`.
- **Integration role**:
  - Example of producer-side dynamic format change handling and buffer lifecycle ownership under thread-loop model.
- **Risks/edge cases**:
  - `on_stream_add_buffer()` does not clean up partially created resources on intermediate failure paths.
  - `on_stream_remove_buffer()` assumes `d[0].data`/`fd` are valid.
  - Renegotiation every second can stress consumers not robust to frequent format changes.
- **Study notes**:
  - Compare with `video-src.c` to isolate renegotiation-specific logic (`reneg_timer`, `on_reneg_timeout`, `ALLOC_BUFFERS` path).
  - Good reference for metadata-rich producer buffers and explicit memfd sharing.

---

## `sources/multimedia/pipewire/src/examples/video-src-sync.c`

- **Purpose**: Demonstrates video source explicit synchronization via `SPA_META_SyncTimeline`, including optional RELEASE feature negotiation.
- **Core symbols**:
  - `struct data`: flags `with_synctimeline`, `with_synctimeline_release`, `force_synctimeline_release`; tracks buffer count and stream state.
  - `on_stream_param_changed()`: negotiates either 3-block buffers (data + 2 sync fds) with sync meta, plus fallback 1-block buffers.
  - `on_stream_add_buffer()`: allocates memfd video data and `eventfd` sync objects when sync timeline metadata exists.
  - `on_process()`: waits on release point when promised, writes acquire point signal, sets `UNSCHEDULED_RELEASE` by default.
- **Configuration/CLI**:
  - `-S/--sync`: enable SyncTimeline negotiation.
  - `-R/--release`: request RELEASE feature.
  - `-F/--force-release`: make RELEASE mandatory (`SPA_POD_PROP_FLAG_MANDATORY`).
  - `-r/--remote`: connect to selected PipeWire remote.
- **Dependencies**:
  - PipeWire main loop/context/core/stream APIs.
  - SPA metadata/feature helpers (`spa_buffer_has_meta_features`, timeline flags).
  - OS IPC primitives: `eventfd`, `read`, `write`, memfd/mmap lifecycle.
- **Integration role**:
  - Advanced example for producer/consumer buffer reuse coordination and reliability/exclusivity property tuning.
  - Updates node properties at first buffer (`PW_KEY_NODE_EXCLUSIVE`, `PW_KEY_NODE_RELIABLE`) based on negotiated sync capability.
- **Risks/edge cases**:
  - Blocking `read()` on release fd in process path may stall frame production if peer misbehaves.
  - Partial failure in sync-fd setup can leak already created fd/mapping.
  - Fallback path exists, but behavior differences (reliability assumptions) are significant and easy to misread.
- **Study notes**:
  - Key file for understanding PipeWire explicit sync negotiation semantics and metadata feature compatibility behavior.

---

## `sources/multimedia/pipewire/src/examples/video-src.c`

- **Purpose**: Baseline PipeWire video source example using `pw_stream` with timer-driven frame production and standard metadata.
- **Core symbols**:
  - `struct data`: loop/context/core/stream handles, negotiated format/stride, animation counters.
  - `on_process()`: generates test pattern and metadata (`Header`, `VideoDamage`, `VideoCrop`, `Cursor`).
  - `on_stream_param_changed()`: handles `SPA_PARAM_Format`, replies with buffer and metadata requirements.
  - `on_stream_state_changed()`: starts/stops timer depending on stream state and `driving`/`lazy` relation.
- **Configuration/negotiation details**:
  - Connect flags: `PW_STREAM_FLAG_DRIVER | PW_STREAM_FLAG_MAP_BUFFERS`.
  - Sends `SPA_PARAM_EnumFormat` (BGRA, framerate 25, size range).
  - Also sends output `SPA_PARAM_Tag` and `SPA_PARAM_Capability` dictionaries; prints received `Tag`/`PeerCapability`.
- **Dependencies**:
  - PipeWire main-loop and stream APIs.
  - SPA pod/tag/dict/video format helpers and debug format/pod dump functions.
  - No manual memfd allocation in this example (mapped buffers handled by stream flags/server negotiation).
- **Integration role**:
  - Canonical starter producer example; foundation for understanding the more advanced renegotiation and sync variants.
- **Risks/edge cases**:
  - Assumes buffer `datas[0].data` availability; no richer recovery when absent.
  - Simple synthetic frame generation and fixed `BPP=4` are format-assumption-heavy.
- **Study notes**:
  - Use as the reference baseline before reading `video-src-reneg.c` (dynamic format changes) and `video-src-sync.c` (explicit sync timeline).

