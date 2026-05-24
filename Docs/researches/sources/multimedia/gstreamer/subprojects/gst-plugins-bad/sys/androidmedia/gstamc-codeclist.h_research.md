# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-codeclist.h

Source group: `group-024526-87b23cb294c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstahcsrc.c`
- **Purpose:** Implements `ahcsrc`, a live `GstPushSrc` camera source backed by Android `android.hardware.Camera` JNI wrappers, with `GstPhotography` control support.
- **Important symbols/configuration:** `GST_AHC_SRC_CAPS_STR`; `NUM_CALLBACK_BUFFERS`; large property table (`device`, stabilization, zoom, photography props); state hooks (`start/stop/unlock/query`); preview callbacks (`gst_ahc_src_on_preview_frame`, `gst_ahc_src_on_error`, autofocus callback).
- **Dependencies:** GStreamer base/video/photography APIs, JNI helpers (`gstjniutils.h`), Android camera/surface-texture wrappers (`gst-android-hardware-camera`, `gstamcsurfacetexture-jni`), `GstDataQueue`.
- **Integration role:** Negotiates camera preview caps/rates, pushes camera frames into the pipeline via queue-backed `create()`, and maps Android camera controls into standard `GstPhotography` properties/messages.
- **Risks:** Unbounded queue (`_data_queue_check_full` always `FALSE`) can grow under downstream backpressure; string-to-enum mappings compare pointers (`==`) not string contents, which is fragile unless wrapper constants are interned; zoom getter range check uses `< max_zoom` (likely excludes max index); heavy per-frame JNI/queue path is lock-sensitive.
- **Study notes:** Confirm where string constants are allocated in camera wrapper; review callback thread model and whether queue bounds should be enforced; verify timestamp policy (first frame drop + clock-derived duration) against downstream latency expectations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstahcsrc.h`
- **Purpose:** Declares `GstAHCSrc`/`GstAHCSrcClass` and internal state layout for the camera source element.
- **Important symbols/configuration:** GObject type macros; fields for JNI camera/texture objects, frame queue, negotiated format/size/fps, `smooth_zoom`, mutex, and `device` property.
- **Dependencies:** GStreamer pushsrc/dataqueue headers plus Android camera/surface JNI wrapper headers.
- **Integration role:** Shared contract between element implementation and plugin registration/type system.
- **Risks:** `GList *data` is present but unused in visible implementation, suggesting stale state surface.
- **Study notes:** Cross-check with any out-of-tree patches for ABI/struct-field usage before refactors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstahssrc.c`
- **Purpose:** Implements `ahssrc`, a live push source that emits Android sensor samples as buffers.
- **Important symbols/configuration:** Properties `sensor-delay`, `alpha` (exponential smoothing), `sample-interval`; caps from `GST_SENSOR_CAPS_MAKE`; callback registration helper; smoothing path in `gst_ahs_src_update_smoothing`.
- **Dependencies:** GStreamer base/pushsrc/dataqueue/clock, JNI utils, Android sensor wrapper API, sensor caps/types (`gstsensors.h`).
- **Integration role:** Bridges Android sensor listener callbacks to pipeline buffers with pipeline-clock PTS and optional smoothing/downsampling.
- **Risks:** `gst_ahs_src_get_property()` lacks `break` after `PROP_SENSOR_DELAY` (fallthrough bug); `gst_ahs_src_get_size()` returns boolean from `buffer_size` but never writes `*size`; lock held across callback processing and queue push may contend under high event rates; asserts in `stop()` can abort on inconsistent lifecycle.
- **Study notes:** Validate caps/type naming path (`type` string -> enum by name), and test property updates at runtime (re-register path) under active streaming.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstahssrc.h`
- **Purpose:** Declares sensor source object/class and internal fields.
- **Important symbols/configuration:** Type macros, property/state fields (delay/alpha/interval, sensor manager/listener, smoothing buffers, queue).
- **Dependencies:** GStreamer pushsrc/dataqueue and Android sensor wrapper.
- **Integration role:** Structural definition consumed by `gstahssrc.c`.
- **Risks:** Macro typo: `GST_IS_AHS_SRC_CLASS(obj)` uses `klass` identifier, likely compile/use bug if macro is expanded.
- **Study notes:** Fix macro correctness before wider use; check if unused currently masks the defect.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-codec.c`
- **Purpose:** Thin dispatch layer for codec operations through global `GstAmcCodecVTable`.
- **Important symbols/configuration:** Global `gst_amc_codec_vtable`; wrappers for lifecycle, buffer dequeue/queue, format, bitrate/keyframe control, and surface-texture creation.
- **Dependencies:** `gstamc-codec.h`, GLib assertions/errors.
- **Integration role:** Decouples common plugin logic from backend-specific JNI/static implementation.
- **Risks:** Hard dependency on prior vtable initialization (`g_assert` in every call); runtime abort if init order breaks.
- **Study notes:** Trace `gst_amc_static_init()` path that populates the vtable; verify no calls occur before plugin init finalization.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-codec.h`
- **Purpose:** Defines codec/buffer public ABI and codec vtable interface.
- **Important symbols/configuration:** `GstAmcBuffer`, `GstAmcBufferInfo`, `GstAmcCodecVTable` function pointers, and wrapper prototypes.
- **Dependencies:** `gstamc-format.h`, `gstamcsurfacetexture.h`, GLib/GStreamer types.
- **Integration role:** Shared abstraction boundary between high-level AMC plugin and platform-specific codec backend.
- **Risks:** ABI surface is large; missing/partial backend implementations can fail late.
- **Study notes:** Good anchor for understanding required backend completeness across Android API variants.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-codeclist.h`
- **Purpose:** Declares codec enumeration/capabilities query API via opaque handles.
- **Important symbols/configuration:** Codec info/capabilities handle types; profile-level and value-range structs; functions for codec count, supported mime types, color formats, profile-levels, and video ranges.
- **Dependencies:** GLib/GStreamer core types.
- **Integration role:** Feeds codec scanning and dynamic element registration in `gstamc.c`.
- **Risks:** Opaque-handle ownership discipline is critical; mismatched free paths can leak JNI/global refs.
- **Study notes:** Pair with backend implementation to verify error semantics and null/empty capability behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-constants.h`
- **Purpose:** Centralizes numeric constants mirrored from Android media/audio classes plus vendor extensions.
- **Important symbols/configuration:** MediaCodec buffer/info flags, color format IDs, profile/level constants (HEVC/AVC/H263/MPEG4/AAC), channel mask constants.
- **Dependencies:** None beyond C headers; consumed broadly by mapping logic.
- **Integration role:** Compatibility layer enabling profile/color/channel conversion without Java lookups at runtime.
- **Risks:** Constant drift vs Android platform revisions (file itself notes this); vendor-specific values can be fragile.
- **Study notes:** Any platform update should audit this file first, especially codec/color IDs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-format.c`
- **Purpose:** Thin dispatch wrappers for `MediaFormat`-like operations via `GstAmcFormatVTable`.
- **Important symbols/configuration:** Global `gst_amc_format_vtable`; constructors for audio/video formats; typed getters/setters; buffer get/set.
- **Dependencies:** `gstamc-format.h`, GLib assertions/errors.
- **Integration role:** Common format API layer used by codec elements without direct backend coupling.
- **Risks:** Same init-order assert risk as codec vtable wrappers.
- **Study notes:** Trace where format vtable is bound alongside codec/codeclist backends in static init.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc-format.h`
- **Purpose:** Declares format abstraction and vtable contract.
- **Important symbols/configuration:** `GstAmcFormatVTable` with create/free/string conversion and key-value typed accessors.
- **Dependencies:** GLib/GStreamer.
- **Integration role:** Backend-independent `MediaFormat` interface for encoder/decoder setup.
- **Risks:** Caller/key typing mismatches rely on backend error reporting; no compile-time safety.
- **Study notes:** Useful map for expected `MediaFormat` keys used in enc/dec modules.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc.c`
- **Purpose:** Core Android MediaCodec plugin module: initialization, codec scanning/caching, dynamic element registration, caps generation, color-format conversion/copy, profile/channel mapping.
- **Important symbols/configuration:** `GST_AMC_CODEC_CACHE_VERSION`; `codec_infos` global queue; `ignore_unknown_color_formats` (env `GST_AMC_IGNORE_UNKNOWN_COLOR_FORMATS`); `scan_codecs()`, `register_codecs()`, `gst_amc_codec_info_to_caps()`, `gst_amc_color_format_*`, profile/level mapping tables.
- **Dependencies:** GStreamer plugin/type system, video/audio caps APIs, Android API level helper, codeclist/codec/format abstractions, JNI optional camera/sensor init, ORC memcpy fallback.
- **Integration role:** Discovers platform codecs, ranks/registers per-codec elements (`amcviddec-*`, etc.), and provides shared conversion/mapping utilities for AMC dec/enc elements and optional `ahcsrc`/`ahssrc` registration.
- **Risks:** Device/vendor heuristics are extensive and brittle; cache schema requires manual version bump; strict unknown-color-format policy may hide potentially usable codecs; `gst_amc_hevc_tier_level_to_string()` appears to return on first loop iteration unconditionally (logic bug); many device-specific exceptions imply maintenance burden.
- **Study notes:** Prioritize tests around codec scan/registration on mixed vendor devices and validate HEVC tier/level mapping behavior; inspect decoder/encoder modules for reliance on `gl_output_only` and color-copy paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamc.h`
- **Purpose:** Public/shared declarations for AMC plugin internals: codec info structs, conversion/mapping utilities, error-reporting macros.
- **Important symbols/configuration:** `GstAmcCodecType`, `GstAmcCodecInfo`, `GstAmcColorFormatInfo`, copy direction enum, mapping function prototypes, `GST_ELEMENT_ERROR_FROM_ERROR` / `GST_ELEMENT_WARNING_FROM_ERROR`.
- **Dependencies:** GStreamer core/video/audio plus codec/codeclist/format headers.
- **Integration role:** Central header used by AMC audio/video codec elements and helper modules.
- **Risks:** Macros clear `GError` and emit element messages; misuse can hide upstream error context if reused incorrectly.
- **Study notes:** Use as the primary API index when navigating AMC decoder/encoder implementation files next.

