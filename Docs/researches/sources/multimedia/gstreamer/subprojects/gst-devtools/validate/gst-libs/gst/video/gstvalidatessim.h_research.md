# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/gstvalidatessim.h

Source group: `group-023764-eb1de649ca49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/gssim.c`
- **Purpose:** Core SSIM engine (`Gssim`) that computes per-pixel SSIM map plus aggregate `mean/lowest/highest` between two grayscale image buffers.
- **Important symbols/configuration:**
  - `GssimPrivate`: runtime state (`width`, `height`, `windowsize=11`, `windowtype=1` gaussian, `sigma=1.5`, cached windows/weights, `orgmu`).
  - `SSimWindowCache`: per-pixel cached window bounds and normalization sum (`element_summ`) to avoid recomputing neighborhood geometry.
  - `gssim_regenerate_windows()`: builds convolution weights + edge-aware window cache; sets SSIM constants `const1/const2`.
  - `gssim_calculate_mu()`: precomputes local mean for original frame (`orgmu`).
  - `gssim_compare()`: computes local means/variances/covariance and SSIM formula; optional output visualization buffer (`127 + ssim*128`).
  - `gssim_configure()`: reconfigures dimensions and invalidates caches.
- **Dependencies:** GLib/GObject, GStreamer object base type, `math.h` (`sqrt`, `exp`).
- **Integration role:** Low-level numeric backend used by `GstValidateSsim` for frame/file comparisons.
- **Risks:**
  - Constants assume 8-bit luma (`255`) as noted by in-code FIXME; non-8-bit inputs would be mis-scaled.
  - Border normalization logic is subtle; correctness depends on cached `element_summ` matching sampled weights.
  - Some fields in `GssimPrivate` (`converter`, `in_info`, `out_info`) appear unused in this file, suggesting stale/dead state.
  - Minor inefficiency: gaussian path recomputes `mu_o` then overwrites with cached `orgmu`.
- **Study notes:** Read with SSIM equation in hand; verify cache math (`weight_offset + ix`) and edge-window sums first, since that drives correctness/performance.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/gssim.h`
- **Purpose:** Public API/type declarations for `Gssim`.
- **Important symbols/configuration:**
  - GObject/GstObject type macros: `GSSIM_TYPE`, `GSSIM()`, etc.
  - API surface is intentionally small: `gssim_new()`, `gssim_configure()`, `gssim_compare()`.
- **Dependencies:** GLib, GObject, GStreamer core/video headers.
- **Integration role:** Contract used by higher-level validator (`gstvalidatessim.c`).
- **Risks:** API uses raw `guint8*` pointers with no explicit stride/format metadata; caller must guarantee packed grayscale layout and matching dimensions.
- **Study notes:** Treat this as a narrow computational primitive, not a general image abstraction.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/gstvalidatessim.c`
- **Purpose:** High-level SSIM validator (`GstValidateSsim`) for comparing frames/files/directories, reporting failures, and optionally writing diagnostic diff images.
- **Important symbols/configuration:**
  - Private state: thresholds (`min_avg_similarity`, `min_lowest_similarity`), frame rate override (`fps_n/fps_d`), converter list, reference-frame cache.
  - Issue quarks: `SIMILARITY_ISSUE`, `SIMILARITY_ISSUE_WITH_PREVIOUS`, `GENERAL_INPUT_ERROR`, `WRONG_FORMAT`.
  - Conversion path:
    - `gst_validate_ssim_configure[_converter]()` normalizes inputs to `I420`.
    - `gst_validate_ssim_compare_frames()` maps/possibly converts both frames then calls `gssim_compare()`.
  - File path handling:
    - PNG via Cairo (`gst_validate_ssim_get_frame_from_png()`).
    - Raw buffers via filename-derived format/size (`...get_frame_from_file()`).
  - Wildcard/theoretical refs:
    - Timestamp parse `GST_VALIDATE_SSIM_TIME_FORMAT`.
    - Cache and nearest-frame lookup (`_get_ref_frame_cache`, `_find_frame`, `_get_ref_file_path`).
  - Failure artifact writer: `gst_validate_ssim_save_out()` (combined ref/test/diff PNG when input is PNG).
- **Dependencies:** GStreamer core/video/validate, Cairo PNG, GIO file enumeration, GLib.
- **Integration role:** Bridge between filesystem/test assets and the numeric SSIM core; emits validate reports for automation/CI.
- **Risks:**
  - **Likely buffer unmap bug:** `gst_validate_ssim_compare_frames()` maps `converted_frame*.buffer` but unmaps `ref_frame->buffer` / `frame->buffer`; mismatched unmap when conversion occurred.
  - **Reference cache key mismatch:** `_get_ref_frame_cache()` lookup uses `ref_file` but insert uses `ref_dir`; this can defeat caching and force repeated directory scans.
  - Filename-driven raw parsing is brittle; malformed names silently shift into format/size errors.
  - Recursive retry with “next theoretical frame” can obscure root mismatch if timestamps or naming are inconsistent.
- **Study notes:** Follow call chain `compare_image_files -> compare_image_file -> compare_frames -> gssim_compare`; then audit cache/timestamp path separately.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/gstvalidatessim.h`
- **Purpose:** Public API/type declarations for validator object.
- **Important symbols/configuration:**
  - Type macros for `GstValidateSsim`.
  - Timestamp filename format macro: `GST_VALIDATE_SSIM_TIME_FORMAT` (`"u-%02u-%02u.%09u"`).
  - Public entry points: constructor with thresholds/fps, file comparison, frame comparison.
- **Dependencies:** GLib, GObject, GStreamer core/video, `gst/validate/validate.h`.
- **Integration role:** External interface consumed by image-check tooling and validate runner.
- **Risks:** Public API exposes many pointer out-params (`mean/lowest/highest/outbuf`) requiring careful caller-side initialization/lifetime management.
- **Study notes:** Header clarifies intended extension point: this is a reusable validator object, not just a CLI helper.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst-libs/gst/video/meson.build`
- **Purpose:** Build wiring for SSIM validate video library.
- **Important symbols/configuration:**
  - Optional dependency: `cairo-png` gated by Meson option `cairo`.
  - Builds static lib `gstvalidatevideo` from `gstvalidatessim.c` + `gssim.c`.
  - Exposes `validate_video_dep` only when Cairo dependency is found.
- **Dependencies:** `gst_dep`, `gst_video_dep`, `gst_pbutils_dep`, `cairo_dep`, `gio_dep`, `mathlib`.
- **Integration role:** Feature-gates SSIM image comparison on Cairo availability; downstream components consume `validate_video_dep`.
- **Risks:** If Cairo is unavailable or option disabled, this functionality is omitted at build time (possible surprise in CI/runtime capability).
- **Study notes:** Confirm Meson option defaults and distro packaging of `cairo-png` when diagnosing missing SSIM checker support.

