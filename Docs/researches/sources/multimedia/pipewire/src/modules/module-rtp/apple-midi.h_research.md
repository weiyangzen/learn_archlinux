# Research: sources/multimedia/pipewire/src/modules/module-rtp/apple-midi.h

Source group: `group-025644-54d36dee27b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-rtp/apple-midi.h`
- **Purpose:** Defines packed wire structs and command constants for AppleMIDI (RTP-MIDI control/session signaling).
- **Important symbols/config:** `struct rtp_apple_midi`, `rtp_apple_midi_ck` (clock sync), `rtp_apple_midi_rs` (resend), `APPLE_MIDI_CMD_*` (`IN/NO/OK/CK/BY/RS`).
- **Dependencies:** `<stdint.h>` only; C/C++ compatible header guards.
- **Integration role:** Shared protocol layout used by RTP module code (`stream.c` includes it); likely consumed by control/session handlers elsewhere in module-rtp.
- **Risks:** `packed` structs + raw network parsing require strict endian handling by callers; `char name[0]` is compiler-extension/FAM-style usage.
- **Study notes:** Verify all fields are interpreted in network byte order where read/written.

## `sources/multimedia/pipewire/src/modules/module-rtp/audio.c`
- **Purpose:** RTP PCM path implementation for receive/playback and capture/send, including buffering, timing correction, resend, and optional PTP-separated sender.
- **Important symbols/config:** `rtp_audio_process_playback`, `rtp_audio_receive`, `rtp_audio_process_capture`, `rtp_audio_flush_packets`, `rtp_audio_send_packets`, `setup_ptp_sender`; modes via `impl->direct_timestamp`, `target_buffer`, `psamples`.
- **Dependencies:** PipeWire stream/filter APIs, SPA ringbuffer/DLL/timer primitives, RTP header definitions/callbacks, timerfd via SPA system.
- **Integration role:** Registered by `rtp_audio_init()` into `impl` function pointers/events; core media path for raw audio subtype in `stream.c`.
- **Risks:** Complex clock-domain logic (driver time, RTP time, PTP time), discontinuity handling, over/underrun branches, and index wrap-around make regressions easy; behavior differs materially between direct timestamp and constant-delay modes.
- **Study notes:** Key invariant is write at `timestamp + target_buffer`; read side policy changes by mode. Clearing consumed ringbuffer regions is deliberate to avoid stale-data replay.

## `sources/multimedia/pipewire/src/modules/module-rtp/midi.c`
- **Purpose:** RTP-MIDI receive/depacketize and send/packetize logic using SPA POD sequences as internal event representation.
- **Important symbols/config:** `rtp_midi_process_playback`, `rtp_midi_receive_midi`, `rtp_midi_flush_packets`, helpers `parse_varlen`, `get_midi_size`, `write_event`, `parse_journal`; uses `impl->corr`, `target_buffer`, `direct_timestamp`.
- **Dependencies:** RTP/MIDI structs from `rtp.h`, SPA POD parser/builder/control APIs, ringbuffer, DLL correction.
- **Integration role:** Hooked by `rtp_midi_init()` for control subtype; bridges network RTP-MIDI payloads to/from PipeWire MIDI control stream.
- **Risks:** Variable-length parsing and message-size parsing are attack/error-prone; TODO notes indicate direct timestamp path may need redesign; buffer-boundary correctness is critical.
- **Study notes:** Non-direct mode estimates RTP-to-graph drift via DLL and rewrites timestamps; journal handling currently only sends feedback checkpoint.

## `sources/multimedia/pipewire/src/modules/module-rtp/opus.c`
- **Purpose:** RTP Opus encode/decode transport path (when `HAVE_OPUS`), including packet receive/decode and capture/encode flush.
- **Important symbols/config:** `rtp_opus_receive`, `rtp_opus_process_playback`, `rtp_opus_process_capture`, `rtp_opus_flush_packets`, `rtp_opus_init/deinit`; `psamples` quantized to Opus-valid frame sizes.
- **Dependencies:** `opus`/`opus_multistream` library, PipeWire/SPA ringbuffer and stream timing, RTP header.
- **Integration role:** Selected in `stream.c` for Opus subtype; owns codec state in `impl->stream_data`.
- **Risks:** Uses `BUFFER_SIZE/BUFFER_SIZE2` masking patterns differently than audio path (`actual_max_buffer_size` TODO); sync-loss resets may produce audible artifacts; decode/encode return handling must stay robust.
- **Study notes:** Receiver writes decoded float PCM into ringbuffer at delayed RTP timestamp; sender accumulates raw PCM and emits encoded Opus RTP packets with `psamples` cadence.

## `sources/multimedia/pipewire/src/modules/module-rtp/ptp.h`
- **Purpose:** Packed wire-structure definitions for specific PTP management messages and parent dataset payload.
- **Important symbols/config:** `struct ptp_management_msg`, `struct ptp_parent_data_set`.
- **Dependencies:** `<stdint.h>`, packed layout, C/C++ guards.
- **Integration role:** Protocol schema header for PTP-related control parsing/building in module-rtp codepaths.
- **Risks:** Big-endian fields (`*_be`) require disciplined conversion by users; packed structs can misalign on some architectures if accessed unsafely.
- **Study notes:** Field comments clarify bit-level composition for some bytes; useful for implementing mgmt TLV decode.

## `sources/multimedia/pipewire/src/modules/module-rtp/rtp.h`
- **Purpose:** Core RTP-related packed header/bitfield definitions (RTP base, generic payload flags, RTP-MIDI headers/journal).
- **Important symbols/config:** `struct rtp_header`, `rtp_payload`, `rtp_midi_header`, `rtp_midi_journal`; endian-dependent bitfield layout.
- **Dependencies:** Compile-time `__BYTE_ORDER` branches; no runtime logic.
- **Integration role:** Shared by audio/midi/opus receive/send parsing and packet construction.
- **Risks:** C bitfields in network protocol structs are compiler/ABI sensitive; correctness depends on compiler honoring expected layout plus explicit endian branches.
- **Study notes:** `rtp_header` fixed 12-byte base with optional CSRC/extension handling done by callers.

## `sources/multimedia/pipewire/src/modules/module-rtp/sap.h`
- **Purpose:** Defines packed Session Announcement Protocol header bitfield layout.
- **Important symbols/config:** `struct sap_header` with endian-specific flags and `msg_id_hash`.
- **Dependencies:** `__BYTE_ORDER` compile-time selection.
- **Integration role:** Shared protocol header for SAP announce/parse paths in RTP module stack.
- **Risks:** Same bitfield portability caveat as RTP header definitions.
- **Study notes:** Minimal schema-only file; behavior lives in callers.

## `sources/multimedia/pipewire/src/modules/module-rtp/stream.c`
- **Purpose:** Central RTP stream orchestration: object lifecycle, media-format selection, buffering/timing config, stream state transitions, callback plumbing, and inclusion of subtype engines (`audio.c`, `midi.c`, `opus.c`).
- **Important symbols/config:** `struct impl`; internal state machine `RTP_STREAM_INTERNAL_STATE_*`; atomic accessors `get/set_internal_stream_state`, `is/set_timer_running`; `rtp_stream_new/destroy`; properties (`sess.*`, `rtp.*`, `net.*`, `aes67.driver-group`); `actual_max_buffer_size` stride-alignment logic.
- **Dependencies:** PipeWire core/stream/filter APIs, SPA utils (ringbuffer, DLL, latency, pod, atomic), RTP/Applemidi headers, subtype C files via `#include`.
- **Integration role:** Public API implementation from `stream.h`; delegates media-specific behavior through function pointers set by subtype init functions.
- **Risks:** Concurrency between main loop and data loop (timer/state race handling is nontrivial); configuration interactions can silently alter latency/frame sizing; large monolithic `impl` raises maintenance complexity.
- **Study notes:** Startup/shutdown correctness heavily depends on timer + connection sequencing; comments document corner cases well (especially delayed stop completion). There is a comment typo (`uint33_t`) in atomic rationale text, but code uses `uint32_t`.

## `sources/multimedia/pipewire/src/modules/module-rtp/stream.h`
- **Purpose:** Public interface/constants for RTP stream module abstraction.
- **Important symbols/config:** defaults (`DEFAULT_*`, MTU/header constants, latency constants), `struct rtp_stream_events` callback contract, API functions (`rtp_stream_new`, `rtp_stream_receive_packet`, param/property/time/state helpers).
- **Dependencies:** Expects PipeWire/SPA types in includer context (e.g., `pw_core`, `spa_pod`, `iovec`).
- **Integration role:** Boundary between module-rtp core (`stream.c`) and higher-level session/network code that opens/closes transport and sends packets.
- **Risks:** Callback semantics around `open_connection`/`close_connection` result codes must be followed precisely to avoid state inconsistencies.
- **Study notes:** Event interface cleanly separates transport from media processing; `send_feedback` supports retransmission/journal workflows.

