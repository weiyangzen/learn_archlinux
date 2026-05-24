# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavisubtitle.c

Source group: `group-024974-fd596caca807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavimux.c`

- **Purpose**: Implements `avimux` (`GstElement`) that muxes one video stream plus zero/more audio streams into AVI, including OpenDML bigfile handling, RIFF header writing, stream metadata/tags, chunk interleaving, and index generation.
- **Important symbols/configuration**:
  - Registration/type: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(avimux, ...)`.
  - Property: `bigfile` (`PROP_BIGFILE`, default `TRUE`) toggles OpenDML large-file path.
  - Pad templates: `src` (`video/x-msvideo`), request sink pads `video_%u` and `audio_%u` with broad caps.
  - Core flow: `gst_avi_mux_collect_pads()` -> `gst_avi_mux_do_one_buffer()` -> `gst_avi_mux_do_buffer()`.
  - Header/index writers: `gst_avi_mux_riff_get_avi_header()`, `gst_avi_mux_write_index()`, `gst_avi_mux_write_avix_index()`, `gst_avi_mux_bigfile()`.
  - Caps parsers: `gst_avi_mux_vidsink_set_caps()`, `gst_avi_mux_audsink_set_caps()`, MPEG audio scan hook `gst_avi_mux_audsink_scan_mpeg_audio()`.
- **Dependencies**:
  - GStreamer core/base: `GstElement`, `GstPad`, `GstCollectPads`, events/segments, `GstByteWriter`.
  - Media type helpers: `gst/video/video.h`, `gst/audio/audio.h`.
  - RIFF/AVI structs and IDs from local headers (`gstavimux.h`, `gstavielements.h`, `avi-ids.h`).
- **Integration role**:
  - Sink-side collector for multiple pads, source-side push writer.
  - Consumes CAPS/TAG events per stream and emits AVI byte stream with rewritten header at end.
  - Cooperates with downstream seekable sinks by sending byte `SEGMENT` events to rewrite RIFF/AVIX headers and finalize indexes.
- **Risks/edge cases**:
  - Only one video pad allowed; multi-video AVI unsupported by design.
  - Many codec mappings are FourCC heuristics; nonstandard caps/codec_data can produce files with limited player compatibility.
  - Header rewrite assumes downstream can handle reposition-style segment behavior; non-seekable outputs may degrade finalization correctness.
  - Audio VBR/CBR inference (especially MPEG/AAC) depends on parsed input and codec_data quality.
  - Buffer inversion/reorder paths mutate payloads; malformed sizes or channel metadata can produce warnings or wrong layout.
- **Study notes**:
  - Track lifecycle: `reset` -> `start_file` -> per-buffer writes -> `stop_file` header/index rewrite.
  - Understand dual indexing strategy: classic `idx1` vs OpenDML `indx` + superindex entries.
  - Pay attention to `idx_offset`, `total_data`, `data_size/datax_size`: correctness here determines playable output.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavimux.h`

- **Purpose**: Defines `GstAviMux` and per-stream pad state structs used by `gstavimux.c`.
- **Important symbols/configuration**:
  - Limits/constants: `GST_AVI_MAX_SIZE` (`0x40000000`), `GST_AVI_SUPERINDEX_COUNT` (32), index type constants.
  - `GstAviPad`: common stream header (`gst_riff_strh`), chunk tags, per-stream superindex storage, optional hook.
  - `GstAviVideoPad`: `gst_riff_strf_vids`, optional codec_data, `vprp`, prepend buffer.
  - `GstAviAudioPad`: `gst_riff_strf_auds`, WAVEFORMATEX flags/masks, reorder metadata, bitrate/chunk stats, sample counter, codec_data.
  - `GstAviMux`: mux-global RIFF header state, pad list/collector, counters, index buffers/offsets, bigfile state, `enable_large_avi`.
- **Dependencies**:
  - GStreamer core + collectpads + audio APIs.
  - RIFF ID/struct headers (`gst/riff/riff-ids.h`, local `avi-ids.h`).
- **Integration role**:
  - Shared ABI contract between mux implementation and the rest of AVI plugin code.
  - Encodes assumptions like one-video-stream handling and OpenDML chunk/index bookkeeping.
- **Risks/edge cases**:
  - Several counters are 32-bit while total byte position is 64-bit; incorrect boundary handling can break at large sizes.
  - Struct fields are tightly coupled to RIFF writer logic; changes require synchronized updates in serialization code.
- **Study notes**:
  - Read this first to map state variables before tracing `gstavimux.c`.
  - Pay special attention to `idx*`, `data_size/datax_size`, and `samples` semantics.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavisubtitle.c`

- **Purpose**: Implements `avisubtitle`, a parser that extracts subtitle payload from AVI GAB2 subtitle chunks and outputs plain `application/x-subtitle` data.
- **Important symbols/configuration**:
  - Registration/type: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(avisubtitle, ...)`.
  - Pad templates: sink `application/x-subtitle-avi`, src `application/x-subtitle` (fixed caps).
  - Core parser: `gst_avi_subtitle_parse_gab2_chunk()`.
  - Encoding conversion: `gst_avi_subtitle_extract_file()` detects BOM (UTF-8/16/32 LE/BE) and converts to UTF-8.
  - Behavior: expects exactly one input buffer containing complete subtitle file; stores it in `sub->subfile`, re-pushes on seek in `gst_avi_subtitle_send_event()`.
- **Dependencies**:
  - GStreamer element/pad/event/buffer APIs.
  - GLib string/unicode conversion (`g_convert`, UTF validation).
  - Local AVI element registration helper header.
- **Integration role**:
  - Downstream of `avidemux` subtitle stream, upstream of text subtitle parsers (`subparse`) and renderers.
  - Emits subtitle title tag (`GST_TAG_TITLE`) from GAB2 stream name.
- **Risks/edge cases**:
  - Single-buffer assumption: multi-buffer subtitle payloads are treated as unexpected and dropped/EOS-like behavior.
  - Unknown/non-UTF encodings are rejected (warning/error), so some real-world files may fail.
  - Minimal seek handling: on seek, it re-pushes cached subtitle buffer rather than true random access parsing.
- **Study notes**:
  - GAB2 format checks are strict (`magic`, fixed word `0x4`, length bounds), useful for fuzzing/security review.
  - Useful place to inspect subtitle charset handling policy in AVI pipeline.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/gstavisubtitle.h`

- **Purpose**: Public/private header for `GstAviSubtitle` element type and instance/class structs.
- **Important symbols/configuration**:
  - Standard GObject/GStreamer type macros (`GST_TYPE_AVI_SUBTITLE`, casts/checks).
  - `GstAviSubtitle` fields: `src`, `sink`, and cached `subfile` buffer.
- **Dependencies**:
  - GLib/GObject and `gst/gst.h`.
- **Integration role**:
  - Defines the object layout required by `gstavisubtitle.c`; small state surface by design.
- **Risks/edge cases**:
  - State model only supports one cached subtitle file buffer, matching single-chunk parser assumption.
- **Study notes**:
  - Minimal header; most behavior complexity is entirely in `.c` parser/event logic.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/avi/meson.build`

- **Purpose**: Build definition for AVI plugin module (`gstavi`) in `gst-plugins-good`.
- **Important symbols/configuration**:
  - Source set includes mux/demux/subtitle and registration units.
  - Option gate: `if get_option('avi').disabled() subdir_done()`.
  - Produces shared library `gstavi` installed into `plugins_install_dir`.
  - Declared deps: `gst_dep`, `gstriff_dep`, `gstaudio_dep`, `gstvideo_dep`, `gsttag_dep`.
  - `plugin_sources` metadata populated for docs/introspection tooling.
- **Dependencies**:
  - Meson build system and plugin-wide variables (`gst_plugins_good_args`, include dirs, install paths).
- **Integration role**:
  - Wires AVI components into plugin packaging and enables/disables the whole AVI feature set at configure time.
- **Risks/edge cases**:
  - Missing/incorrect dependency declarations here would break link or runtime plugin loading.
  - Option-disabled builds silently omit AVI elements, affecting downstream pipeline availability.
- **Study notes**:
  - Good entry point for understanding compilation unit boundaries and feature gating before code-level tracing.

