# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvertscaleplugin.c

Source group: `group-024815-a7232af5ccb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/README`
- **Purpose:** Minimal manual test note for stride/width edge cases in `videoconvertscale`.
- **Important symbols/config:** Four `gst-launch` pipelines vary output width (`328/324/322/321`) from `UYVY` input to exercise non-aligned line strides.
- **Dependencies:** Requires `gst-launch`, `videotestsrc`, `videoconvertscale`, and `xvimagesink`.
- **Integration role:** Acts as a developer sanity-check recipe rather than formal test infrastructure.
- **Risks:** Uses `gst-launch` (not `gst-launch-1.0`) and `xvimagesink`, so portability/document freshness may be limited.
- **Study notes:** Good quick repro set when investigating pitch/stride artifacts (especially odd widths like `321`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvert.c`
- **Purpose:** Implements `videoconvert` as a specialized subclass of `GstVideoConvertScale`.
- **Important symbols/config:**  
  - `G_DEFINE_TYPE (GstVideoConvert, ..., GST_TYPE_VIDEO_CONVERT_SCALE)`  
  - `GST_ELEMENT_REGISTER_DEFINE (videoconvert, ...)`
  - Class flags: `converts = TRUE`, `scales = FALSE`.
- **Dependencies:** Depends on `gstvideoconvertscale` base class and GStreamer element/type system.
- **Integration role:** Provides colorspace conversion-only behavior while reusing shared convert/scale engine.
- **Risks:** Functional behavior is almost entirely inherited; regressions in base class affect this element directly.
- **Study notes:** This file is primarily registration/metadata plus mode selection via class booleans.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvert.h`
- **Purpose:** Public type declaration for `GstVideoConvert`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GstVideoConvertScale)` and `GST_ELEMENT_REGISTER_DECLARE (videoconvert)`.
- **Dependencies:** Includes `gstvideoconvertscale.h`; inherits from `GstVideoConvertScale`.
- **Integration role:** Exposes the final type used by plugin registration and external code.
- **Risks:** Very thin wrapper; ABI/layout tied to parent type stability.
- **Study notes:** Confirms `videoconvert` is a final leaf element, not intended for further subclassing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvertscale.c`
- **Purpose:** Core implementation of combined video colorspace conversion + scaling (`videoconvertscale`).
- **Important symbols/config:**
  - Registers `videoconvertscale` (`GST_RANK_SECONDARY`) and defines private state (method, dithering, alpha/chroma/matrix/gamma/primaries modes, threads, converter config, task pool, borders).
  - Pad caps: broad raw video format support (`GST_VIDEO_FORMATS_ALL` + `ANY` features variant).
  - Property surface includes `method`, `add-borders`, `sharpness`, `sharpen`, `dither`, `n-threads`, `alpha-mode/value`, `chroma/matrix/gamma/primaries-mode`, and `converter-config` (takes precedence; since 1.24).
  - Negotiation/fixation pipeline:
    - `transform_caps`: widens size/PAR ranges and strips format/colorimetry/chroma-site when conversion is supported.
    - `fixate_format`: scores candidate output formats with explicit loss weights.
    - `fixate_size`: extensive DAR/PAR-preserving dimension fixation with overflow guards.
  - Runtime path:
    - `set_info`: computes borders, passthrough conditions, builds `GstVideoConverter` options.
    - `transform_frame`: runs converter; rebuilds converter if `converter-config` changed.
  - Metadata/events:
    - Rejects passthrough of crop meta.
    - Transforms size-sensitive metadata via matrix/scale transforms.
    - Rescales navigation event coordinates when frame dimensions change.
  - Context integration: supports `GST_TASK_POOL_CONTEXT_TYPE`, including shared task pool thread-limit behavior.
- **Dependencies:** `gst/video/video.h`, `GstVideoFilter`/`GstBaseTransform`, `GstVideoConverter`, task-pool APIs, caps/meta negotiation APIs.
- **Integration role:** Shared engine used by `videoconvertscale` directly and by `videoconvert`/`videoscale` subclasses through class flags.
- **Risks:**
  - Negotiation complexity is high; DAR/PAR edge cases and feature-filtering decisions can cause subtle interop failures.
  - Fraction multiply fallback to doubles can introduce small precision drift.
  - Dynamic `converter-config` updates during streaming are concurrency-sensitive and rely on surrounding object/threading guarantees.
  - Unsupported caps features are intentionally rejected for conversion widening, which may surprise zero-copy/exotic-memory pipelines.
- **Study notes:** Most behavior is here; if debugging output format selection, start with `score_value` + `fixate_*`; if runtime quality/perf issues, inspect option construction in `set_info`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvertscale.h`
- **Purpose:** Declares derivable base type `GstVideoConvertScale` and shared scale-method enum.
- **Important symbols/config:**
  - `G_DECLARE_DERIVABLE_TYPE (..., GstVideoFilter)`
  - Class fields `gboolean scales; gboolean converts;` (feature toggles for subclasses).
  - `GstVideoScaleMethod` enum (nearest, bilinear, 4-tap, lanczos, cubic variants, etc.).
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `gst/video/gstvideofilter.h`.
- **Integration role:** Contract layer enabling `videoscale` and `videoconvert` to specialize one implementation.
- **Risks:** Class booleans are behavior-critical; wrong defaults in subclasses can silently alter negotiation behavior.
- **Study notes:** This header explains the architectural split: one engine, three element personalities.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoconvertscaleplugin.c`
- **Purpose:** Plugin entrypoint for the `videoconvertscale` module.
- **Important symbols/config:** `plugin_init()` registers `videoscale`, `videoconvert`, `videoconvertscale`; `GST_PLUGIN_DEFINE(...)` metadata describes plugin purpose.
- **Dependencies:** Includes `gstvideoscale.h` and `gstvideoconvert.h` (and transitively the combined element).
- **Integration role:** Bundles three related elements into one loadable plugin.
- **Risks:** Init fails hard if any element registration fails; plugin availability is all-or-nothing.
- **Study notes:** Good place to verify element names and plugin identity for runtime discovery issues.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoscale.c`
- **Purpose:** Implements `videoscale` as scaling-focused subclass of `GstVideoConvertScale`.
- **Important symbols/config:**
  - `G_DEFINE_TYPE (..., GST_TYPE_VIDEO_CONVERT_SCALE)` and `GST_ELEMENT_REGISTER_DEFINE (videoscale, ...)`.
  - Adds legacy/compat property `gamma-decode` mapped to base `gamma-mode` (`REMAP` vs `NONE`).
  - Class flags: `converts = FALSE`, `scales = TRUE`.
- **Dependencies:** Base convertscale class + GObject property system.
- **Integration role:** Exposes scale-only element while reusing core convert/scale negotiation and execution code.
- **Risks:** `gamma-decode` is a shim over another property; external users may misunderstand precedence/interactions with direct `gamma-mode` usage.
- **Study notes:** Similar to `gstvideoconvert.c`: thin mode adapter with one compatibility property.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/gstvideoscale.h`
- **Purpose:** Public type declaration for `GstVideoScale`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE (..., GstVideoConvertScale)` and `GST_ELEMENT_REGISTER_DECLARE (videoscale)`.
- **Dependencies:** Includes `gstvideoconvertscale.h`.
- **Integration role:** Exposes final `videoscale` element type for registration/usage.
- **Risks:** Minimal; tightly coupled to parent ABI.
- **Study notes:** Confirms `videoscale` is also a final leaf type.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/videoconvertscale/meson.build`
- **Purpose:** Build definition for the `gstvideoconvertscale` plugin library.
- **Important symbols/config:**
  - Source list: `gstvideoconvert.c`, `gstvideoconvertscale.c`, `gstvideoconvertscaleplugin.c`, `gstvideoscale.c`.
  - Header/doc source aggregation feeds `plugin_sources['videoconvertscale']` (for docs/introspection tooling).
  - Feature gate: `if get_option('videoconvertscale').disabled() subdir_done()`.
  - Library target `gstvideoconvertscale` installed to `plugins_install_dir`.
- **Dependencies:** Links against `video_dep`, `gst_dep`, `gst_base_dep`; uses shared plugin build args/includes.
- **Integration role:** Wires compilation, install, and plugin inclusion in overall `gst-plugins-base`.
- **Risks:** Optional build flag can remove all three elements at packaging time; downstream expectations must match Meson options.
- **Study notes:** This file is the authoritative source for what compiles into the plugin and when it is excluded.

