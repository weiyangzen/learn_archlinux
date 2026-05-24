# Research: sources/multimedia/pipewire/src/modules/module-vban/stream.c

Source group: `group-025649-272a9ee57015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/src/modules/module-vban/audio.c`

**Purpose**
- Implements VBAN audio data-path logic for both directions:
  - Playback: consume network-received audio from ringbuffer and feed PipeWire stream.
  - Capture: consume PipeWire audio buffers, packetize, and emit VBAN packets.

**Important symbols / configuration**
- `vban_audio_process_playback`: pulls from `impl->ring`, handles underrun/overrun, uses `spa_dll_update()` to adjust `pw_stream_set_rate()` toward `impl->target_buffer`.
- `vban_audio_receive`: parses `vban_header`, derives write timestamp from `n_frames`, synchronizes/reset logic via `impl->have_sync`.
- `vban_audio_flush_packets`: sends fixed-size packet chunks of `impl->psamples`; increments `header.n_frames`.
- `vban_audio_process_capture`: writes captured PCM into ringbuffer at graph-derived timestamp, then flushes packets.
- `vban_audio_init`: binds process callback by direction and installs `receive_vban`.

**Dependencies**
- PipeWire stream buffer API: `pw_stream_dequeue_buffer`, `pw_stream_queue_buffer`, `pw_stream_set_rate`.
- SPA ringbuffer and control helpers: `spa_ringbuffer_*`, `spa_dll_*`, `SPA_*` macros.
- VBAN framing via `struct vban_header` and `vban_stream_emit_send_packet()` callback.

**Integration role**
- Acts as the audio backend included by `stream.c`, sharing `struct impl`.
- Uses stream-level parameters (`stride`, `rate`, `target_buffer`, `psamples`, `header`) initialized in `vban_stream_new`.

**Risks**
- Sync fragility: frame/sample count changes (`samples_per_frame`, `n_frames`) can force resync and audible glitches.
- Rate-correction stability depends on `target_buffer`, `max_error`, DLL bandwidth.
- Timestamp arithmetic and buffer mask assumptions rely on power-of-two ring sizes.
- Underrun path zero-fills, preserving continuity but hiding persistent transport issues.

**Study notes**
- Compare logic with RTP-style jitter buffering (comment references module-rtp behavior).
- Trace transitions of `have_sync/first` to understand startup and recovery behavior.
- Validate capture/playback timestamp domains against PipeWire graph clock conversion.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-vban/midi.c`

**Purpose**
- Implements VBAN MIDI handling:
  - Playback: reconstruct SPA MIDI sequence events from received packet data.
  - Capture: parse outgoing SPA MIDI sequence and emit VBAN MIDI packets.

**Important symbols / configuration**
- `vban_midi_process_playback`: reads serialized SPA sequence blobs from ringbuffer and schedules controls into output buffer window (`timestamp + duration`).
- `parse_varlen` / `get_midi_size`: MIDI message length parsing, including varlen SysEx/meta sizing guards.
- `vban_midi_receive_midi`: converts incoming packet bytes into SPA sequence controls (`SPA_CONTROL_Midi`) and appends into ringbuffer.
- `vban_midi_flush_packets`: packs MIDI events into MTU-bounded VBAN payloads, increments `header.n_frames`.
- `vban_midi_process_capture`: parses input SPA sequence and flushes packets.
- `vban_midi_init`: binds callbacks and receive function.

**Dependencies**
- SPA POD builder/parser and sequence/control APIs.
- SPA ringbuffer for packet-level buffering (`BUFFER_SIZE2` half-buffer path).
- VBAN stream send callback and VBAN header sequence tracking.

**Integration role**
- Control-subtype path selected by `stream.c` (`sess.media=midi`).
- Reuses shared `impl` fields (`mtu`, `header`, `n_frames`, `have_sync`, `io_position`, `rate`).

**Risks**
- MIDI parser is strict: unsupported/running-status forms may be dropped as invalid.
- Packet framing uses raw concatenated MIDI events; timing detail is coarse (`timestamp` currently constant in receive path).
- Potential data loss under overflow (`filled > BUFFER_SIZE2`) or MTU oversize events skipped.
- Frame mismatch resets sync (`have_sync=false`), potentially causing jitter in event delivery.

**Study notes**
- Review how `timestamp` and `rate` are intended in `vban_midi_flush_packets` (params currently not used for per-event timing).
- Check whether upstream guarantees MIDI byte-stream form compatible with `get_midi_size`.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-vban/stream.c`

**Purpose**
- Core VBAN stream object implementation: configuration, PipeWire stream creation, media-mode dispatch, lifecycle, and public API glue.

**Important symbols / configuration**
- Buffer constants: `BUFFER_SIZE`, `BUFFER_MASK`, `BUFFER_SIZE2`, `BUFFER_MASK2`.
- `struct impl`: shared state across audio/midi includes (ringbuffer, sync flags, timing, header, callbacks).
- Media format table `audio_format_info[]`: maps SPA subtype/format to VBAN datatype bits and sample sizes.
- `vban_stream_new`:
  - Reads `sess.media` (`audio`/`midi`), format/rate/channel props.
  - Initializes VBAN header fields (`format_SR`, `format_bit`, stream name).
  - Computes `psamples`, `target_buffer`, `max_error`, node latency/rate props.
  - Chooses `vban_audio_init` or `vban_midi_init`.
  - Connects `pw_stream` with appropriate enum format params/flags.
- State handlers: `on_stream_state_changed`, `stream_start`, `stream_stop`, `stream_io_changed`.

**Dependencies**
- PipeWire core/stream APIs and SPA audio/control/ringbuffer/dll/json utilities.
- Local protocol headers: `vban.h`, `stream.h`.
- Includes `audio.c` and `midi.c` directly, sharing private internals.

**Integration role**
- Central module boundary consumed by higher-level module-vban logic through `vban_stream_*` API.
- Emits callbacks to owner via `vban_stream_events` (`send_packet`, `state_changed`, etc.).
- Routes inbound network packets via `vban_stream_receive_packet -> impl->receive_vban`.

**Risks**
- Tight coupling through `.c` inclusion pattern can make maintenance/refactoring harder.
- Property-driven behavior has many fallback defaults; mis-set props can alter latency/packetization significantly.
- Sync reset on pause and error paths may cause startup transients.
- `always_process` exists in state logic but not shown as configured in provided snippet.

**Study notes**
- Key control knobs for behavior tuning: `net.mtu`, `vban.ptime`, `sess.latency.msec`, `sess.min-ptime`, `sess.max-ptime`, `midi.rate`.
- Follow `target_buffer` + DLL correction path into `audio.c` for end-to-end drift handling.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-vban/stream.h`

**Purpose**
- Public interface and defaults for module-vban stream abstraction.

**Important symbols / configuration**
- Defaults: `DEFAULT_FORMAT`, `DEFAULT_RATE`, `DEFAULT_POSITION`, `DEFAULT_MTU`, ptime bounds, session latency, `ERROR_MSEC`.
- `struct vban_stream_events`: callback contract for lifecycle and network output (`send_packet`).
- API:
  - `vban_stream_new(...)`
  - `vban_stream_destroy(...)`
  - `vban_stream_receive_packet(...)`
  - `vban_stream_get_time(...)`

**Dependencies**
- Relies on PipeWire types (`pw_core`, `pw_properties`, `pw_direction`) and POSIX `iovec` usage in callback signature.

**Integration role**
- Boundary between module-vban transport/session logic and this stream engine.
- Encapsulates private `impl` while exposing callback-driven packet I/O.

**Risks**
- Defaults may be unsuitable for all links (latency/ptime tradeoffs).
- Event interface assumes consumer handles packet send threading/timing correctly.

**Study notes**
- Use as the stable API map when tracing call flow from outer module to audio/midi internals.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-vban/vban.h`

**Purpose**
- Defines VBAN protocol structures/constants used by module-vban implementation.

**Important symbols / configuration**
- `struct vban_header` (packed): signature, sample-rate index/protocol bits, sample/channel counts, datatype bits, stream name, frame counter.
- Size limits: `VBAN_PROTOCOL_MAX_SIZE`, `VBAN_HEADER_SIZE`, `VBAN_DATA_MAX_SIZE`, max channels/samples.
- Protocol/datatype enums: audio/serial/text/service classes, codec/datatype constants.
- Sample rate table `vban_SR[]` and helper `vban_sr_index(rate)`.
- Serial bitrate constants and `vban_BPSList[]` with static size assert.

**Dependencies**
- Minimal C/stdint + SPA defs macros (`SPA_N_ELEMENTS`, static assert helpers).

**Integration role**
- Canonical protocol contract used by `stream.c`, `audio.c`, and `midi.c` for packet construction/parsing and capability checks.

**Risks**
- `packed` header and direct casting from network buffer can be sensitive to alignment/endianness assumptions.
- Hardcoded tables constrain accepted rates/bitrates; unsupported values fail initialization or interop.

**Study notes**
- Verify whether `n_frames` endianness is handled consistently across peers (code shown reads/writes directly).
- `format_SR` doubles as protocol selector in MIDI path (`VBAN_PROTOCOL_SERIAL | VBAN_BPS_115200`), so interpretation is mode-dependent.

