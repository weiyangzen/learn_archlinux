# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmuxcommon.h

Source group: `group-024474-e0b121b44769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmux.c`
- Purpose: Core MPEG-TS mux engine implementation. Manages programs/streams, PSI/SI emission (PAT/PMT/SI/SCTE-35 NULL), packetization into 188-byte TS packets, PCR scheduling, and output callbacks.
- Important symbols/configuration: `TSMUX_MAX_PROGRAMS` (single-section PAT cap: 253), `TSMUX_PCR_OFFSET`, `CLOCK_BASE`, PAT/PMT/SI/PCR interval setters, `tsmux_write_stream_packet()` main send path, `rewrite_si()` scheduler, `tsmux_write_ts_header()` + `tsmux_write_adaptation_field()` transport header/adaptation builder.
- Dependencies: GLib containers (`GList`, `GPtrArray`, `GHashTable`), GStreamer buffers/mapping, `gst_mpegts_*` section/descriptor constructors, `tsmuxstream.*` APIs for PES payload extraction and stream metadata.
- Integration role: Mid-layer between element-level muxer control and per-stream PES generator; receives stream data state from `TsMuxStream`, emits fully formed TS packets via `alloc_func` + `write_func`.
- Risks:
  - SI table map key is `section_type`; multiple sections of same type overwrite each other.
  - Auto PID allocation checks stream PID collisions only, not other PID namespaces unless caller manages them.
  - SCTE-35 PID changes rely on PMT regeneration timing; call ordering matters.
  - Several scheduler “late” warning paths indicate timing drift is handled by skipping forward, not strict catch-up.
  - Adaptation extension write path is placeholder (`FIXME`), only empty extension emitted.
- Study notes: Follow runtime sequence `tsmux_write_stream_packet()` -> `rewrite_si()` -> optional `pad_stream()` -> PCR decision (`write_new_pcr`) -> TS header write -> payload copy -> `tsmux_packet_out()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmux.h`
- Purpose: Public mux API and core struct declarations for `TsMux`, `TsMuxProgram`, `TsMuxSection`.
- Important symbols/configuration: callback typedefs (`TsMuxWriteFunc`, `TsMuxAllocFunc`, `TsMuxNewStreamFunc`), PID defaults (`TSMUX_START_*`, `TSMUX_PID_AUTO`), interval/PID/program/stream management APIs.
- Dependencies: `glib.h`, `gst/mpegts/mpegts.h`, local `tsmuxcommon.h`, `tsmuxstream.h`.
- Integration role: Contract surface used by higher-level mux element code to configure mux session, add streams/programs, set cadence, and push packets.
- Risks:
  - Structs are exposed, so external direct mutation can bypass invariants set by helper functions.
  - Interval units are clock-cycle based (90kHz domain), easy to misuse if caller assumes milliseconds.
- Study notes: Treat header APIs as authoritative lifecycle: `tsmux_new()` -> configure callbacks/intervals -> create program/streams -> add stream data via stream API -> `tsmux_write_stream_packet()` loop -> `tsmux_free()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmuxcommon.h`
- Purpose: Shared TS constants, packet flags, clock definitions, lightweight bit/byte helpers.
- Important symbols/configuration: packet geometry (`188/4/184`), clock rates (`27MHz` system, `90kHz` PTS), default intervals (PAT/PMT/SI/PCR/SCTE-35 NULL), `TsMuxPacketInfo` flag set spanning adaptation and PES metadata.
- Dependencies: `glib`, core `gst`.
- Integration role: Common protocol vocabulary used by both mux/session layer (`tsmux.c`) and stream/PES layer (`tsmuxstream.c`).
- Risks:
  - One `flags` field multiplexes transport and PES concerns; incorrect masking can leak state across packets.
  - Inline timestamp packing helpers assume caller passes properly scaled timestamps.
- Study notes: Keep unit conversions explicit: many scheduling paths multiply 90kHz intervals by `300` to compare/write PCR in 27MHz base.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmuxstream.c`
- Purpose: Per-elementary-stream buffering and PES packetization, including stream-id assignment, timestamp insertion, and PMT ES descriptor generation.
- Important symbols/configuration: `TsMuxStreamBuffer` queue nodes, stream-type switch in `tsmux_stream_new()`, PES state machine (`TSMUX_STREAM_STATE_HEADER/PACKET`), `tsmux_stream_initialize_pes_packet()`, `tsmux_stream_get_data()`, descriptor emitters (`tsmux_stream_default_get_es_descrs()`, `j2k_descriptor()`).
- Dependencies: GStreamer MPEG-TS descriptor helpers, `gstbytewriter`, shared mux constants/helpers from `tsmuxcommon.h`.
- Integration role: Feeds `tsmux.c` with PES-formatted bytes and per-packet flags (PTS/DTS/random-access/alignment), and supplies PMT ES descriptors.
- Risks:
  - `tsmux_stream_find_pts_dts_within()` has an explicit correctness caveat (`FIXME`) around split-boundary timestamp association.
  - Many descriptor branches are partial (`FIXME`) or format-specific; stream signaling completeness depends on upstream metadata.
  - Queue uses `g_list_append` per push; high-fragmentation workloads may incur overhead.
  - `pcr_ref` refcount is not guarded against misuse (underflow if unbalanced calls).
- Study notes: Critical interaction: random access on first queued buffer sets adaptation+RA flags, influencing TS adaptation field generation later in `tsmux.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/tsmux/tsmuxstream.h`
- Purpose: Public stream-layer types/APIs, stream-type enum catalog, and full `TsMuxStream` state layout.
- Important symbols/configuration: `TsMuxStreamType` (standard + private/internal codes), `TsMuxStream` fields for PES state, timestamps, PCR ref, language, codec-specific PMT descriptor payloads (Opus/J2K/AV1 etc.), callback hooks for buffer release and ES descriptor customization.
- Dependencies: `glib`, `gst/mpegts/mpegts.h`, `tsmuxcommon.h`.
- Integration role: Bridge object shared between upstream feeder logic and mux core; stores both raw payload queue and signaling metadata required for PMT/PES correctness.
- Risks:
  - Large exposed mutable struct increases chance of inconsistent state if modified outside API flow.
  - Internal/private stream type overloading (`stream_type` vs `internal_stream_type`) requires careful handling to avoid wrong PMT signaling.
- Study notes: For debugging PMT/PES issues, inspect `stream_type`, `internal_stream_type`, `pi.flags`, `language`, and `pmt_descriptor` together; behavior depends on their combination rather than one field alone.

