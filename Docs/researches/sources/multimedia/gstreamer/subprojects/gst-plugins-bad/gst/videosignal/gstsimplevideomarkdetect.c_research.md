# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstsimplevideomarkdetect.c

Source group: `group-024511-d4578012c9f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstsimplevideomark.c`
- **Purpose**: Implements `simplevideomark`, an in-place `GstVideoFilter` that writes a black/white marker pattern plus optional data bits into the luma plane near bottom-left.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE(simplevideomark, ...)`.
  - Properties: `pattern-width`, `pattern-height`, `pattern-count`, `pattern-data-count` (max 64), `pattern-data` (`guint64`), `enabled`, `left-offset`, `bottom-offset`.
  - Core funcs: `gst_video_mark_transform_frame_ip()`, `gst_video_mark_yuv()`, `gst_video_mark_draw_box()`, `calculate_pw()`.
  - Caps: YUV-family formats via `VIDEO_CAPS` string.
- **Dependencies**: GObject property system, `GstBaseTransform`/`GstVideoFilter`, `GstVideoFrame` plane/stride APIs.
- **Integration role**: Producer half of marker pair; expected to feed `simplevideomarkdetect` downstream.
- **Risks**
  - No `pattern_data_count == 0` guard before `1 << (count - 1)`; can trigger invalid/undefined shift.
  - Partial-clipping path changes draw width (`draw_pw`) and then advances pointer by clipped width, so logical bit-cell width becomes variable at edges.
  - Outside-frame check uses `(y + height) < 0` (likely intended `(y + ph) < 0`), making bounds logic harder to reason about.
- **Study notes**: Marker writing only touches component 0 (luma); chroma untouched, so detection is luminance-threshold based.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstsimplevideomark.h`
- **Purpose**: Public/private element struct and type macros for `GstSimpleVideoMark`.
- **Important symbols/config**
  - Instance fields mirror runtime properties (`pattern_*`, offsets, `enabled`).
  - Declares `gst_video_mark_get_type()` and `GST_ELEMENT_REGISTER_DECLARE(simplevideomark)`.
- **Dependencies**: `gst/video/video.h`, `gst/video/gstvideofilter.h`, GLib type macros.
- **Integration role**: Shared contract between implementation and plugin registration.
- **Risks**
  - Macro bug: `GST_IS_SIMPLE_VIDEO_MARK_CLASS(obj)` uses `klass` internally, not `obj`; likely typo and compile/runtime hazard if used.
- **Study notes**: No private struct separation; all property state is directly in instance struct.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstsimplevideomarkdetect.c`
- **Purpose**: Implements `simplevideomarkdetect`, an in-place detector that validates alternating sync pattern, decodes following bit-cells, and posts bus messages.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE(simplevideomarkdetect, ...)`.
  - Properties: `message`, pattern geometry/count, `pattern-center`, `pattern-sensitivity`, offsets.
  - Core funcs: `gst_video_detect_yuv()`, `gst_video_detect_calc_brightness()`, `gst_video_detect_post_message()`.
  - Message payload structure name: `"GstSimpleVideoMarkDetect"` with `have-pattern`, timestamps, `data`.
- **Dependencies**: Same GStreamer video filter stack + segment time conversion (`gst_segment_to_*_time`).
- **Integration role**: Consumer/decoder for marks created by `simplevideomark`; emits telemetry on bus for app logic.
- **Risks**
  - `message` property is documented as gate, but code posts messages unconditionally (property currently ineffective).
  - Brightness is computed using full `pw` before clipping (`draw_pw`), so edge-overrun reads are possible when marker extends beyond frame width.
  - Same vertical bounds check pattern `(y + height) < 0` appears suspicious.
  - `in_pattern` transition logic posts “lost pattern” once, but “found pattern” posts every frame while present (high message volume).
- **Study notes**: Thresholding model is simple and deterministic: alternating preamble validated with center±sensitivity, data bits decoded by center only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstsimplevideomarkdetect.h`
- **Purpose**: Struct/type declarations for detector element.
- **Important symbols/config**
  - Stores all detection parameters plus runtime latch `in_pattern`.
  - Declares `gst_video_detect_get_type()` and element register declaration.
- **Dependencies**: GstVideoFilter headers and GLib type macros.
- **Integration role**: ABI surface for detector implementation and plugin loader.
- **Risks**
  - Macro bug mirrors marker header: `GST_IS_SIMPLE_VIDEO_MARK_DETECT_CLASS(obj)` references `klass` internally.
- **Study notes**: `in_pattern` is explicit stateful edge detector for pattern appearance/disappearance signaling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstvideoanalyse.c`
- **Purpose**: Implements `videoanalyse`, computing per-frame luma average/variance and optionally posting a `GstVideoAnalyse` element message.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE(videoanalyse, ...)`.
  - Property: `message` boolean.
  - Core funcs: `gst_video_analyse_planar()`, `gst_video_analyse_post_message()`, `gst_video_analyse_transform_frame_ip()`.
  - Supported caps are planar YUV formats only.
- **Dependencies**: GStreamer base/video APIs; uses plane 0 bytes directly for statistics.
- **Integration role**: Lightweight signal-statistics probe in pipelines (monitoring/QC/telemetry).
- **Risks**
  - `message` true can generate per-frame bus traffic at frame rate.
  - Assumes luma is in plane 0 with 8-bit samples (aligned with listed caps, but not generalizable).
- **Study notes**: Variance uses integer `avg` first, then normalized by `255^2`; fast and simple but not numerically sophisticated.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstvideoanalyse.h`
- **Purpose**: Type and instance layout for `GstVideoAnalyse`.
- **Important symbols/config**
  - Fields: `message`, `interval` (currently unused in `.c`), `luma_average`, `luma_variance`.
  - Declares `gst_video_analyse_get_type()` and register declaration.
- **Dependencies**: GstVideoFilter headers + GLib type system.
- **Integration role**: Shared element state definition.
- **Risks**
  - Macro typo again: `GST_IS_VIDEO_ANALYSE_CLASS(obj)` uses `klass` internally.
  - `interval` field appears dead/stale relative to implementation.
- **Study notes**: Header suggests earlier/future throttling intent (`interval`) not realized in current source.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstvideosignal.c`
- **Purpose**: Plugin entrypoint registering videosignal elements.
- **Important symbols/config**
  - `plugin_init()` registers `videoanalyse`, `simplevideomarkdetect`, `simplevideomark`.
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `videosignal`, description “Various video signal analysers”.
- **Dependencies**: Depends on each element’s register macro expansion and plugin framework.
- **Integration role**: Single load unit wiring all three elements into GStreamer registry.
- **Risks**
  - `ret` initialized `FALSE` and combined with `|=`; success if *any* registration succeeds, not all. Typical robust pattern is `ret &= ...` from `TRUE`.
- **Study notes**: Contains explicit maintainer comment discouraging revival of legacy detect element name without rename.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/gstvideosignal.h`
- **Purpose**: Declares `GstVideoSignal` type/struct, seemingly from an older design.
- **Important symbols/config**
  - Defines fields like `width/height`, `brightness`, `brightness_var`, `interval`.
- **Dependencies**: `gst/video/gstvideofilter.h`.
- **Integration role**: In this file set, appears unused by the current plugin entrypoint and element implementations.
- **Risks**
  - Potentially stale/orphaned API surface can mislead maintainers.
- **Study notes**: No matching type implementation is shown here; active elements are separate (`videoanalyse`, `simplevideomark*`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videosignal/meson.build`
- **Purpose**: Build definition for `gstvideosignal` shared plugin.
- **Important symbols/config**
  - Source lists: `vsignal_sources` and `vsignal_headers`.
  - Documentation export: appends full source/header paths into `plugin_sources['videosignal']`.
  - Feature gate: `if get_option('videosignal').disabled() subdir_done()`.
  - Library target: `library('gstvideosignal', ...)` with deps `gstbase_dep`, `gstvideo_dep`, installed to `plugins_install_dir`.
- **Dependencies**: Meson options, common plugin args (`gst_plugins_bad_args`), GStreamer base/video development deps.
- **Integration role**: Connects sources to build/install pipeline and docs indexing.
- **Risks**
  - Build includes possibly stale header (`gstvideosignal.h`), which may preserve dead API unless intentionally kept.
- **Study notes**: Clear modular boundary; enabling/disabling `videosignal` is controlled by Meson feature option.

