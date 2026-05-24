# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvelements.h

Source group: `group-024984-b04f5a6df434`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/amfdefs.h`

- **Purpose**: Defines AMF0 type-marker constants used when parsing FLV script/metadata payloads.
- **Important symbols/config**: `AMF0_*_MARKER` values (`NUMBER`, `BOOLEAN`, `STRING`, `OBJECT`, `ECMA_ARRAY`, `OBJECT_END`, etc.), including reserved/unsupported markers.
- **Dependencies**: `glib.h` only.
- **Integration role**: Shared protocol constants for AMF decoding logic (not implemented here, but consumed by FLV metadata parsers).
- **Risks**: No type safety (raw macros), and reserved markers are defined but not enforced/documented beyond comments.
- **Study notes**: Keep this aligned with AMF0 spec if new metadata types are added.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/flvdefs.h`

- **Purpose**: Central FLV/eFLV constants and enums for packet types, codecs, multitrack modes, framing, and fixed field lengths.
- **Important symbols/config**:
  - Packet enums: `GstEFlvAudioPacketType`, `GstEFlvVideoPacketType`.
  - Multitrack enum: `GstEFlvAvMultiTrackType`.
  - Codec enums: `GstFlvSoundFormat`, `GstFlvVideoCodec` (includes FOURCC values via `GST_MAKE_FOURCC`).
  - Limits/constants: `MAX_TRACKS`, `FOURCC_INVALID`, header/field byte-length macros.
- **Dependencies**: Uses GStreamer macro `GST_MAKE_FOURCC` and GLib constant `G_MAXUINT8`.
- **Integration role**: Shared vocabulary used by mux/demux code to parse and emit legacy FLV and Enhanced RTMP v2 structures.
- **Risks**:
  - Typos in identifiers (`MUTLITRACKTYPE...`, `FLV_AUDIO_CODEC_ATIVE`) can propagate confusion.
  - Mixed numeric spaces (legacy 4-bit codec IDs and FOURCC 32-bit IDs) require careful branch handling.
- **Study notes**: This is the key contract file for keeping mux/demux behavior symmetric.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gsteflvmux.c`

- **Purpose**: Registers and defines `eflvmux`, an enhanced FLV muxer extending `flvmux` for multitrack and FOURCC codec signaling.
- **Important symbols/config**:
  - GType enum registration for pad property mode: `GST_TYPE_FLV_TRACK_MODE`.
  - Pad templates:
    - Default pads: `audio`, `video` (use `GstEFlvMuxPad` type with `flv-track-mode` property).
    - Multitrack pads: `audio_%u`, `video_%u` (base `GstFlvMuxPad` type).
  - Pad property: `flv-track-mode` defaulting to `GST_FLV_TRACK_MODE_LEGACY`.
- **Dependencies**: `gstflvelements.h`, `gsteflvmux.h`, base types from `gstflvmux`.
- **Integration role**: Plugin-facing class glue (types, templates, metadata, property exposure); actual packet construction remains in parent mux classes.
- **Risks**:
  - Behavior is sensitive to requested pad template (`audio` vs `audio_%u`), easy to misconfigure at pipeline link time.
  - Contains textual typos in metadata/docs (“Enhnaced”, “mulitrack”), minor but can hurt discoverability.
- **Study notes**: Primary value is API surface and pad semantics, not mux algorithm logic.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gsteflvmux.h`

- **Purpose**: Public type declarations/macros for `GstEFlvMux` and `GstEFlvMuxPad`.
- **Important symbols/config**:
  - Cast/check macros: `GST_TYPE_EFLV_MUX_PAD`, `GST_EFLV_MUX_PAD(...)`, etc.
  - Class/instance structs inherit from `GstFlvMux` / `GstFlvMuxPad`.
  - Exported type getters: `gst_eflv_mux_get_type()`, `gst_eflv_mux_pad_get_type()`.
- **Dependencies**: `gstflvmux.h`.
- **Integration role**: ABI/API boundary for other plugin units and external type-introspection.
- **Risks**: Header guard comment has a typo (`__GST_EFLV_MUX_H_`), harmless but inconsistent.
- **Study notes**: Confirms `GstEFlvMuxPad` adds no new fields; behavior is property-driven through inherited pad state.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvdemux.c`

- **Purpose**: Full FLV demuxer implementation (`flvdemux`) with legacy + enhanced FLV parsing, dynamic pad creation, metadata/tag handling, indexing, and seek support.
- **Important symbols/config**:
  - State machine: `FLV_STATE_HEADER/TAG_TYPE/TAG_VIDEO/TAG_AUDIO/TAG_SCRIPT/SEEK/SKIP`.
  - Parsing entry points: `gst_flv_demux_parse_tag_audio`, `..._video`, `..._script`.
  - Negotiation: `gst_flv_demux_audio_negotiate`, `..._video_negotiate`.
  - Seek/index: `gst_flv_demux_parse_and_add_index_entry`, `gst_flv_demux_create_index`, `..._handle_seek_push/pull`.
  - Streaming config: `DEFAULT_NO_MORE_PADS_THRESHOLD` and property `no-more-pads-threshold`.
  - Track model: per-track `GstFlvDemuxTrack` arrays for audio/video, including multitrack IDs (`audio_%u`, `video_%u`).
- **Dependencies**:
  - GStreamer base/pbutils/audio/video/tag libs.
  - Local FLV defs (`flvdefs.h`).
  - Internal index implementation (`gstindex.c`, `gstmemindex.c` included directly).
- **Integration role**:
  - Core demux element for FLV plugin, handling both push and pull mode.
  - Emits stream-start, stream-collection, segment, tag, and EOS events downstream.
  - Supports enhanced codecs (H265/AV1 FOURCC) and partial eFLV multitrack behavior.
- **Risks (observed in code)**:
  - `gst_flv_demux_clear_tags()` loops `audio_tracks` twice; `video_tracks` tag cleanup appears missing.
  - Framerate renegotiation check uses `fabs(old-new) < 1e-5` as change trigger, likely inverted logic.
  - In video path, first-video timestamp guard checks `audio_first_ts` before setting `video_first_ts` (likely typo/bug).
  - Enhanced multitrack type extraction uses `types & 0xf0` while enum values are small integers, suggesting nibble interpretation mismatch risk.
  - Several FIXME/TODO branches (ModEx parsing, metadata packet handling, non-OneTrack multitrack handling) indicate incomplete eFLV coverage.
- **Study notes**:
  - This file is the behavioral center for FLV support; focus on state transitions, tag header lengths, and codec_data sequencing.
  - Seek behavior diverges substantially between push/pull mode and relies on index completeness.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvdemux.h`

- **Purpose**: Struct/type declarations for `GstFlvDemux`, state enum, and per-track metadata structures.
- **Important symbols/config**:
  - `GstFlvDemuxState` enum drives parser flow.
  - `GstFlvDemux` fields document runtime model: adapter, flow combiner, segment, seek/index flags, track arrays.
  - `GstFlvDemuxTrack` holds codec state, pad, timestamps, discontinuity flags, per-track tags and stream object.
- **Dependencies**: `gst/gst.h`, `gstadapter`, `gstflowcombiner`, local `gstindex.h`.
- **Integration role**: Shared internal contract between class implementation and helper functions in `.c`.
- **Risks**: Large mutable struct with many interdependent flags increases maintenance and concurrency complexity.
- **Study notes**: Useful map for understanding lifecycle/reset paths in `gstflvdemux.c`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvelement.c`

- **Purpose**: One-time debug category initialization helper for FLV elements.
- **Important symbols/config**: `flv_element_init()` with `g_once_init_enter/leave`; initializes `flvdemux_debug`.
- **Dependencies**: `gstflvelements.h`.
- **Integration role**: Called during element registration (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(... flv_element_init(plugin))`) to ensure debug category exists.
- **Risks**: Minimal; only potential confusion is category name reuse across multiple FLV elements.
- **Study notes**: Infrastructure-only file, no media logic.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/flv/gstflvelements.h`

- **Purpose**: Shared FLV plugin header for common init function and element registration declarations.
- **Important symbols/config**:
  - `flv_element_init(GstPlugin*)`.
  - `GST_ELEMENT_REGISTER_DECLARE(flvdemux)`, `... (flvmux)`, `... (eflvmux)`.
- **Dependencies**: `gst/gst.h`, optional `config.h`.
- **Integration role**: Connects individual FLV elements to plugin registration machinery.
- **Risks**: Low; mostly declaration glue.
- **Study notes**: Confirms plugin scope includes legacy mux/demux and enhanced mux element.

