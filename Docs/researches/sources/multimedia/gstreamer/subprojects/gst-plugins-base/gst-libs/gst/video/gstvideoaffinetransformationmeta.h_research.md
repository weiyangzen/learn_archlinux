# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoaffinetransformationmeta.h

Source group: `group-024779-40460f872531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/TODO`
- **Purpose:** Design backlog for unifying video encoder/decoder base classes with the audio base-class model and broader GStreamer API conventions.
- **Important symbols/config:** Calls out API alignment work (`GstVideoState`, `GstVideoInfo` backport ideas), private-instance migration (`GInstancePrivate`), and moving shared objects into `video.[ch]`.
- **Dependencies:** Conceptual dependency on audio base-class behavior and 0.10/0.11 compatibility constraints.
- **Integration role:** Strategic roadmap for future refactors and bug fixes in video base infrastructure.
- **Risks:** Several long-standing behavioral gaps (drain/reset semantics, partial frames, QoS/drop API, multicore detection) suggest compatibility and correctness debt in subclasses.
- **Study notes:** Use listed bug IDs as entry points to understand historical design decisions and unresolved API tradeoffs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/colorbalance.c`
- **Purpose:** Implements `GstColorBalance` GType interface registration, signal setup, and public wrapper calls for channel/value operations.
- **Important symbols/config:** `gst_color_balance_get_type()`, `gst_color_balance_base_init()`, `VALUE_CHANGED` signal, wrappers (`list_channels`, `set_value`, `get_value`, `get_balance_type`), helper `gst_color_balance_value_changed()`.
- **Dependencies:** GLib/GObject interface system, `GstColorBalanceChannel`, signal dispatch.
- **Integration role:** Common control interface for elements exposing brightness/contrast/hue/saturation-like controls.
- **Risks:** API still relies on signals with explicit FIXME about thread safety/message-based replacement; `get_value()` fallback to `channel->min_value` can mask missing implementations.
- **Study notes:** Compare with audio-control interfaces and newer thread-safe notification patterns in GStreamer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/colorbalance.h`
- **Purpose:** Public interface definition for `GstColorBalance`.
- **Important symbols/config:** `GstColorBalanceType` enum, `GstColorBalanceInterface` vfunc table, macros for type/interface checks, exported wrapper APIs.
- **Dependencies:** `gst/gst.h`, `colorbalancechannel.h`, `GST_VIDEO_API` export layer.
- **Integration role:** ABI contract for sinks/filters implementing runtime color controls.
- **Risks:** Legacy interface macros (`G_TYPE_INSTANCE_GET_INTERFACE`) and reserved padding indicate ABI preservation constraints.
- **Study notes:** Confirm implementers set all required vfuncs, especially `get_balance_type`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/colorbalancechannel.c`
- **Purpose:** Implements `GstColorBalanceChannel` object type and its `value-changed` signal.
- **Important symbols/config:** `gst_color_balance_channel_get_type()`, class init signal registration, `dispose()` cleanup of `label`.
- **Dependencies:** GObject lifecycle/signals.
- **Integration role:** Per-control channel object (e.g., hue/saturation) used by `GstColorBalance` implementations.
- **Risks:** Mutable public fields with manual cleanup require disciplined ownership by element implementations.
- **Study notes:** Review signal emission paths from `gst_color_balance_value_changed()` for consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/colorbalancechannel.h`
- **Purpose:** Public struct/class declaration for color balance channels.
- **Important symbols/config:** Public fields `label`, `min_value`, `max_value`; type macros; class signal callback.
- **Dependencies:** `gst/video/video-prelude.h` export and GObject ABI padding.
- **Integration role:** Shared metadata object passed through color-balance APIs and signals.
- **Risks:** Cleanup macro uses `gst_object_unref` for a `GObject`-derived type; verify intended behavior in this tree.
- **Study notes:** Treat struct fields as ABI-stable; avoid extending without reserved-slot usage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/convertframe.c`
- **Purpose:** Implements synchronous and asynchronous one-shot video sample conversion via temporary in-process pipelines.
- **Important symbols/config:** Pipeline builders (`build_convert_frame_pipeline*`), encoder discovery (`get_encoder()`), crop-meta stripping probe, sync API `gst_video_convert_sample()`, async API `gst_video_convert_sample_async()`, refcounted context struct with timeout/bus callbacks.
- **Dependencies:** `appsrc/appsink`, `videoconvert/videoscale/videocrop`, optional GL (`gldownload`), D3D11/12 conversion elements, encoder factories.
- **Integration role:** Utility layer used by higher-level code needing ad-hoc conversion to raw formats or encoded image caps.
- **Risks:** High complexity and per-call pipeline cost; callback/lifetime ordering is delicate; string/error paths include minor inconsistencies (e.g., PAUSED vs “PLAYING” message text); async signal disconnect path should be audited carefully.
- **Study notes:** Trace both sync and async flow from caps sanitization (framerate removed) through pipeline state transitions and bus/timeout termination.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gsth274.c`
- **Purpose:** Registers boxed GTypes and implements copy/free helpers for H.274-related SEI payload structs.
- **Important symbols/config:** Boxed type getters for registered/unregistered user data and digitally signed content structures; deep-copy/free helpers for variable-length buffers and strings.
- **Dependencies:** GLib boxed types, memory helpers (`g_memdup2`, `g_strdup`, `g_free`).
- **Integration role:** Safe value transport for metadata parsed from H.274 SEI messages.
- **Risks:** Copy helpers assume destination structs are caller-managed/clean; large length fields can drive large allocations; const-cast free pattern relies on ownership conventions.
- **Study notes:** Validate callers always pair copy/free and sanitize parsed lengths before copy.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gsth274.h`
- **Purpose:** Public API/types for H.274 user-data and digitally-signed-content structures.
- **Important symbols/config:** Struct layouts, boxed GType macros, exported copy/free function declarations, `Since: 1.30` annotations.
- **Dependencies:** `gstvideoutils.h`, GLib fundamental types.
- **Integration role:** ABI surface for parsers/metadata users handling new H.274 SEI semantics.
- **Risks:** Fields expose raw pointers/lengths directly; misuse can cause ownership and bounds errors.
- **Study notes:** Keep parser outputs normalized to these structs; review length semantics (`*_minus1` fields) carefully.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoaffinetransformationmeta.c`
- **Purpose:** Implements `GstVideoAffineTransformationMeta` registration, copy transform, identity initialization, and matrix composition utility.
- **Important symbols/config:** API/meta type registration, `gst_buffer_add_video_affine_transformation_meta()`, `gst_video_affine_transformation_meta_apply_matrix()`.
- **Dependencies:** GstMeta framework, buffer transform copy behavior.
- **Integration role:** Carries per-buffer geometric transform metadata through pipelines.
- **Risks:** Matrix convention is column-major with specific coordinate assumptions; wrong consumer interpretation leads to visual errors.
- **Study notes:** Verify producer/consumer agree on matrix multiplication order (`meta * matrix`) and coordinate space.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoaffinetransformationmeta.h`
- **Purpose:** Public declaration of affine transformation meta and helper APIs/macros.
- **Important symbols/config:** meta API/info macros, caps/buffer-pool feature strings, `matrix[16]` semantics docs.
- **Dependencies:** `gst/video/video.h` and generic `GstMeta`.
- **Integration role:** Negotiation and transport contract for affine-transform-aware elements.
- **Risks:** Optional meta capability requires explicit caps feature/buffer-pool option handling; omission can silently drop transform intent.
- **Study notes:** Inspect downstream elements for `GST_CAPS_FEATURE_META_GST_VIDEO_AFFINE_TRANSFORMATION_META` support.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoaggregator.c`
- **Purpose:** Core implementation of `GstVideoAggregator` base class and pad subclasses for multi-stream video composition with conversion, timing, QoS, and allocation handling.
- **Important symbols/config:**  
  `GstVideoAggregatorPad` properties (`zorder`, `repeat-after-eos`, `max-last-buffer-repeat`),  
  `GstVideoAggregatorConvertPad`/`ParallelConvertPad` conversion logic,  
  aggregate loop (`gst_video_aggregator_aggregate()`), queue fill (`gst_video_aggregator_fill_queues()`), caps negotiation/update/fixation, QoS state, task-pool setup via context/default shared pool, `force-live` property.
- **Dependencies:** `GstAggregator` base class, `GstVideoConverter`, task pools, buffer pools, caps/segment/QoS/event/query subsystems.
- **Integration role:** Base for compositor/mixer-style elements; centralizes synchronization, per-pad staging, format reconciliation, and frame dispatch.
- **Risks:** High concurrency/state complexity (locks, pending caps, async conversion finish paths); many timestamp/segment edge paths (`duration == -1`, reverse playback, EOS-repeat rules); negotiation mistakes can crash without strict reconfigure handling.
- **Study notes:** Read execution path in order: sink caps/events -> negotiation -> `fill_queues` -> prepare/conversion -> subclass `aggregate_frames` -> cleanup/QoS accounting.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoaggregator.h`
- **Purpose:** Public API and subclassing contract for video aggregator and aggregator pad variants.
- **Important symbols/config:** Type macros, pad/class vfuncs (`prepare_frame`, `prepare_frame_start/finish`, `clean_frame`, `update_conversion_info`), aggregator class hooks (`update_caps`, `aggregate_frames`, `create_output_buffer`, `find_best_format`), execution task-pool getter.
- **Dependencies:** `gst/base/gstaggregator.h`, `gst/video/video.h`.
- **Integration role:** Defines extension points used by concrete aggregators to implement composition/blending behavior.
- **Risks:** ABI-locked vfunc contracts demand strict override pairing (`prepare_frame_start` with `prepare_frame_finish`); misuse can break frame lifecycle.
- **Study notes:** For subclass work, start from required `aggregate_frames` and optional `find_best_format`/`create_output_buffer`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideocodecalphameta.c`
- **Purpose:** Implements meta carrying a second encoded buffer representing alpha-channel data.
- **Important symbols/config:** API/info type registration, copy transform that refs alpha buffer, init/free ownership transfer, `gst_buffer_add_video_codec_alpha_meta()`.
- **Dependencies:** GstMeta lifecycle and `GstBuffer` refcounting.
- **Integration role:** Internal mechanism for codecs/containers that store color and alpha as separate encoded payloads.
- **Risks:** Ownership transfer in init is subtle; incorrect caller ownership can leak or double-unref; no structural validation between main and alpha buffer.
- **Study notes:** Check all producers/consumers agree on pairing semantics and timing of alpha buffer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideocodecalphameta.h`
- **Purpose:** Public declaration of codec-alpha meta type and add/get helpers.
- **Important symbols/config:** `GstVideoCodecAlphaMeta` struct with `GstBuffer *buffer`, API/info macros, getter macro.
- **Dependencies:** Generic video/GstMeta headers.
- **Integration role:** ABI contract for transporting encoded alpha side-data between compatible elements.
- **Risks:** Documentation-level constraint (“same dimension”) is not enforced in code; interoperability depends on caller discipline.
- **Study notes:** Validate dimension/codec alignment in surrounding element logic, not in meta layer.

