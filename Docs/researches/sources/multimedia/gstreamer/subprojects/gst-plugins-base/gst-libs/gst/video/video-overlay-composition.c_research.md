# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-overlay-composition.c

Source group: `group-024784-f19b9a6647eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-info-dma.c`
- **Purpose:** Implements `GstVideoInfoDmaDrm` lifecycle, DMA-DRM caps parsing/serialization, and mapping between `GstVideoFormat` and `(drm_fourcc, modifier)` pairs.
- **Important symbols/config:** `gst_video_is_dma_drm_caps()`, `gst_video_info_dma_drm_to_caps()/from_caps()`, `gst_video_info_dma_drm_from_video_info()/to_video_info()`, `gst_video_dma_drm_fourcc_{from,to}_string()`, `format_map[]` (core format/modifier lookup table), `GST_CAPS_FEATURE_MEMORY_DMABUF`, `"format"="DMA_DRM"`, `"drm-format"`.
- **Dependencies:** `video-info.h`, `video-format.h`, `ext/drm_fourcc.h`, DMABuf caps features from `gstdmabuf.h`.
- **Integration role:** Bridge between generic `GstVideoInfo` and DRM-specific DMABuf negotiation; used in caps negotiation and format conversion where tiling/modifier-aware hardware paths exist.
- **Risks:** `gst_video_dma_drm_format_from_gst_format()` writes `*modifier` on failure without null-check (despite optional API contract), potential null dereference; parsing rejects explicit linear modifier in string form (can surprise callers); `format_map[]` completeness is critical for negotiation success.
- **Study notes:** Linear modifier often maps back to concrete `GstVideoFormat`; non-linear modifiers typically force `GST_VIDEO_FORMAT_DMA_DRM` in `GstVideoInfo` path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-info-dma.h`
- **Purpose:** Public API declaration for DMA-DRM video info helpers and caps macro.
- **Important symbols/config:** `GstVideoInfoDmaDrm` struct (`vinfo + drm_fourcc + drm_modifier`), `GST_VIDEO_DMA_DRM_CAPS_MAKE`, conversion/parsing APIs, fourcc/modifier conversion APIs.
- **Dependencies:** `gst/video/video-info.h`.
- **Integration role:** Stable ABI surface used by elements negotiating DMABuf/DRM formats.
- **Risks:** API consumers must honor “fixed caps” expectations and valid modifier requirements, otherwise parse/conversion calls fail.
- **Study notes:** Reserved padding fields indicate ABI forward-compat expectations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-info.c`
- **Purpose:** Core implementation of `GstVideoInfo` initialization, caps conversion, layout calculation (stride/offset/size), alignment, and format/time/byte conversions.
- **Important symbols/config:** `gst_video_info_from_caps()`, `gst_video_info_to_caps()`, `fill_planes()`, `gst_video_info_set_format()`, `gst_video_info_align_full()`, interlace/field-order converters, default colorimetry/chroma-site logic.
- **Dependencies:** `video-info.h`, `video-tile.h`, `video-format` metadata/macros, multiview helpers.
- **Integration role:** Canonical raw video metadata engine used across mapping, caps negotiation, allocators, and converters.
- **Risks:** `fill_planes()` is a large switch with high maintenance burden; new formats must be correctly added or frame size/stride become wrong; some formats (`ENCODED`, `DMA_DRM`) leave size semantics minimal, which can break callers expecting `size > 0`; alignment/overflow math is sensitive.
- **Study notes:** Interlace alternate mode affects field-height math; caps parsing enforces fixed caps and validates interlaced feature coupling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-info.h`
- **Purpose:** Public definitions for `GstVideoInfo`, interlace/multiview/flags enums, and extensive accessor macros.
- **Important symbols/config:** `GstVideoInfo` fields + ABI-preserving union, `GST_CAPS_FEATURE_FORMAT_INTERLACED`, plane/component macros, `GST_VIDEO_INFO_FIELD_HEIGHT`, multiview/field-order enums.
- **Dependencies:** `gst/gst.h`, `video-format.h`, `video-color.h`, enumtypes.
- **Integration role:** Central contract for all raw-video metadata manipulation in plugins and core helpers.
- **Risks:** Direct struct field assumptions can break ABI expectations; macros encode critical behavior (field-rate/field-height) that downstream must understand.
- **Study notes:** Header documents semantic rules (alternate interlace, multiview flags) that are enforced in `video-info.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-multiview.c`
- **Purpose:** Implements multiview mode string mapping, caps-mode helper lists, and `GstVideoInfo` mode transformations.
- **Important symbols/config:** `gst_video_multiview_mode_to_caps_string()/from_caps_string()`, `gst_video_multiview_get_*_modes()`, `gst_video_multiview_video_info_change_mode()`, `gst_video_multiview_guess_half_aspect()`.
- **Dependencies:** `video.h` (multiview enums/info helpers), `gst_flagset_register`.
- **Integration role:** Used during multiview caps negotiation and conversion between packed and separated representations.
- **Risks:** Half-aspect guessing is heuristic (DAR threshold logic) and may misclassify edge cases; in-place mutation of `GstVideoInfo` requires careful caller ownership/expectations.
- **Study notes:** Conversion normalizes through `SEPARATED` mode, then repacks to target mode.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-multiview.h`
- **Purpose:** Public API for multiview caps-string conversion, mode lists, and `GstVideoInfo` mode changes.
- **Important symbols/config:** `GST_TYPE_VIDEO_MULTIVIEW_FLAGSET`, getters for mono/unpacked/doubled mode lists, half-aspect guess API.
- **Dependencies:** `gst/gst.h`, `video-prelude.h`.
- **Integration role:** Header contract for elements performing multiview negotiation/rewriting.
- **Risks:** Placeholder `#if 0` meta API indicates non-active planned surface area; consumers should not assume MVC meta support exists.
- **Study notes:** Designed for caps negotiation convenience via prebuilt `GValue` lists.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-orc-dist.h`
- **Purpose:** Auto-generated C declarations/types for ORC-compiled video kernels.
- **Important symbols/config:** ORC integer typedef portability block, `ORC_RESTRICT`, `ORC_INTERNAL`, large set of function prototypes (`video_orc_*`) for blend/pack/unpack/convert/resample/dither/chroma ops.
- **Dependencies:** `glib.h`, compiler integer/visibility features.
- **Integration role:** ABI-facing bridge so C code can call generated SIMD/scalar kernels.
- **Risks:** Auto-generated file should not be edited manually; signature drift between generated C and header can cause link/runtime issues.
- **Study notes:** Function naming reflects operation family and pixel format path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-orc.orc`
- **Purpose:** ORC DSL source for low-level pixel kernels used in format conversion, blending, scaling, resampling, and dithering.
- **Important symbols/config:** `.function` kernels (`video_orc_*`), `.flags 1d/2d`, typed params/temps, endian-specific variants, fixed-point math constants and rounding steps.
- **Dependencies:** ORC compiler/toolchain to generate C/runtime kernels.
- **Integration role:** Performance-critical backend feeding generated implementation and `video-orc-dist.h` declarations.
- **Risks:** Numeric precision/rounding behavior is format-path dependent; endian branches are easy to regress; some disabled/commented sections indicate historical ORC stability constraints.
- **Study notes:** This file is the authoritative algorithm source; generated outputs should be treated as derived artifacts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-overlay-composition.c`
- **Purpose:** Implements overlay composition/rectangle miniobjects, overlay metadata attach/transform, pixel extraction/conversion/scaling, alpha handling, and blending onto raw frames.
- **Important symbols/config:** `GstVideoOverlayCompositionMeta` init/free/transform, `gst_video_overlay_composition_*`, `gst_video_overlay_rectangle_*`, rectangle cache `scaled_rectangles`, global seqnum generator, global-alpha/pre(multiply) helpers.
- **Dependencies:** `video-overlay-composition.h`, `video-blend.h`, `gstvideometa.h`, `GstVideoFrame` mapping APIs, miniobject/meta infrastructure.
- **Integration role:** Unified subtitle/logo overlay path for both raw blending and metadata-carrying non-raw pipelines; supports matrix/scale metadata transforms.
- **Risks:** `gst_video_overlay_rectangle_apply_global_alpha()` can divide by zero when premultiplied alpha pixel has `alpha==0`; cache of converted/scaled rectangles can grow until rectangle destruction; several frame-map calls are not checked for failure; seqnum changes on global-alpha updates can mislead cache users (documented caveat).
- **Study notes:** API is optimized for reuse/caching but correctness depends on writable-object rules and careful alpha-flag handling across callers.

