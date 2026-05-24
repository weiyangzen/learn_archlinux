# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gsth2652json.h

Source group: `group-024255-fc934d913690`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gstav12json.c`
- **Purpose**: GStreamer transform element `av12json` that parses AV1 OBUs and emits a JSON text buffer (`text/x-json,format=av1`) describing parsed sequence/frame metadata.
- **Important symbols/config**:
  - `GstAV12json` holds pads, `GstAV1Parser *parser`, `use_annex_b`, and a persistent `JsonObject *json`.
  - Core paths: `gst_av1_2_json_chain()`, `gst_av1_2_json_handle_one_obu()`, `gst_av1_2_json_sequence_header()`, `gst_av1_2_json_frame_header()`.
  - Caps handling in `gst_av1_2_json_set_caps()` and Annex-B mode detection in `gst_av1_2_json_use_annexb()`.
- **Dependencies**: GStreamer core/base, `gst/codecparsers/gstav1parser.h` (via header), `json-glib`.
- **Integration role**: Consumes `video/x-av1` from parsebin/demux path, parses OBUs incrementally, pushes JSON payload per incoming buffer while preserving timestamps/metadata.
- **Risks**:
  - `self->json` is reused and never cleared per buffer; output can contain stale fields from earlier buffers.
  - In `gst_av1_2_json_use_annexb()`, recognized Annex-B+TU path sets `use_annex_b=TRUE` and returns without `gst_av1_parser_reset(..., TRUE)`; parser mode/state transition may be inconsistent.
  - Very large flat JSON arrays/objects can be expensive for high-frame-rate streams.
- **Study notes**: Good reference for AV1 parser API usage and frame-reference update logic (`gst_av1_parser_reference_frame_update`) after frame/frame-header OBUs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gstav12json.h`
- **Purpose**: Declares final GObject type for `GstAV12json`.
- **Important symbols/config**:
  - `GST_TYPE_AV1_2_JSON`
  - `G_DECLARE_FINAL_TYPE (GstAV12json, ...)`
- **Dependencies**: `gst/codecparsers/gstav1parser.h`, GObject/GStreamer type system.
- **Integration role**: Public type declaration consumed by `plugin.c` and element implementation.
- **Risks**: End-comment typo (`__GST_AV1_2_TXT_H__`) could confuse maintainers but not functional.
- **Study notes**: Standard minimalist element header pattern in gst-plugins-bad.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gsth2642json.c`
- **Purpose**: `h2642json` element; parses H.264 NAL units (Annex-B or AVC/AVC3) and emits JSON (`text/x-json,format=h264`) for SPS/PPS/slice metadata.
- **Important symbols/config**:
  - `GstH2642json` fields: parser, `nal_length_size`, `use_avc`, persistent `json`.
  - Parsing entry points: `gst_h264_2_json_parse_sps/parse_pps/parse_slice`, dispatched by `gst_h264_2_json_decode_nal`.
  - Codec config bootstrap: `gst_h264_2_json_get_codec_data()` + `gst_h264_2_json_parse_codec_data()`.
- **Dependencies**: `gst/codecparsers/gsth264parser.h`, GStreamer pad/event APIs, `json-glib`.
- **Integration role**: Converts both in-band and `codec_data` parameter sets into readable JSON; useful for stream introspection/debug in pipelines.
- **Risks**:
  - `self->json` is never reset per buffer, so fields can persist across frames/NALs.
  - PPS with FMO (`num_slice_groups_minus1 > 0`) is explicitly unsupported and returns error path.
  - Slice JSON key naming bug: L1 fields are stored under L0-style names (`"ref pic list modification flag l0"` / `"n ref pic list modification l0"` repeated).
- **Study notes**: Demonstrates practical parser-state priming from AVC `codec_data` before slice parsing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gsth2642json.h`
- **Purpose**: Type declaration header for `GstH2642json`.
- **Important symbols/config**:
  - `GST_TYPE_H264_2_JSON`
  - `G_DECLARE_FINAL_TYPE (GstH2642json, ...)`
- **Dependencies**: `gst/codecparsers/gsth264parser.h`.
- **Integration role**: Shared declaration used by implementation and plugin registration.
- **Risks**: End-comment typo (`__GST_H264_2_TXT_H__`) is cosmetic.
- **Study notes**: Follows same structure as AV1/VP8/H265 headers for plugin consistency.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gsth2652json.c`
- **Purpose**: `h2652json` element; parses H.265/HEVC NAL units (Annex-B or hvc1/hev1 length-prefixed) and emits JSON (`text/x-json,format=h265`) for VPS/SPS/PPS/SEI/slice data.
- **Important symbols/config**:
  - `GstH2652json` adds `split_nalu` (`GArray`) for HEVC packet splitting, `nal_length_size`, `use_hevc`.
  - Rich helper serializers: `gst_h265_2_json_hrd_params`, `..._profile_tier_level`, `..._scaling_list`.
  - Codec data parser: `gst_h265_2_json_parse_codec_data()` reads `hvcC` format.
- **Dependencies**: `gst/codecparsers/gsth265parser.h`, `json-glib`, GStreamer base/pad/event APIs.
- **Integration role**: Central HEVC inspection element; captures parameter sets and slice-level control data for debugging/analysis pipelines.
- **Risks**:
  - Persistent `self->json` with no per-buffer clear can leave stale sections.
  - Likely indexing bug in SPS LT reference export: `used_by_curr_pic_lt_sps_flag[i]` used inside `for (j ...)` loop (should likely index `j`).
  - Potential off-by-one in slice list loops using `< num_ref_idx_*_active_minus1` (minus1 fields typically imply count `+1`).
  - High serialization overhead due to massive nested arrays (PTL/scaling/weights).
- **Study notes**: Good map of parser structs to human-readable JSON; useful for understanding HEVC syntax element organization.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gsth2652json.h`
- **Purpose**: Type declaration for `GstH2652json`.
- **Important symbols/config**:
  - `GST_TYPE_H265_2_JSON`
  - `G_DECLARE_FINAL_TYPE (GstH2652json, ...)`
- **Dependencies**: `gst/codecparsers/gsth265parser.h`.
- **Integration role**: Shared API surface for plugin init and implementation.
- **Risks**: End-comment typo (`__GST_H265_2_TXT_H__`) is non-functional.
- **Study notes**: Mirrors other codec2json headers for predictable plugin structure.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gstvp82json.c`
- **Purpose**: `vp82json` element; parses VP8 frame headers and emits JSON (`text/x-json,format=vp8`) with frame-level and entropy/range-decoder metadata.
- **Important symbols/config**:
  - `GstVp82json` contains `GstVp8Parser parser`, `frame_counter`, persistent `json`.
  - Main path: `gst_vp8_2_json_chain()`, plus state reset in `gst_vp8_2_json_change_state()` (`READY->PAUSED` resets frame counter).
- **Dependencies**: `gst/codecparsers/gstvp8parser.h`, GStreamer base/event APIs, `json-glib`.
- **Integration role**: Lightweight VP8 bitstream introspection tool, especially keyframe structure and probability tables.
- **Risks**:
  - Same persistent-JSON accumulation risk (object not cleared before next buffer).
  - Keyframe path serializes large probability tensors; can be CPU/memory heavy.
  - On parse failure it warns and exits chain with mapped-buffer cleanup, but does not push error metadata downstream.
- **Study notes**: Simpler than H26x/AV1 variants; useful starter for understanding plugin pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/gstvp82json.h`
- **Purpose**: Type declaration header for `GstVp82json`.
- **Important symbols/config**:
  - `GST_TYPE_VP8_2_JSON`
  - `G_DECLARE_FINAL_TYPE (GstVp82json, ...)`
- **Dependencies**: `gst/codecparsers/gstvp8parser.h`.
- **Integration role**: Used by implementation and `plugin.c` registration.
- **Risks**: End-comment typo (`__GST_VP8_2_TXT_H__`) only affects readability.
- **Study notes**: Consistent with the codec2json header template.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/meson.build`
- **Purpose**: Build definition for codec2json plugin shared library.
- **Important symbols/config**:
  - `codec2json_sources` includes AV1/H264/H265/VP8 element sources + `plugin.c`.
  - `cp_args = ['-DGST_USE_UNSTABLE_API']` signals reliance on unstable parser APIs.
  - Optional dependency gate: `json-glib-1.0 >= 1.6.6`, conditioned by Meson option `codec2json`.
  - Library target: `gstcodec2json`, installed into `plugins_install_dir`.
- **Dependencies**: `gstvideo_dep`, `gstcodecparsers_dep`, `json_dep`.
- **Integration role**: Hooks this module into gst-plugins-bad plugin aggregation (`plugins += [gstcodec2json]`) and doc source registration.
- **Risks**: Feature silently unavailable if `json-glib` missing or option disabled; unstable API define may require close tracking with parser changes.
- **Study notes**: Useful for understanding optional plugin enablement and transitive dependency footprint.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/codec2json/plugin.c`
- **Purpose**: Plugin entrypoint registering all codec2json elements.
- **Important symbols/config**:
  - `plugin_init()` registers: `vp82json`, `av12json`, `h2642json`, `h2652json`.
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `codec2json`, LGPL, description.
- **Dependencies**: Element headers; GStreamer plugin registration macros/runtime.
- **Integration role**: Single integration hook making individual element types discoverable in GStreamer registries.
- **Risks**: Registration failure of any one element causes plugin init failure (`return FALSE`), so one broken type disables the whole plugin.
- **Study notes**: Straightforward canonical gst plugin bootstrap; good place to add future codec2json element registrations.

