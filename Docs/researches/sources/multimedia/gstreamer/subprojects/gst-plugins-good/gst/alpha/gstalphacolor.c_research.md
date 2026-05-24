# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/gstalphacolor.c

Source group: `group-024965-9ce1d3112a94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/gstalpha.c`

- **Purpose**
  - Implements GStreamer `alpha` element (`GstVideoFilter`) to add/modify alpha channel.
  - Supports constant alpha (`ALPHA_METHOD_SET`) and chroma keying (`GREEN`, `BLUE`, `CUSTOM`).

- **Important symbols/configuration**
  - Type/registration: `G_DEFINE_TYPE(GstAlpha, ...)`, `GST_ELEMENT_REGISTER_DEFINE(alpha, ...)`, `GST_PLUGIN_DEFINE(...)`.
  - Properties: `method`, `alpha`, `target-r/g/b`, `angle`, `noise-level`, `black-sensitivity`, `white-sensitivity`, `prefer-passthrough`.
  - Caps/templates:
    - Sink/src accept many raw formats (ARGB/BGRA/ABGR/RGBA, AYUV, packed/planar YUV, RGB/BGR variants).
    - `gst_alpha_alpha_caps` restricts alpha-bearing formats for output constraints.
  - Function-pointer dispatch: `alpha->process` chosen by `gst_alpha_set_process_function_full()` across input/output format pairs and method.
  - Chroma key math core: `chroma_keying_yuv()`.
  - Color conversion matrices for SDTV/HDTV YCbCr/RGB and YUV matrix transforms.

- **Dependencies**
  - GStreamer core/video/base-transform APIs.
  - GLib object/property/threading primitives (`GObject`, `GMutex`).
  - `libm` (`tan`, `sqrt`) for keying parameter derivation.

- **Integration role**
  - Negotiation path:
    - `transform_caps` loosens format fields, intersects with supported alpha formats, optionally advertises passthrough-friendly caps.
    - `set_info` sets matrix domain flags (`in_sdtv/out_sdtv`), passthrough mode, process function, and key params.
  - Runtime path:
    - `before_transform` syncs controllable properties to stream time.
    - `transform_frame` executes selected processing kernel under element lock.
  - Serves as general alpha/chroma-key stage in video pipelines, often before compositing/mixing.

- **Risks / caveats**
  - Large manual conversion matrix with many specialized pixel loops: high maintenance and regression surface.
  - Numeric sensitivity in keying (`angle`, `noise-level`, signed/offset U/V handling) can cause visual artifacts.
  - Locking around property updates and frame processing is explicit; comment indicates uncertainty about locking design (`FIXME`), suggesting potential contention/design debt.
  - `prefer-passthrough` correctness depends on exact format/colorimetry/method/alpha conditions; subtle caps renegotiation edge cases possible.

- **Study notes**
  - Start from `gst_alpha_set_process_function_full()` to understand supported conversions.
  - Then inspect `gst_alpha_init_params_full()` + `chroma_keying_yuv()` for keying behavior.
  - Validate SDTV/HDTV matrix paths separately; colorimetry conversion is intertwined with alpha logic.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/gstalpha.h`

- **Purpose**
  - Public/private declaration surface for `GstAlpha` type and method enum.

- **Important symbols/configuration**
  - `G_DECLARE_FINAL_TYPE(GstAlpha, ...)`.
  - `GstAlphaMethod` enum (`SET`, `GREEN`, `BLUE`, `CUSTOM`).
  - `struct _GstAlpha` stores:
    - negotiation state (`in_sdtv`, `out_sdtv`),
    - user properties,
    - processing callback (`process`),
    - precomputed chroma-key parameters (`cb`, `cr`, `kg`, angle-derived factors, `noise_level2`),
    - mutex (`lock`).

- **Dependencies**
  - `gst/gst.h`, `gst/video/video.h`, `gst/video/gstvideofilter.h`.

- **Integration role**
  - Defines the per-instance state consumed by `gstalpha.c` for property handling, negotiation, and frame kernels.
  - Declares plugin registration symbol via `GST_ELEMENT_REGISTER_DECLARE(alpha)`.

- **Risks / caveats**
  - Struct holds both mutable runtime state and derived parameters; thread-safety depends on disciplined lock usage in C file.
  - Function-pointer based execution means invalid setup yields runtime negotiation errors if not guarded.

- **Study notes**
  - Use as field map while reading `gstalpha.c`; nearly every property maps directly to computation or dispatch conditions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/gstalphacolor.c`

- **Purpose**
  - Implements `alphacolor` element: in-place conversion among `{RGBA, BGRA, ARGB, ABGR, AYUV}` while preserving alpha semantics.

- **Important symbols/configuration**
  - Type/plugin setup: `G_DEFINE_TYPE(GstAlphaColor, ...)`, `GST_PLUGIN_DEFINE(...)`.
  - In-place mode: `gst_base_transform_set_in_place(..., TRUE)`.
  - Caps transform: removes restrictive fields (`format`, `colorimetry`, `chroma-site`) before intersection with peer template.
  - Dispatch model:
    - `alpha->process` for transformation routine.
    - `alpha->matrix` for selected color conversion matrix when needed.
  - Macro-generated kernels: `DEFINE_ARGB_AYUV_FUNCTIONS(...)` expands ARGB-family<->AYUV converters.
  - Additional channel-reorder kernels for packed alpha/RGB variants.

- **Dependencies**
  - GStreamer video filter APIs and frame accessors.
  - Shared-style fixed-point matrix conversions (same matrix constants family as `gstalpha.c`).

- **Integration role**
  - Lightweight converter stage where alpha must be preserved exactly during RGB<->AYUV transitions.
  - `set_info` enforces width/height equality and picks exact converter/matrix path.
  - Enables passthrough when format and colorimetry already match.

- **Risks / caveats**
  - In-place mutation is efficient but unforgiving; incorrect format assumptions corrupt frame data quickly.
  - Many per-format branch combinations; unsupported pairs fail negotiation (`no_process`).
  - Colorimetry matrix selection (BT601 vs non-BT601 path) affects output fidelity.

- **Study notes**
  - Read `gst_alpha_color_set_info()` first; it is the routing table for all behavior.
  - Macro-expanded functions are straightforward per-pixel loops; verify byte-order mapping carefully.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/gstalphacolor.h`

- **Purpose**
  - Declares `GstAlphaColor` final type and minimal instance state.

- **Important symbols/configuration**
  - `G_DECLARE_FINAL_TYPE(GstAlphaColor, ...)`.
  - Instance fields:
    - `process` callback: `void (*process)(GstVideoFrame *, const gint *matrix)`.
    - `matrix` pointer for active conversion coefficients.

- **Dependencies**
  - GStreamer video/filter headers.

- **Integration role**
  - Thin state carrier for `gstalphacolor.c` dispatch; no extra property system.

- **Risks / caveats**
  - Correctness depends entirely on `set_info` populating `process/matrix` consistently before frame processing.

- **Study notes**
  - Use with `gstalphacolor.c` to track lifecycle: negotiation sets callbacks, transform executes them.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/alpha/meson.build`

- **Purpose**
  - Build wiring for two separate plugins/libraries: `gstalpha` and `gstalphacolor`.

- **Important symbols/configuration**
  - Source/header lists for both elements.
  - `plugin_sources` doc metadata entries for both plugin names (`alphacolor`, `alpha`).
  - Feature gate: `if get_option('alpha').disabled() subdir_done()`.
  - Library targets:
    - `gstalpha` depends on `gstvideo_dep`, `gst_dep`, `libm`.
    - `gstalphacolor` depends on `gstvideo_dep`, `gst_dep`.
  - Both installed to `plugins_install_dir`.

- **Dependencies**
  - Meson options/environment and shared `gst_plugins_good_args`, `configinc`.

- **Integration role**
  - Controls whether alpha-related plugins are built/installed and exposes docs source mapping.

- **Risks / caveats**
  - Option-gated build means runtime availability depends on Meson feature config.
  - `gstalpha`’s math dependency (`libm`) is explicit; missing linkage would break build on stricter toolchains.

- **Study notes**
  - For packaging/debugging plugin presence, check this option gate first (`alpha` Meson option).

