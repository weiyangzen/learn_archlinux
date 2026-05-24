# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtspacketizer.c

Source group: `group-024471-66cdb3485c11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/TODO`
- **Purpose:** Design/maintenance note for `tsdemux`/`tsparse` behavior, especially timing, performance, and seek quality.
- **Important symbols/configuration:** No code symbols, but key concepts are adapter/bufferlist performance, latency reporting algorithm, and 3 scheduling modes (live push, non-live push, pull random access).
- **Dependencies:** Relies conceptually on `mpegtspacketizer` clock skew/PCR logic and GStreamer segment/timestamp semantics.
- **Integration role:** Defines intended timestamping/segment behavior across source types; serves as implementation target for `mpegtsbase` + packetizer.
- **Risks:** Notes unresolved performance bottlenecks and incomplete random-access keyframe seek strategy; fixed-latency behavior is explicitly acknowledged as incorrect.
- **Study notes:** Use this as the authoritative intent doc when validating timestamp/NEWSEGMENT logic and live latency calculations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/gstmpegdefs.h`
- **Purpose:** Shared MPEG-TS timing/stream-type constants and low-level utility macros.
- **Important symbols/configuration:** `ST_*` stream type IDs, `DRF`-adjacent stream mappings, `PCRTIME_TO_GSTTIME`, `MPEGTIME_TO_GSTTIME`, `GSTTIME_TO_*`, `READ_TS`, `SAFE_FOURCC_*`.
- **Dependencies:** GLib/GStreamer integer helpers (`gst_util_uint64_scale`, `GST_MSECOND`), used by packetizer/demux parsing code.
- **Integration role:** Normalizes conversions between PCR/PTS/DTS clock domains and GST time; central mapping source for private/BD/HDV types.
- **Risks:** Macro-heavy parsing/conversion can hide overflow or side-effect issues if used with non-trivial expressions.
- **Study notes:** Treat as protocol constants layer; verify every timing calculation in C files against these macros first.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/gstmpegdesc.h`
- **Purpose:** Descriptor field extraction macros for MPEG/DVB/ATSC metadata parsing.
- **Important symbols/configuration:** `DESC_*` accessors, registration IDs `DRF_ID_*` (HDMV/HEVC/OPUS/AC4/ID3/VP09/AV1G/etc.).
- **Dependencies:** GStreamer endian-read helpers (`GST_READ_UINT*`), descriptor byte layout assumptions.
- **Integration role:** Used by base and packetizer logic to classify streams and parse PSI/PMT/EIT descriptor payloads.
- **Risks:** No bounds checks in macros; caller must ensure descriptor length validity before access.
- **Study notes:** Keep this header open while reviewing PMT/EIT handling; it is the schema contract for descriptor parsing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/gsttsdemux.c`
- **Purpose:** Plugin entrypoint for the `mpegtsdemux` module.
- **Important symbols/configuration:** `plugin_init()`, `GST_ELEMENT_REGISTER(tsparse)`, `GST_ELEMENT_REGISTER(tsdemux)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** `mpegtsbase`, `mpegtspacketizer`, `mpegtsparse`, `tsdemux`.
- **Integration role:** Registers both parser and demux elements in one plugin binary.
- **Risks:** Minimal; only failure path is registration failure propagation via `ret`.
- **Study notes:** Start here for plugin composition and element registration map.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/meson.build`
- **Purpose:** Build wiring for `gstmpegtsdemux` plugin.
- **Important symbols/configuration:** `tsdemux_sources`, `tsdemux_headers`, option gate `get_option('mpegtsdemux')`, compile flag `-DGST_USE_UNSTABLE_API`, dependency list.
- **Dependencies:** `gstcodecparsers`, `gstmpegts`, `gsttag`, `gstpbutils`, `gstaudio`, `gstbase`, `libm`.
- **Integration role:** Produces/install plugin library and exports doc source map into `plugin_sources`.
- **Risks:** Optional build disable path (`subdir_done`) can silently exclude plugin if option off.
- **Study notes:** This file is the dependency truth source for linking/runtime expectations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtsbase.c`
- **Purpose:** Core MPEG-TS base element implementing packet ingestion, PSI/program lifecycle, pull/push scheduling, and seek/event/query flow.
- **Important symbols/configuration:** Properties `parse-private-sections`, `ignore-pcr`, `skew-corrections`, `enable-stats`, `stats`; modes `BASE_MODE_*`; PAT/PMT handlers; `mpegts_base_chain`; `mpegts_base_handle_seek_event`.
- **Dependencies:** `mpegtspacketizer` for packet parsing/time conversion, `gstmpegdesc.h` registration IDs, GStreamer element/pad/task/segment APIs.
- **Integration role:** Shared superclass for `tsparse`/`tsdemux`; owns PID classification (`known_psi`/`is_pes`), section dispatch, and downstream event/timestamp scaffolding.
- **Risks:** Multiple inline FIXME/FIXME notes (program refcounting semantics, stream switching breakage, disabled smart update); mode/flush/seek transitions are complex and error-prone.
- **Study notes:** Trace execution in this order: `sink_event` → `chain` → `packetizer` → PSI handlers → subclass virtuals (`push`, `program_started`, `seek`, etc.).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtsbase.h`
- **Purpose:** Public/internal API and data model for `MpegTSBase`.
- **Important symbols/configuration:** Structs `MpegTSBase`, `MpegTSBaseProgram`, `MpegTSBaseStream`, class vfuncs (`push`, `seek`, `flush`, `program_started`, `stream_added`, etc.), PID bit macros.
- **Dependencies:** GStreamer core types, `mpegtspacketizer.h`.
- **Integration role:** Contract layer for subclasses (`tsparse`, `tsdemux`) and helper functions exposed within plugin.
- **Risks:** Threading note says `programs` guarded by object lock; subclass misuse of vfunc ownership/lifetime can leak or race.
- **Study notes:** Use as the control-plane map before reading subclass implementations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtspacketizer.c`
- **Purpose:** MPEG-TS packetizer engine: packet sync/size detection, packet parsing, PSI section assembly, PCR observation, skew correction, offset↔timestamp conversion, PID stats.
- **Important symbols/configuration:** `mpegts_packetizer_next_packet`, `mpegts_packetizer_push_section`, `calculate_skew`, PCR group model (`PCROffsetGroup`), packet sizes 188/192/204/208, continuity handling.
- **Dependencies:** `GstAdapter`, `gstmpegdesc.h`, GStreamer timing utilities, mutex-protected shared state.
- **Integration role:** Timing and parsing backend consumed by `mpegtsbase`; decisive for live sync and seek estimation quality.
- **Risks:** Heuristic-heavy discontinuity/wrap/reset logic; substantial mutable state with locks; TODO acknowledges possible corrupted-section acceptance tradeoff for performance.
- **Study notes:** Separate mental models: (1) transport packet/section reconstruction path, (2) PCR timeline estimation path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtspacketizer.h`
- **Purpose:** Type definitions and API for packetizer internals.
- **Important symbols/configuration:** `MpegTSPacketizer2`, `MpegTSPacketizerPacket`, `MpegTSPacketizerStream`, PCR/group structs, flags/macros, conversion and stats function declarations.
- **Dependencies:** GStreamer, `gstadapter`, `gstmpegdefs.h`, `gst/mpegts`.
- **Integration role:** Defines packetizer ABI for `mpegtsbase`/`tsparse`/`tsdemux`.
- **Risks:** Large struct surfaces and shared mutable fields increase coupling; macro-based bit operations require valid PID bounds.
- **Study notes:** Read with `.c` side-by-side; fields like `calculate_skew`, `calculate_offset`, `extra_shift`, `pcrtablelut` drive behavior switches.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtsparse.c`
- **Purpose:** `tsparse` element implementation (passes TS through, optional retimestamping/smoothing, optional per-program output pads, buffer alignment control).
- **Important symbols/configuration:** Properties `set-timestamps`, `smoothing-latency`, `pcr-pid`, `alignment`, `split-on-rai`; request pads `program_%u`; flow combiner; pending buffer drain logic.
- **Dependencies:** Inherits `MpegTSBase`; uses packetizer PCR readings; GStreamer pad/event/query APIs.
- **Integration role:** Parser/normalizer stage that can retime TS and expose full multiplex or selected program outputs.
- **Risks:** Timestamp smoothing and delayed-drain behavior can add latency/complexity; EOS alignment padding injects null packets; multi-pad push path sensitive to dynamic pad list changes.
- **Study notes:** Key data path is `mpegts_parse_push` + `mpegts_parse_have_buffer` + `drain_pending_buffers`; query path modifies live latency reporting.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/mpegtsparse.h`
- **Purpose:** Type and state declaration for `MpegTSParse2`.
- **Important symbols/configuration:** `MpegTSParse2` fields for PCR/timestamp smoothing state, pad lists, pending buffers, alignment adapter.
- **Dependencies:** `mpegtsbase.h`, `mpegtspacketizer.h`, `gstflowcombiner`.
- **Integration role:** Encapsulates parser runtime state layered on top of base demux infrastructure.
- **Risks:** State density (PCR/time offsets + pending buffers + multi-pad adapters) raises regression risk when changing timing or pad behavior.
- **Study notes:** Use this header as the state checklist when debugging timestamp drift, alignment behavior, or program-pad selection logic.

