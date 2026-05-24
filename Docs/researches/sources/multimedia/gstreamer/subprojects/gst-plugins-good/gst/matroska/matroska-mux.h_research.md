# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/matroska/matroska-mux.h

Source group: `group-025000-9196910874a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/matroska/matroska-mux.c`

- **Purpose:** Implements the `matroskamux` GStreamer element (a `GstAggregator` subclass) that muxes audio/video/subtitle streams into Matroska/WebM, writes EBML headers/segments/tracks/clusters/cues/tags/chapters, and manages streamable vs seekable output behavior.
- **Core flow:**  
  `gst_matroska_mux_sink_event()` parses CAPS/TAG/TOC/custom events per sink pad, `gst_matroska_mux_*_pad_setcaps()` maps caps to Matroska codec IDs + codec private data, `gst_matroska_mux_aggregate()` picks the next pad by timestamp, writes headers on first data, and writes blocks via `gst_matroska_mux_write_data()`.
- **Important symbols/configuration:**
  - Element properties: `writing-app`, `version` (DocType version 1..2), `min-index-interval`, `streamable`, `timecodescale`, `min-cluster-duration`, `max-cluster-duration`, `offset-to-zero`, `creation-time`, `cluster-timestamp-offset`.
  - Pad templates: request pads `video_%u`, `audio_%u`, `subtitle_%u`; src caps include Matroska/WebM media types.
  - `GstMatroskaMuxPad` property: `frame-duration` controls writing default/block durations.
  - Timestamp/cluster controls: cluster rotation on keyframe, forced key unit, duration thresholds, and 16-bit relative timestamp safety.
- **Codec handling highlights:**
  - Broad caps support (MPEG/H26x/VPx/AV1/FFV1/Dirac/ProRes, Vorbis/FLAC/Opus/Speex/AAC/PCM/AC3/etc., Kate/UTF8/ASS/SSA/VobSub).
  - Multiple codec-private builders/parsers (`xiphN_streamheader_to_codecdata`, FLAC/Speex/Opus helpers, VP9 validation + synthesis from caps).
  - Mid-stream caps changes are mostly rejected after header emission; selective field filtering allows practical tolerance for some codecs (notably H26x in-band cases and VPx profile/streamheader churn).
- **Metadata/chapter/tag integration:**
  - Converts GStreamer tags to Matroska `SimpleTag` mappings.
  - Writes stream tags targeted by track UID.
  - Writes TOC chapters with generated numeric ChapterUID + preserves user UID as ChapterStringUID; builds internal TOC for chapter-tag targeting.
  - Video color/mastering/projection metadata emission from caps/tags.
- **Dependencies:**
  - GStreamer core/base/aggregator APIs, `gst/audio`, `gst/tag`, `gst/pbutils/codec-utils`, `gst/riff`.
  - Local Matroska/EBML plumbing: `ebml-write.h`, `matroska-ids.h`, `gstmatroskaelements.h`.
- **Integration role in plugin:** Registered as `matroskamux` (`GST_RANK_PRIMARY`), plugin-facing sink pad factory and mux state machine; central writer for `.mkv/.mka/.webm` output in `gst-plugins-good`.
- **Risks / sharp edges:**
  - Timestamp scaling/rounding is delicate (explicit TODOs mention invalid values/time scaling correctness).
  - Many codec-specific paths; malformed `codec_data`/`streamheader` can fail late at caps negotiation.
  - Non-seekable downstream forces `streamable=true`, changing output structure (no final seek-based fixups/cues behavior).
  - Some spec/interop compromises are intentional (`avc3/hev1/vvi1` warnings, partial stereoscopic handling, Android empty-tag workaround).
  - Header timing sensitivity: pads receiving caps after header write are rejected.
- **Study notes:**
  - Trace lifecycle: `*_init` → `*_start_file` → `*_aggregate/write_data` → `*_finish`.
  - For behavior debugging, focus on `check_new_caps()`, cluster split logic, and streamable vs non-streamable branches.
  - Cross-read with `ebml-write.*` and `matroska-ids.h` to fully understand binary layout and seekhead patching.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/matroska/matroska-mux.h`

- **Purpose:** Declares the muxer and mux-pad object types, state enum, and internal data model used by `matroska-mux.c`.
- **Important symbols/configuration:**
  - Type macros: `GST_TYPE_MATROSKA_MUX`, `GST_TYPE_MATROSKA_MUX_PAD`, cast/check helpers.
  - State enum: `GST_MATROSKA_MUX_STATE_START`, `HEADER`, `DATA`.
  - `GstMatroskaMuxPad` fields: per-pad caps handler (`capsfunc`), track context pointer, stream tags, observed time bounds, and frame-duration controls.
  - `GstMatroskaMux` fields: EBML writer handle, stream counters, mux properties (doctype/version/timescale/cluster limits/index interval), offset and duration tracking, segment element byte positions for patch-back, current cluster bookkeeping, force-key-unit event, internal TOC, WebM mode flag.
- **Dependencies:** Includes GStreamer base headers plus local `ebml-write.h` and `matroska-ids.h`; relies on `GstMatroskaTrackContext`/`GstMatroskaIndex` types defined in adjacent Matroska headers.
- **Integration role:** Defines private runtime state contract between class init/event/aggregate/write paths in `matroska-mux.c`; this header is the structural backbone for mux operation and plugin ABI-facing type registration.
- **Risks / design implications:**
  - Significant mutable shared state (positions, cluster, durations, tags/TOC) requires careful lock discipline (`GST_OBJECT_LOCK` in C file).
  - Many fields are “private by convention” in a public struct style common in older GStreamer code, so accidental external coupling is possible if misused.
- **Study notes:**
  - Read this header first to map fields, then track where each field is written/read in `matroska-mux.c`.
  - Pay special attention to position fields (`*_pos`) and cluster timing fields; they explain finalization/seekhead patching behavior.

