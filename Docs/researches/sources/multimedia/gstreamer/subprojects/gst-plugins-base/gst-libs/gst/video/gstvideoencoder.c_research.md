# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoencoder.c

Source group: `group-024781-8baf6f198b3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoencoder.c`
- **Purpose:** Core implementation of `GstVideoEncoder` abstract base class: lifecycle, caps negotiation, frame queueing, event/query handling, QoS, keyframe forcing, metadata/tag propagation, and output push.
- **Important symbols/configuration:**
  - `GstVideoEncoderPrivate`: frame counters, pending events/tags/headers, QoS stats, allocator, input/output `GstVideoCodecState`, force-keyunit queue.
  - Properties: `qos`, `min-force-key-unit-interval`.
  - Adaptive presets: `parse_alternative()`, `find_best_alternative()`, `gst_video_encoder_apply_adaptive_properties()`.
  - Core data-path APIs: `gst_video_encoder_chain()`, `gst_video_encoder_finish_frame()`, `gst_video_encoder_finish_subframe()`, `gst_video_encoder_set_output_state()`, `gst_video_encoder_negotiate()`.
- **Dependencies:** `gstvideoutils*`, `gstvideometa`, `gstvideopool`, `GstPreset`, pad/query/event APIs, `GstVideoCodecFrame/State`.
- **Integration role:** Central adapter between codec subclasses and pipeline mechanics. Subclasses mainly implement `handle_frame` (+ optional `set_format`, allocation, events, metadata policy), while this file enforces ordering, locking, negotiation, and downstream correctness.
- **Risks:**
  - High complexity around lock scopes (`STREAM_LOCK` + `OBJECT_LOCK`) and event/frame queues; easy to regress ordering.
  - Force-keyunit throttling/pending logic is subtle; duplicate/missed requests possible if modified carelessly.
  - Adaptive alternative parsing uses `W*H` threshold; malformed preset keys are ignored with warning.
  - Timestamp adjustments (`min_pts`, inferred DTS) can affect muxers/sinks if assumptions change.
- **Study notes:** Read in this order: type/class init → `setcaps`/state setup → `chain` frame creation → `finish_frame` push path → force-keyunit + QoS + negotiation helpers.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoencoder.h`
- **Purpose:** Public API and subclass contract for video encoder elements.
- **Important symbols/configuration:**
  - Types/macros: `GstVideoEncoder`, `GstVideoEncoderClass`, pad/segment/stream-lock macros.
  - Required/primary vfunc: `handle_frame`; key optional vfuncs: `set_format`, `negotiate`, allocation hooks, event/query hooks, `transform_meta`.
  - Public helpers for subclasses: output state management, buffer allocation, finish/drop/release frame, latency/QoS/keyunit interval, tag merge.
- **Dependencies:** `gstvideoutils.h`, `GstElement`/pad/query/event/allocator types.
- **Integration role:** ABI boundary used by plugin encoders; defines what base class guarantees and what subclass must provide.
- **Risks:** Misusing ownership/transfer rules (`frame` transfer-full APIs, allocator refs) causes leaks/use-after-free; failing to chain parent in event/query hooks can break base behavior.
- **Study notes:** Treat comments as normative behavior contract; map each vfunc to corresponding default implementation in `.c`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideofilter.c`
- **Purpose:** `GstVideoFilter` base class implementation on top of `GstBaseTransform` for frame-based raw video filters.
- **Important symbols/configuration:**
  - Negotiation path: `gst_video_filter_set_caps()` parses `GstVideoInfo` and calls subclass `set_info`.
  - Processing path: `gst_video_filter_transform()` and `gst_video_filter_transform_ip()` map `GstVideoFrame` and call subclass `transform_frame` / `transform_frame_ip`.
  - Allocation path: propose/decide allocation with `gst_video_buffer_pool_new()`, `GST_VIDEO_META_API_TYPE`, optional video alignment.
  - Metadata policy: `gst_video_filter_transform_meta()` keeps simple video-tagged metadata local; delegates others to parent.
- **Dependencies:** `GstBaseTransform`, `gstvideometa`, `gstvideopool`, `gst/video/video.h`.
- **Integration role:** Common scaffolding for many software/hardware video filters; handles caps, map/unmap, pool defaults, QoS enabling.
- **Risks:** Invalid buffer mapping returns warning + `GST_FLOW_OK` (non-fatal), which can hide upstream data issues; passthrough/in-place toggles depend on which vfuncs subclass implements.
- **Study notes:** Compare subclass behavior when only `transform_frame`, only `transform_frame_ip`, or both are implemented.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideofilter.h`
- **Purpose:** Public class/struct definitions for `GstVideoFilter`.
- **Important symbols/configuration:**
  - Instance fields: `negotiated`, `in_info`, `out_info`.
  - Class vfuncs: `set_info`, `transform_frame`, `transform_frame_ip`.
- **Dependencies:** `gstbasetransform.h`, `gst/video/video.h`.
- **Integration role:** Minimal ABI for implementing frame filters with typed video info rather than raw buffers only.
- **Risks:** Subclasses relying on `in_info/out_info` before successful `set_caps` negotiation can misbehave.
- **Study notes:** Keep subclass logic aligned with base expectations: parse via `set_info`, process via mapped `GstVideoFrame`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideometa.c`
- **Purpose:** Implementations of video-related `GstMeta` types and transforms: `GstVideoMeta`, crop meta, ROI meta, GL texture upload meta, timecode meta, plus matrix/scale transform helpers.
- **Important symbols/configuration:**
  - `GstVideoMeta` API type registration with tags and params aggregator (`gst_video_meta_api_params_aggregator`) for alignment merging.
  - Serialization/deserialization (`video_meta_serialize`/`video_meta_deserialize`) for `GstVideoMeta` (versioned format, default map/unmap only).
  - Plane map/unmap default handlers (`default_map`, `default_unmap`).
  - Alignment validation/setters (`gst_video_meta_set_alignment_full`, plane size/height helpers).
  - ROI transform supports copy + scale + matrix-clipped rectangle transformation.
- **Dependencies:** core/meta APIs (`gst_meta_*`), byte reader/writer, `GstVideoInfo`, `GstVideoAlignment`, buffer pool config helpers.
- **Integration role:** Metadata interoperability layer across decoders/filters/encoders/sinks, especially for zero-copy layout constraints and semantic annotations (ROI/timecode/crop/GL upload).
- **Risks:**
  - Serialization rejects custom `map/unmap`; metadata may silently become non-serializable in custom allocators.
  - ROI/rectangle transforms use integer math and clipping; precision/rounding can shift boundaries.
  - Alignment validation failures revert to previous alignment; caller must check return values.
  - Matrix rectangle helper rejects non-axis-preserving transforms (shear/perspective), so downstream must handle `FALSE`.
- **Study notes:** Follow per-meta lifecycle: API type → meta info registration → init/free/transform → public add/get helpers.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideometa.h`
- **Purpose:** Public definitions and APIs for all video metadata types and transform contracts.
- **Important symbols/configuration:**
  - `GstVideoMeta` layout fields (`format`, planes, offsets/strides, alignment, map hooks).
  - Alignment APIs, plane size/height APIs.
  - Transform quarks/macros: `GST_VIDEO_META_TRANSFORM_IS_SCALE`, `..._IS_MATRIX`, and data structs (`GstVideoMetaTransform`, `...Matrix`).
  - Extra meta structs/APIs: crop, GL texture upload, ROI (with params), timecode.
- **Dependencies:** `gst.h`, `video.h`, `gstvideotimecode.h`.
- **Integration role:** Shared metadata ABI used throughout the video stack and allocation negotiation.
- **Risks:** Callers must satisfy map/write preconditions and ownership semantics for attached structures/`user_data`.
- **Study notes:** Cross-check API comments for versioned behavior (`Since:`/deprecated markers) before adding new usage.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideopool.c`
- **Purpose:** `GstVideoBufferPool` implementation for raw video buffers with optional `GstVideoMeta` and alignment-aware allocation.
- **Important symbols/configuration:**
  - Config helpers: `gst_buffer_pool_config_set/get_video_alignment`.
  - Pool options: `GST_BUFFER_POOL_OPTION_VIDEO_META`, `GST_BUFFER_POOL_OPTION_VIDEO_ALIGNMENT`.
  - `video_buffer_pool_set_config()`: parse caps/info (including DMA-DRM caps path), allocator, alignment normalization with allocator alignment.
  - `video_buffer_pool_alloc()`: allocate buffer and optionally attach `GstVideoMeta`.
- **Dependencies:** `gstvideometa.h`, `gstvideopool.h`, `GstBufferPool`, `GstVideoInfo` (+ DMA-DRM helpers).
- **Integration role:** Default pool backend reused by filters/encoders to negotiate memory layout and avoid unnecessary copies.
- **Risks:**
  - Config rejection on size/caps/alignment issues; negotiation fallback logic in callers must handle `FALSE`.
  - Alignment merging ORs stride alignment across planes and allocator align; can increase memory footprint.
  - Requires consistent caps/size assumptions from upstream/downstream.
- **Study notes:** Inspect option handling with allocation query code in `gstvideoencoder.c` and `gstvideofilter.c` for end-to-end behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideopool.h`
- **Purpose:** Public API/types/options for `GstVideoBufferPool`.
- **Important symbols/configuration:**
  - Option string constants for video meta and alignment.
  - Alignment config APIs.
  - `GstVideoBufferPool` type and constructor `gst_video_buffer_pool_new()`.
- **Dependencies:** `gst.h`, `video.h`.
- **Integration role:** Contract used by elements during ALLOCATION query setup.
- **Risks:** Enabling alignment option without video meta is documented as invalid usage pattern.
- **Study notes:** Treat option constants as protocol keys in allocation-query negotiation.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideosink.c`
- **Purpose:** Base video sink behavior on top of `GstBaseSink`: timing defaults, caps-to-video-info parsing, preroll/render dispatch, and rectangle centering helper.
- **Important symbols/configuration:**
  - Default sink timing/QoS: processing deadline 15ms, max lateness 5ms, QoS enabled.
  - Property: `show-preroll-frame` (atomic bool).
  - Rendering hooks: `gst_video_sink_show_preroll_frame()` and `gst_video_sink_show_frame()` call subclass `show_frame`.
  - `gst_video_sink_set_caps()` parses `GstVideoInfo`, optional subclass `set_info`.
  - `gst_video_sink_get_times()` derives end time from duration/fps, with reverse-playback fallback.
  - Utility: `gst_video_center_rect()` (and deprecated wrapper).
- **Dependencies:** `gstvideosink.h`, `GstBaseSink`, `GstVideoInfo`.
- **Integration role:** Common base for concrete output sinks (X11/Wayland/GL/etc.) with consistent timing and preroll policy.
- **Risks:** If subclass ignores/does not sync legacy `width/height` fields, external users of those fields may see stale values; preroll suppression can surprise tests expecting first-frame render in PAUSED.
- **Study notes:** Distinguish base-sink `render/preroll` semantics from subclass `show_frame` single hook.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideosink.h`
- **Purpose:** Public class definition for `GstVideoSink` and helper APIs.
- **Important symbols/configuration:**
  - Instance struct includes legacy public `width`/`height`.
  - Class vfuncs: mandatory `show_frame` override pattern; optional `set_info` notification (`Since: 1.20`).
  - Helper macro `GST_VIDEO_SINK_PAD` and geometry helpers declarations.
- **Dependencies:** `gstbasesink.h`, `video.h`.
- **Integration role:** ABI for sink plugin authors and callers using shared helpers.
- **Risks:** Legacy public fields can diverge from negotiated `GstVideoInfo` unless subclass keeps them updated.
- **Study notes:** Prefer `set_info` + parsed `GstVideoInfo` in new subclasses; keep `show_frame` path lightweight for realtime rendering.

