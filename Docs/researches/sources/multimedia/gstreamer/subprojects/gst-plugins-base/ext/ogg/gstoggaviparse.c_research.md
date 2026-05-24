# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/gstoggaviparse.c

Source group: `group-024727-d586cfa318d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/README`
- **Purpose:** Design/behavior notes for Ogg handling in GStreamer, especially granulepos semantics, demux/mux behavior, and seek strategy.
- **Important symbols/configuration:** Defines practical meaning of `OFFSET`, `OFFSET_END`, `TIMESTAMP`, `DURATION` for Ogg-capable encoders/muxers; explains codec-specific granulepos (Vorbis sample count, Theora keyframe+delta encoding).
- **Dependencies:** Conceptual dependency on codec-specific granulepos<->time conversion done by decoder/mapper elements; operational dependency on seekable upstream for random-access mode.
- **Integration role:** Serves as the contract between encoders, `oggmux`, and `oggdemux`: mux validity depends on monotonic page granule-time ordering across all logical streams.
- **Risks:** Historic “abuse” of `OFFSET/OFFSET_END` is fragile and non-generic; timestamp monotonicity at page level can look odd; chained streams and partial BOS/EOS edge cases are highlighted as tricky.
- **Study notes:** Read this first before code-level seek/mux logic; it explains why demux asks stream parsers to convert granulepos to time and why mux sorting decisions are page-time driven.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/dirac_parse.c`
- **Purpose:** Parses Dirac sequence headers from bitstream payload into `DiracSequenceHeader`.
- **Important symbols/configuration:** `gst_dirac_sequence_header_parse()`, local `Unpack` bitreader, Exp-Golomb-like `schro_unpack_decode_uint()`, and standard lookup tables (`schro_video_formats`, frame rates, aspect ratios, signal ranges, colour specs).
- **Dependencies:** Depends on `dirac_parse.h` enums/structs and GLib basics (`memset`, `memcpy`); no direct GStreamer object use in this file.
- **Integration role:** Utility parser likely used by Ogg stream mapping/parsing paths to interpret Dirac codec headers and derive caps/timing metadata.
- **Risks:** Minimal validation/error propagation (`parse` always returns `1`), guard-bit fallback may mask truncated input, and index out-of-range silently leaves defaults/custom values.
- **Study notes:** Verify bit coding assumptions against Dirac spec; pay attention to `index==0` custom overrides versus preset table application order.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/dirac_parse.h`
- **Purpose:** Public/internal API and constants for Dirac parsing and stream syntax interpretation.
- **Important symbols/configuration:** Parse code enums/macros (`SCHRO_PARSE_CODE_*`), video/chroma/signal/color enums, `DiracSequenceHeader` structure, `gst_dirac_sequence_header_parse()` declaration.
- **Dependencies:** Includes `glib.h`; exports C linkage guards for C++.
- **Integration role:** Shared contract for code classifying Dirac packets/frames and extracting sequence metadata for downstream caps/timing logic.
- **Risks:** Uses `int` broadly for fields that may have range/overflow considerations; compatibility depends on exact parse-code macro semantics.
- **Study notes:** The parse-code macros are key to frame-type/keyframe/reference detection; map these before debugging Dirac-in-Ogg behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/gstoggaviparse.c`
- **Purpose:** Specialized parser for `application/x-ogg-avi` (primarily Vorbis-in-AVI) that emits raw Vorbis packets.
- **Important symbols/configuration:** Element type `oggaviparse`; sink caps `application/x-ogg-avi`, src caps fixed `audio/x-vorbis`; `gst_ogg_avi_parse_setcaps()` extracts 3 Vorbis header packets from `codec_data`.
- **Dependencies:** GStreamer core (`GstElement/GstPad/GstBuffer`), libogg sync/stream APIs (`ogg_sync_*`, `ogg_stream_*`), plus registration via `gstoggelements.h`.
- **Integration role:** Bridges AVI-wrapped Ogg pages into decoder-consumable Vorbis packet stream; uses packet granulepos in `GST_BUFFER_OFFSET_END`.
- **Risks:** Narrow format scope (“only ogg/vorbis for now”); hardcoded codec_data layout assumptions (22-byte prelude + 3 LE sizes); timestamps mostly ignored in favor of granulepos.
- **Study notes:** Follow event handling around `FLUSH_STOP` and discont propagation; caps parsing failure paths are important for malformed AVI metadata.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/gstoggdemux.c`
- **Purpose:** Core Ogg demuxer implementation supporting push and pull modes, chained bitstreams, timing, index use, and seeks (including reverse playback paths).
- **Important symbols/configuration:**  
  `GstOggDemux`/`GstOggPad` lifecycle; pad/query/event handlers; chain discovery (`gst_ogg_demux_find_chains`, bisection helpers); seek engines (`gst_ogg_demux_perform_seek_pull/push`, `do_binary_search`, push bisection state machine `PUSH_*`); packet/page submission (`gst_ogg_pad_submit_page`, `gst_ogg_pad_submit_packet`, `gst_ogg_demux_chain_peer`).
- **Dependencies:** Heavy use of libogg (`ogg_sync`, `ogg_stream`, `ogg_page`, `ogg_packet`), GStreamer scheduling/events/segments/flow combiner, and codec mapping helpers from `gstoggstream.*` (granule/time conversions, header/tag/index parsing).
- **Integration role:** Central container demux stage feeding per-stream dynamic src pads with correct headers, tags, timestamps, offsets, clipping metadata, and discontinuity behavior across chained Ogg links.
- **Risks:** High complexity/concurrency risk (multiple mutexes/cond/thread for push seeks); many edge-case branches (negative-rate, continued pages, sparse streams, malformed granulepos, chained streams in push mode); subtle timestamp/granule interpolation correctness requirements.
- **Study notes:** Start by tracing three paths separately: normal push playback, pull-mode seek, push-mode bisection seek. Then inspect chain activation/deactivation and header queueing to understand pad exposure timing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/gstoggdemux.h`
- **Purpose:** Struct and type declarations backing `gstoggdemux.c`.
- **Important symbols/configuration:** `GstOggChain`, `GstOggPad`, `GstOggDemux` fields; push-mode seek state data (`push_*`), thread primitives, chain arrays, sync state, segment state, flow combiner.
- **Dependencies:** `ogg/ogg.h`, GStreamer core, `gst/base/gstflowcombiner.h`, and `gstoggstream.h`.
- **Integration role:** Defines persistent state model for demux operation, including per-stream map metadata and global seek/chaining coordination.
- **Risks:** Shared mutable state across streaming and seek thread requires strict lock discipline; state field coupling is high, making regressions likely if updates are partial.
- **Study notes:** Use this header as a map when reading `.c`; each major code path mutates a distinct subset of `push_*`, chain pointers, and segment fields.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/ogg/gstoggelements.h`
- **Purpose:** Registration declarations for Ogg-related plugin elements.
- **Important symbols/configuration:** `GST_ELEMENT_REGISTER_DECLARE(...)` for `oggdemux`, `oggmux`, `ogm*parse`, `oggparse`, `oggaviparse`; internal `gst_ogg_debug_category_init()`.
- **Dependencies:** GStreamer plugin registration macros.
- **Integration role:** Shared declaration hub used by module/plugin init code so Ogg elements can be registered consistently.
- **Risks:** Low logic risk; mostly ABI/API declaration consistency risk.
- **Study notes:** Useful for quick inventory of Ogg elements in this subproject and for tracing registration wiring.

