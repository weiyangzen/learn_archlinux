# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdadaptationsetnode.h

Source group: `group-024259-6fcc5728b4af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstdash_debug.h`
- **Purpose:** Shared debug category declaration for DASH demux code.
- **Important symbols:** `GST_DEBUG_CATEGORY_EXTERN (gst_dash_demux_debug)`; include guard `__GST_DASH_DEBUG_H__`.
- **Dependencies:** `gst/gst.h` for GStreamer debug macros.
- **Integration role:** Lets multiple DASH source files log through the same category without duplicate definitions.
- **Risks:** Minimal; mismatch between `EXTERN` declaration and actual definition in `.c` would cause link issues.
- **Study notes:** Definition lives in `gstdashdemux.c` via `GST_DEBUG_CATEGORY (gst_dash_demux_debug)`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstdashdemux.c`
- **Purpose:** Full DASH playback demuxer implementation (`dashdemux`) on top of `GstAdaptiveDemux`.
- **Important symbols/config:**
  - Element registration: `GST_ELEMENT_REGISTER_DEFINE (dashdemux, ...)`.
  - Pad templates: `sink` (`application/dash+xml`) and dynamic `video_%02u`, `audio_%02u`, `subtitle_%02u`.
  - Properties: `max-bitrate`, max video dimensions/framerate, `presentation-delay`, deprecated buffering/bandwidth knobs.
  - Core overrides wired in class init: manifest processing/updating, seeking, fragment progression, bitrate selection, live seek range, data callbacks.
  - Trick-mode/keyframe path: `gst_dash_demux_stream_get_target_time`, `gst_dash_demux_find_sync_samples`, keyframe-only range fetch logic.
  - ISOBMFF/SIDX path: parser state in stream object, `gst_dash_demux_parse_isobmff`, subfragment advancement via SIDX entries.
  - Live clock sync: `GstDashDemuxClockDrift`, UTCTiming handlers for NTP/HTTP date/xsdate.
- **Dependencies:** `GstAdaptiveDemux`, `gstmpdclient`, `gstisoff` (SIDX/MOOF parsing), `gsturidownloader`, `gstnet` (NTP clock), GLib/GIO date/time and networking APIs.
- **Integration role:** Central runtime for DASH playback: parses MPD, creates output streams/pads, adapts representation, handles live timing and manifest refresh, drives fragment fetching boundaries.
- **Risks:**
  - Very stateful logic (segment index, SIDX index, sync sample index, parser offsets); easy regression surface for seek/trickmode/live combinations.
  - Several heuristic constants (`8192` moof chunk guess, timing safety windows, `+10us` rounding workaround) can fail on unusual streams/networks.
  - Representation updates during manifest refresh can desync if matching IDs disappear or stream ordering changes.
  - Clock drift polling has multiple protocol branches; malformed server responses can degrade live latency behavior.
- **Study notes:** For debugging behavior, trace callback flow in `GstAdaptiveDemuxClass` wiring first, then follow `data_received` -> ISOBMFF parser -> fragment advance; for live issues, inspect `gst_dash_demux_poll_clock_drift` and `get_live_seek_range`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstdashdemux.h`
- **Purpose:** Type definitions and internal state layout for `GstDashDemux` and per-stream `GstDashDemuxStream`.
- **Important symbols/config:**
  - Type macros and declaration: `GST_TYPE_DASH_DEMUX`, `GST_DASH_DEMUX(...)`.
  - `GstDashDemuxStream` fields for SIDX state, adapter buffering, ISOBMFF parser state, MOOF/sync samples, trickmode statistics (`average_download_time`, `target_time`, `average_skip_size`), representation tracking.
  - `GstDashDemux` fields: MPD client, clock drift object, stream counters, adaptation constraints and trickmode flags.
- **Dependencies:** `gstadaptivedemux.h`, `gstadapter.h`, `gstisoff.h`, `gsturidownloader.h`, local `gstmpdclient.h`.
- **Integration role:** Shared contract between demux implementation and adaptive-demux base class; all runtime adaptation/trickmode state is anchored here.
- **Risks:** Tight coupling to internal assumptions in `.c`; field misuse/order changes can break complex seek/download state machines.
- **Study notes:** Treat this as the canonical map of demux state transitions; useful when reading any fragment/seek path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstdashsink.c`
- **Purpose:** DASH packaging sink (`dashsink`) that fragments incoming streams and writes/updates MPD + segment outputs.
- **Important symbols/config:**
  - Element type: `GstDashSink` (`GstBin`) with request pads `video_%u`, `audio_%u`, `subtitle_%u`.
  - Muxer enum: TS (`mpegtsmux`), deprecated MP4 (`mp4mux`), `dashmp4mux`.
  - Properties: MPD path/name/baseurl, target duration, dynamic/static MPD, segment-list vs template, update/buffer timing, suggested presentation delay.
  - Signals for pluggable I/O: `get-playlist-stream`, `get-fragment-stream`.
  - Core flow: each requested sink pad gets a dedicated `splitmuxsink`; `format-location` callback opens fragment stream; splitmux messages trigger metadata extraction, MPD regeneration, and element messages (`dashsink-mpd-update`, `dashsink-new-segment`).
- **Dependencies:** `splitmuxsink`, muxers (`mpegtsmux`/`dashmp4mux`/`mp4mux`), `gstmpdclient` builder APIs, GIO `GOutputStream`.
- **Integration role:** Producer-side DASH endpoint in same module family as `dashdemux`; emits standards-shaped MPD and media chunks for serving.
- **Risks:**
  - Comment already marks MP4 path as deprecated/non-functional; production reliability concerns are explicitly documented.
  - Request-pad teardown appears fragile (`gst_element_release_request_pad` called with ghost pad instead of splitmux peer pad), potential cleanup bug.
  - MPD updates happen on fragment-close cadence; race/lock handling depends on `mpd_lock` and message ordering.
- **Study notes:** Start with `gst_dash_sink_request_new_pad` and `gst_dash_sink_handle_message`; those define stream lifecycle and MPD refresh points.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstdashsink.h`
- **Purpose:** Public type declaration for `dashsink`.
- **Important symbols:** `G_DECLARE_FINAL_TYPE (GstDashSink, ...)`, `GST_ELEMENT_REGISTER_DECLARE (dashsink)`.
- **Dependencies:** `gst/gst.h`, local `gstmpdclient.h`.
- **Integration role:** Plugin-facing interface boundary; implementation details remain in `gstdashsink.c`.
- **Risks:** Minimal; mostly ABI declaration.
- **Study notes:** No internal fields here by design; use `.c` for behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdadaptationsetnode.c`
- **Purpose:** GObject model node for MPD `<AdaptationSet>` plus XML serialization.
- **Important symbols/config:**
  - Type: `GstMPDAdaptationSetNode` extends `GstMPDRepresentationBaseNode`.
  - Properties: `id`, `content-type`.
  - Serializer: `gst_mpd_adaptation_set_get_xml_node` writes AdaptationSet attributes and children (`Accessibility`, `Role`, `SegmentTemplate`, `Representations`, etc.).
  - Finalizer frees nested lists/owned nodes and XML strings.
- **Dependencies:** `gstmpdparser.h`, libxml2 helpers, multiple sibling MPD node free helpers.
- **Integration role:** Core MPD DOM building block used by MPD client/writer paths (notably by `dashsink` MPD generation).
- **Risks:** Ownership-heavy finalize path; incorrect list/node ownership elsewhere can cause double-free or leaks.
- **Study notes:** Compare property coverage vs DASH spec attributes to identify unsupported fields.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdadaptationsetnode.h`
- **Purpose:** Struct layout and API for `GstMPDAdaptationSetNode`.
- **Important symbols:** Full field set for AdaptationSet attributes and child node lists; constructors `gst_mpd_adaptation_set_node_new/free`.
- **Dependencies:** `gstmpdrepresentationbasenode.h`, `gstmpdsegmentlistnode.h`, `gstmpdsegmenttemplatenode.h`, helper types.
- **Integration role:** Shared schema object used by MPD parser/writer code.
- **Risks:** Public struct exposure means callers can mutate fields directly; consistency relies on discipline.
- **Study notes:** Useful as quick checklist of supported AdaptationSet semantics in this implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdbaseurlnode.c`
- **Purpose:** GObject model node for MPD `<BaseURL>` with XML output support.
- **Important symbols/config:**
  - Type: `GstMPDBaseURLNode` extends `GstMPDNode`.
  - Properties: `url`, `service-location`, `byte-range`.
  - Serializer: emits `<BaseURL>` with optional attributes and text content.
- **Dependencies:** MPD parser/helper infrastructure and libxml2 wrapper utilities.
- **Integration role:** Lets MPD client/writer include base URL resolution hints for segment addressing.
- **Risks:** Limited attribute support (`weight`, etc. marked TODO), so not full BaseURL feature parity.
- **Study notes:** Good example of the node pattern used across DASH MPD object model files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dash/gstmpdbaseurlnode.h`
- **Purpose:** Declaration of `GstMPDBaseURLNode` and constructor/free APIs.
- **Important symbols:** `G_DECLARE_FINAL_TYPE`, fields `baseURL`, `serviceLocation`, `byteRange`.
- **Dependencies:** `gstmpdhelper.h`.
- **Integration role:** Lightweight schema node used by MPD generation/parsing layers.
- **Risks:** Struct fields are directly accessible; misuse can bypass property validation.
- **Study notes:** Cross-reference with `.c` serializer to see exactly which fields affect XML output.

