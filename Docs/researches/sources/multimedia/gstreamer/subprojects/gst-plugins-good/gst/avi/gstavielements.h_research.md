# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavielements.h

Source group: `group-024973-0f520e1eed3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/README`
**Purpose**  
Describes legacy AVI decoding architecture: `avidecoder` bin around `avidemux`, `avitypes`, optional Windows DLL wrapper (`windec`), with dynamic pad/caps-driven autoplugging.

**Important symbols/configuration**  
Mentions conceptual elements (`avidemux`, `avitypes`, `windec`) and padtemplate/caps matching flow; includes TODO to auto-generate padtemplates from registry AVI types.

**Dependencies**  
Conceptual dependency on GStreamer caps negotiation, pad templates, autoplugger behavior, and external codec wrappers.

**Integration role**  
Historical design note explaining how AVI streams are transformed into decoded/raw outputs and when passthrough vs decoder insertion happens.

**Risks**  
Potentially stale vs current code: current plugin registration in this set only exposes `avidemux`, `avimux`, `avisubtitle`; README references older `avidecoder` pipeline.

**Study notes**  
Use as background intent, not as source of truth for current runtime behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/avi-ids.h`
**Purpose**  
Defines AVI-specific header structs and constants used by demux/parser code (`avih`, `vprp`).

**Important symbols/configuration**  
`gst_riff_avih`, AVIH flags (`GST_RIFF_AVIH_HASINDEX`, `...MUSTUSEINDEX`, etc.), `GST_RIFF_TAG_vprp`, `GST_RIFF_DXSB`, `gst_riff_vprp`, field descriptor structs, `GST_RIFF_VPRP_VIDEO_FIELDS=2`.

**Dependencies**  
Depends on GStreamer base types/macros (`gst/gst.h`, `GST_MAKE_FOURCC`).

**Integration role**  
Shared ABI-like definitions consumed in `gstavidemux.c` parsing and duration/index logic.

**Risks**  
Struct parsing correctness is sensitive to endianness and packed layout assumptions; parser compensates in C file for big-endian conversions.

**Study notes**  
Track where each field is actually trusted (e.g., `us_frame`, `tot_frames`, `streams`, `aspect`).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavi.c`
**Purpose**  
Plugin entry point and element registration for AVI plugin module.

**Important symbols/configuration**  
`plugin_init()` registers `avidemux`, `avimux`, `avisubtitle`; `GST_PLUGIN_DEFINE(..., "avi", "AVI stream handling", ...)`.

**Dependencies**  
Depends on element declarations in `gstavielements.h` and GStreamer plugin macros.

**Integration role**  
Module loader hook that makes AVI elements available to registry/pipelines.

**Risks**  
Uses `ret |= GST_ELEMENT_REGISTER(...)`; bitwise-OR on gboolean works in practice but obscures per-element failure semantics.

**Study notes**  
Confirms this module is multipurpose (demux+mux+subtitle), not demux-only.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavidemux.c`
**Purpose**  
Full AVI demuxer implementation (`avidemux`): header parsing, stream creation, index building/reading, seeking, metadata extraction, and data output in pull/push scheduling modes.

**Important symbols/configuration**  
`GstAviDemux` state machine: `START`, `HEADER`, `MOVI`, `SEEK`; sink pad `video/x-msvideo`; dynamic src pads `audio_%u`, `video_%u`, `subtitle_%u`, `subpicture_%u`; key helpers:  
`gst_avi_demux_parse_stream`, `gst_avi_demux_parse_index`, `gst_avi_demux_read_subindexes_*`, `gst_avi_demux_do_seek`, `gst_avi_demux_loop_data`, `gst_avi_demux_stream_data`, `gst_avi_demux_check_caps`, `gst_avi_demux_invert`.  
Uses `GstFlowCombiner`, `GstAdapter`, segment/time conversion utilities.

**Dependencies**  
Strong dependency on RIFF helpers (`gst/riff/riff-read.h`, `riff-media.h`) and tag APIs; core GStreamer pad/event/query/task model; OpenDML index conventions (`idx1`, `ix##`, superindex/subindex).

**Integration role**  
Primary AVI ingest element in pipelines; provides demuxed compressed/raw elementary streams with caps/tags/seek support and stream-start/segment semantics.

**Risks**  
Large legacy codepath with many format quirks and fallback heuristics. Risk areas: malformed chunk sizes, ambiguous/absent indexes, push-mode seek complexity, assumptions about main stream/keyframe behavior, potential memory pressure while building indexes, and corner-case timestamp derivation for unusual CBR/VBR headers.

**Study notes**  
Focus first on:  
1. Header parse flow (pull vs push parity).  
2. Index lifecycle (`have_index`, `building_index`, ODML vs idx1 vs scan).  
3. Seek path split (`gst_avi_demux_handle_seek` vs `_handle_seek_push`).  
4. Buffer timestamp/offset semantics per stream type.  
5. Error handling paths that convert parse issues into EOS vs fatal errors.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavidemux.h`
**Purpose**  
Declares demuxer types, stream/index data structures, and internal state fields shared by `gstavidemux.c`.

**Important symbols/configuration**  
`GST_AVI_DEMUX_MAX_STREAMS=16`; `CHUNKID_TO_STREAMNR`; `GstAviIndexEntry`; `GstAviStream`; state enums (`GstAviDemuxState`, `GstAviDemuxHeaderState`); `GstAviDemux` fields for adapter, segment, indexing, seek orchestration, tags, offsets.

**Dependencies**  
Depends on AVI IDs, RIFF IDs/read helpers, `GstAdapter`, `GstFlowCombiner`, base GStreamer object model.

**Integration role**  
Defines demuxer’s operational contract and memory layout for runtime parsing/seeking/output.

**Risks**  
Fixed stream array limit (16) can drop excess streams; many mutable counters/offsets make state consistency critical during flush/seek/reset.

**Study notes**  
Map each mutable field to where it is reset/updated to reason about lifecycle bugs.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavielement.c`
**Purpose**  
One-time AVI plugin subsystem initialization helper.

**Important symbols/configuration**  
`avi_element_init()` with `g_once_init_enter/leave`; initializes RIFF subsystem via `gst_riff_init()`; optional NLS setup (`bindtextdomain`, UTF-8 codeset).

**Dependencies**  
`glib` one-time init primitives, RIFF read layer, gettext/NLS macros when enabled.

**Integration role**  
Called from element registration macros (`...REGISTER_DEFINE_WITH_CODE`) to ensure RIFF and localization are initialized exactly once.

**Risks**  
Low risk; mostly initialization glue.

**Study notes**  
Useful to explain why demux/mux registration macros embed init code.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavielements.h`
**Purpose**  
Common declarations for AVI plugin elements and shared init function.

**Important symbols/configuration**  
`avi_element_init(GstPlugin*)`; registration declares: `avidemux`, `avimux`, `avisubtitle`.

**Dependencies**  
GStreamer type system/macros, optional `config.h`.

**Integration role**  
Bridges per-element compilation units with module-level plugin registration.

**Risks**  
Minimal; naming/registration mismatch would surface at plugin load time.

**Study notes**  
Good top-level map of which AVI elements belong to this plugin module.

