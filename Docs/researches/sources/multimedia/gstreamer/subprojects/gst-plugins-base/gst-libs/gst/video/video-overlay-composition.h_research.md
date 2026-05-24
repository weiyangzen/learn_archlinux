# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-overlay-composition.h

Source group: `group-024785-757a54dbe733`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-overlay-composition.h`
- **Purpose:** Declares miniobject APIs for representing overlay rectangles and multi-rectangle overlay compositions, plus buffer meta for attaching overlays to frames.
- **Important symbols/config:** `GstVideoOverlayRectangle`, `GstVideoOverlayComposition`, `GstVideoOverlayCompositionMeta`; format flags (`PREMULTIPLIED_ALPHA`, `GLOBAL_ALPHA`); `GST_CAPS_FEATURE_META_GST_VIDEO_OVERLAY_COMPOSITION`; endian-dependent RGB macro.
- **Dependencies:** Core GStreamer miniobject/meta APIs, `gst/video/video.h`, `GstBuffer`, `GstVideoFrame`.
- **Integration role:** Shared contract for subtitle/graphics overlays across elements; supports either explicit blending (`gst_video_overlay_composition_blend`) or metadata transport on buffers.
- **Risks:** Refcount/writeability semantics are strict; callers must copy/make writable before mutation. Deprecated single-meta getter can hide multiple overlay metas if used.
- **Study notes:** Track ownership annotations (`transfer full/none`) and how raw/ARGB/AYUV pixel getters differ (scaled/unscaled variants).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-prelude.h`
- **Purpose:** Defines symbol visibility and deprecation-export macros for the gst-video library.
- **Important symbols/config:** `GST_VIDEO_API`, `GST_VIDEO_DEPRECATED`, `GST_VIDEO_DEPRECATED_FOR`.
- **Dependencies:** `gst/gst.h`, build-time `BUILDING_GST_VIDEO`, `GST_DISABLE_DEPRECATED`.
- **Integration role:** Included by most public gst-video headers to keep ABI/export behavior consistent.
- **Risks:** Misconfigured build flags can produce wrong import/export decoration or deprecation handling.
- **Study notes:** This is infrastructure-only; no runtime logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-resampler.c`
- **Purpose:** Implements tap generation for 1D resampling kernels (nearest/linear/cubic/sinc/lanczos).
- **Important symbols/config:** `gst_video_resampler_init/clear`; `ResamplerParams`; option defaults (`cubic-b/c`, `envelope`, `sharpness`, `sharpen`, `max-taps`); tap calculators (`get_*_tap`).
- **Dependencies:** `video-resampler.h`, `GstStructure` option retrieval, GLib allocation/math, optional GST debug category.
- **Integration role:** Produces normalized coefficient tables (`offset`, `phase`, `n_taps`, `taps`) consumed by scaler code.
- **Risks:** Option ranges documented in header are not enforced here; invalid options can degrade quality. Weight normalization assumes nonzero sum. Boundary folding logic is subtle and error-prone if modified.
- **Study notes:** Key flow is method selection -> auto tap count -> phase/tap table build -> edge correction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-resampler.h`
- **Purpose:** Public API/struct definitions for the resampler state and configuration.
- **Important symbols/config:** `GstVideoResamplerMethod`, `GstVideoResamplerFlags`, option key macros (`GstVideoResampler.*`), `GstVideoResampler` struct fields.
- **Dependencies:** `gst/gst.h`, `video-prelude.h`.
- **Integration role:** Stable ABI used by scaler and potentially plugins that need low-level coefficient access.
- **Risks:** Header docs say default `max-taps` 16, while `.c` default macro is 128; potential doc/implementation mismatch for users.
- **Study notes:** `n_phases` is explicit and validated in init (`n_phases == out_size` in current impl).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-scaler.c`
- **Purpose:** Implements horizontal/vertical/2D pixel scaling using resampler tables and ORC-accelerated kernels.
- **Important symbols/config:** `GstVideoScaler` internal caches, `gst_video_scaler_new/free/get_coeff/horizontal/vertical/2d`, interlaced handling, packed YUV combiner.
- **Dependencies:** `video-resampler`, `video-orc.h` ORC kernels (or memcpy fallback), `GstVideoFormat`.
- **Integration role:** Core execution engine turning resampler coefficients into actual pixel conversion across many formats and bit depths.
- **Risks:** Complex format dispatch and temp-buffer reuse can introduce subtle correctness bugs. LQ path (`#define LQ`) alters precision/quality tradeoffs. Interlaced + merged YUV path has delicate offset math.
- **Study notes:** Understand `get_functions()` first, then `make_s16_taps()`, then 2D fast-path branch selection (`s1 <= s2` heuristic).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-scaler.h`
- **Purpose:** Public scaler API for creating and applying 1D/2D scaling.
- **Important symbols/config:** `GstVideoScalerFlags` (`INTERLACED`), `GST_VIDEO_SCALER_OPT_DITHER_METHOD`, constructors and run functions.
- **Dependencies:** video format/color/resampler headers.
- **Integration role:** Main high-level scaling API used by video conversion/processing codepaths.
- **Risks:** API exposes opaque scaler; misuse of `dest_offset/width` bounds or wrong format can silently fall to warning/no-op behavior in impl.
- **Study notes:** `gst_video_scaler_get_coeff()` is useful for debugging/filter inspection.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-sei.c`
- **Purpose:** Implements metadata type for H.264/H.265 SEI User Data Unregistered and parser for MISP precision timestamp payloads.
- **Important symbols/config:** meta API/info registration; add/copy/free callbacks; `gst_video_sei_user_data_unregistered_parse_precision_time_stamp`.
- **Dependencies:** GStreamer meta/buffer APIs, constants from `video-sei.h`, `_GST_GET` bit extraction macro path via included headers.
- **Integration role:** Lets parsers/decoders attach opaque SEI blobs to buffers and downstream extract timestamp data.
- **Risks:** `gst_buffer_add_*` copies from `data` without NULL guard when `size > 0`; caller must provide valid pointer. Parser assumes specific emulation-prevention byte layout.
- **Study notes:** UUID gate is strict to three known MISP UUIDs; unknown UUIDs are intentionally rejected.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-sei.h`
- **Purpose:** Declares SEI unregistered meta struct/API and known UUID constants.
- **Important symbols/config:** `H264_MISP_MICROSECTIME`, `H265_MISP_MICROSECONDS`, `H265_MISP_NANOSECONDS`; `GstVideoSEIUserDataUnregisteredMeta`; add/get/parse APIs.
- **Dependencies:** `gst/video/video.h` for `GST_VIDEO_API` and tags.
- **Integration role:** Public contract for attaching and consuming SEI user-data metadata.
- **Risks:** Getter macro returns first meta only; multiple metas require iteration patterns if needed.
- **Study notes:** Data payload is intentionally unparsed except helper parser for precision timestamp.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-tile.c`
- **Purpose:** Computes tile-memory index for indexed tiling modes.
- **Important symbols/config:** `gst_video_tile_get_index`; logic for `GST_VIDEO_TILE_MODE_ZFLIPZ_2X2` and `LINEAR`.
- **Dependencies:** `video-tile.h`, rounding macros from GLib/GStreamer.
- **Integration role:** Utility for mapping logical tile coordinates to linear storage offsets.
- **Risks:** ZFLIPZ mapping is nontrivial; off-by-one regressions likely if touched. Guard requires indexed modes.
- **Study notes:** Embedded derivation comment is key reference for understanding formula branches.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-tile.h`
- **Purpose:** Defines tiling enums/macros and tile descriptor struct.
- **Important symbols/config:** `GstVideoTileMode`, type/mode encoding macros, stride encoding macros (`MAKE_STRIDE`, `X_TILES`, `Y_TILES`), `GstVideoTileInfo`.
- **Dependencies:** `video-prelude.h`.
- **Integration role:** Shared representation for tiled video formats across API layers.
- **Risks:** Encoded stride packs tile counts into 32-bit field; misuse as byte stride in old code can cause confusion.
- **Study notes:** `LINEAR_SUBSAMPLED` is documented but not enumerated in this snippet, indicating broader context elsewhere.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video.c`
- **Purpose:** Implements general video utility functions (DAR, framerate guess, aspect ratio check, alignment reset, orientation tag parse).
- **Important symbols/config:** `gst_video_calculate_display_ratio`, `gst_video_guess_framerate`, `gst_video_is_common_aspect_ratio`, `gst_video_alignment_reset`, `gst_video_orientation_from_tag`.
- **Dependencies:** `video.h`, `gstvideometa.h`, Gst utility fraction/math/tag APIs.
- **Integration role:** Common helpers used broadly by elements/apps for metadata and sizing logic.
- **Risks:** `gst_video_is_common_aspect_ratio` ignores multiply overflow return value and compares only reduced exact fractions; non-reduced/overflow cases may misclassify.
- **Study notes:** Framerate guessing prioritizes known denominators `{1,2,3,4,1001}` with tolerance and NTSC-specific rounding.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video.h`
- **Purpose:** Umbrella public header for gst-video core types, helper APIs, and many submodule includes.
- **Important symbols/config:** `GstVideoAlignment`, `GstVideoRectangle`, `GstVideoOrientationMethod`, metadata tag strings, conversion/orientation helper prototypes.
- **Dependencies:** Pulls in most gst-video subsystem headers (format/frame/converter/scaler/meta/overlay/sei/etc.).
- **Integration role:** Primary include for consumers needing broad video API surface.
- **Risks:** Heavy include fan-out increases compile coupling; API changes here are high impact.
- **Study notes:** Orientation enum here is reused by both legacy orientation interface and newer video-direction property interface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videodirection.c`
- **Purpose:** Defines `GstVideoDirection` interface and installs a standard `video-direction` enum property.
- **Important symbols/config:** `G_DEFINE_INTERFACE`, default property with `GST_TYPE_VIDEO_ORIENTATION_METHOD`, default `IDENTITY`.
- **Dependencies:** `video.h` (for orientation enum type), GObject interface/property system.
- **Integration role:** Normalizes rotation/flip control via a single controllable property on implementing elements.
- **Risks:** Interface only standardizes property, not behavior guarantees; implementations can differ in capability.
- **Study notes:** Marked controllable/construct/readwrite, so it can be set dynamically and at construction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videodirection.h`
- **Purpose:** Declares `GstVideoDirection` interface type/macros.
- **Important symbols/config:** type-check macros and `gst_video_direction_get_type`.
- **Dependencies:** `video-prelude.h`, GObject.
- **Integration role:** Minimal ABI surface enabling elements/apps to detect/use direction-capable components.
- **Risks:** No vfuncs in interface struct; usage relies on generic GObject property operations.
- **Study notes:** Pairs conceptually with `GstVideoOrientationMethod` enum rather than legacy orientation vfunc API.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videoorientation.c`
- **Purpose:** Implements legacy `GstVideoOrientation` interface wrappers for flip/center get/set operations.
- **Important symbols/config:** `G_DEFINE_INTERFACE`; wrapper functions delegate to interface vfuncs if present.
- **Dependencies:** `videoorientation.h`, GObject interface dispatch.
- **Integration role:** Backward-compatible API for elements exposing discrete flip/center controls.
- **Risks:** Capability discovery is implicit (`FALSE` if vfunc missing); callers must handle unsupported operations cleanly.
- **Study notes:** Default init sets all vfunc pointers to NULL, emphasizing optional support per element.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videoorientation.h`
- **Purpose:** Declares legacy orientation interface and vfunc contract.
- **Important symbols/config:** `GstVideoOrientationInterface` vfuncs for h/v flip and h/v center get/set; wrapper prototypes.
- **Dependencies:** `video-prelude.h`, GObject.
- **Integration role:** Formal contract for older orientation-capable elements.
- **Risks:** API comments note historical awkwardness and lack of explicit supported-flags query.
- **Study notes:** Prefer newer `GstVideoDirection` where available for unified direction property semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videooverlay.c`
- **Purpose:** Implements `GstVideoOverlay` interface type, wrapper calls, and helper bus/property utilities for window-handle integration.
- **Important symbols/config:** window-handle lifecycle helpers (`set/got/prepare`), expose/event handling, render-rectangle API, message checker, property installation/parsing helper.
- **Dependencies:** `videooverlay.h`, GStreamer bus/message/structure APIs, GObject property/value-array APIs.
- **Integration role:** Core app-sink interaction layer for embedding video sinks into native windows/toolkits.
- **Risks:** Correct thread context is critical for `prepare-window-handle` handling (streaming thread). Property helper expects exact 4-int array; malformed values trigger critical log.
- **Study notes:** Strongly coupled with documented application patterns (sync bus handler, early window handle setup).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/videooverlay.h`
- **Purpose:** Declares `GstVideoOverlay` interface, vfuncs, wrapper APIs, and helper functions for messages/properties.
- **Important symbols/config:** interface vfuncs (`expose`, `handle_events`, `set_render_rectangle`, `set_window_handle`); helper APIs for bus messages and property integration.
- **Dependencies:** `gstvideosink.h`, GObject/GStreamer core.
- **Integration role:** Public API used by apps, bins (e.g. playbin proxies), and sinks for window-system embedding.
- **Risks:** Platform handle type is opaque `guintptr`; incorrect lifetime/type handling in apps can break rendering.
- **Study notes:** This API is interface-oriented: wrappers are no-ops if implementation vfuncs are absent.

