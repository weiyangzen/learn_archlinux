# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstvideocrop-private.h

Source group: `group-025027-4a1f1ed9b3f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstaspectratiocrop.c`

- **Purpose:** Implements `aspectratiocrop` as a `GstBin` wrapper around `videocrop`, auto-computing crop values to reach a target `aspect-ratio`.
- **Important symbols/config:**
  - `PROP_ASPECT_RATIO_CROP` (`gst_param_spec_fraction("aspect-ratio", ...)`).
  - `GstAspectRatioCrop` fields used here: `videocrop`, `sink`, `ar_num/ar_denom`, `renegotiation_caps`, `crop_lock`.
  - Caps reuse via `ASPECT_RATIO_CROP_CAPS` → `VIDEO_CROP_CAPS`.
- **Core behavior:**
  - On CAPS event, `gst_aspect_ratio_crop_set_caps()` computes crop and pushes caps to inner `videocrop` sink pad.
  - `gst_aspect_ratio_transform_structure()` computes top/bottom or left/right crop from width/height and pixel-aspect-ratio.
  - Custom src caps query transforms peer caps to predicted post-crop caps.
  - Property changes trigger deferred renegotiation via `renegotiation_caps`, applied in sink chain.
- **Dependencies:** GStreamer core/video APIs, `videocrop` element, shared private caps header.
- **Integration role:** Higher-level convenience element for AR-based cropping; delegates actual pixel manipulation to `videocrop`.
- **Risks/edge cases:**
  - Float equality check `requested_ar == incoming_ar` can be precision-sensitive.
  - Cropping failure falls back to zero-crop (safe but may hide mismatch).
  - Threading complexity (`crop_lock` + object lock + deferred caps) could be regression-prone.
- **Study notes:** Good example of composing an element (`GstBin` + ghost pads) instead of reimplementing frame transforms.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstaspectratiocrop.h`

- **Purpose:** Public type/ABI declaration for `GstAspectRatioCrop`.
- **Important symbols/config:**
  - Type macros (`GST_TYPE_ASPECT_RATIO_CROP`, cast/check helpers).
  - `GST_ELEMENT_REGISTER_DECLARE(aspectratiocrop)`.
  - Struct fields reveal architecture: embedded `videocrop`, ghost sink pad, AR fraction, renegotiation caps, mutex.
- **Dependencies:** `gstbin.h` and GObject type system.
- **Integration role:** Connects plugin registration and `.c` implementation; enables element discovery/instantiation.
- **Risks:** Exposed struct layout in header means ABI sensitivity to field changes.
- **Study notes:** Confirms `aspectratiocrop` is a bin-level orchestration element, not a `GstVideoFilter`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstvideocrop-private.h`

- **Purpose:** Shared internal caps/format definitions used by both `videocrop` and `aspectratiocrop`.
- **Important symbols/config:**
  - Format groups: `VIDEO_CROP_FORMATS_PACKED_SIMPLE`, `_PACKED_COMPLEX`, `_PLANAR`, `_SEMI_PLANAR`.
  - `VIDEO_CROP_CAPS` macro builds `GST_VIDEO_CAPS_MAKE(...)` + generic `video/x-raw(ANY)` width/height/framerate ranges.
- **Dependencies:** GStreamer video caps macros.
- **Integration role:** Prevents caps drift between wrapper (`aspectratiocrop`) and worker (`videocrop`).
- **Risks:** Manual format lists require maintenance when new formats are added.
- **Study notes:** Single-source-of-truth header is deliberate sync mechanism for two elements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstvideocrop.c`

- **Purpose:** Implements `videocrop` (`GstVideoFilter`) with per-side crop properties and format-specific frame copy logic.
- **Important symbols/config:**
  - Properties: `left/right/top/bottom` (support `-1` auto-crop, mutable in PLAYING, controllable).
  - Transform paths by `VideoCropPixelFormat`: packed simple, packed YVYU/YUY2/UYVY, v210, planar, semi-planar.
  - Negotiation and allocation hooks: `transform_caps`, `set_info`, `decide_allocation`, `propose_allocation`.
  - Metadata handling: crop meta + video meta in in-place path; `transform_meta` with size-tag-aware matrix transform.
- **Core behavior:**
  - Computes effective crop in `set_info` (including auto-crop resolution and bounds checks).
  - Chooses passthrough / in-place crop-meta / full copy based on crop values, downstream meta support, and raw caps.
  - Adjusts navigation event coordinates for cropped origin shift.
- **Dependencies:** `gstbase`, `gstvideo`, buffer meta APIs, caps features (`system-memory` check), shared private caps list.
- **Integration role:** Main low-level crop engine used directly by pipelines and indirectly by `aspectratiocrop`.
- **Risks/edge cases:**
  - Odd crop on chroma-subsampled formats intentionally not chroma-compensated (documented quality caveat).
  - Non-raw caps path depends on downstream crop-meta handling; otherwise errors out.
  - Many format branches: high regression surface when adding formats or changing plane math.
- **Study notes:** Strong reference for GStreamer negotiation/allocation/meta interplay, especially in-place transforms with crop metadata.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstvideocrop.h`

- **Purpose:** Public type definitions for `videocrop`.
- **Important symbols/config:**
  - Type macros and `GST_ELEMENT_REGISTER_DECLARE(videocrop)`.
  - `VideoCropPixelFormat` enum maps to transform implementations.
  - `GstVideoCrop` struct state: requested props, resolved crop, in/out infos, packing mode, raw-caps flag.
- **Dependencies:** `gst/video/gstvideofilter.h`.
- **Integration role:** ABI/API surface consumed by registration and implementation.
- **Risks:** Public struct layout ties ABI to internal state fields.
- **Study notes:** Distinguishes requested (`prop_*`) vs resolved (`crop_*`) crop values, important for negotiation logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/gstvideocropplugin.c`

- **Purpose:** Plugin entry point registering both `videocrop` and `aspectratiocrop`.
- **Important symbols/config:**
  - `plugin_init()` with `GST_ELEMENT_REGISTER(videocrop, plugin)` and `GST_ELEMENT_REGISTER(aspectratiocrop, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` metadata and plugin name `videocrop`.
- **Dependencies:** Both element headers and GStreamer plugin macros.
- **Integration role:** Binds both elements into one loadable plugin module.
- **Risks:**
  - `ret` starts `FALSE` and uses `|=`; returns success if either registration succeeds, potentially masking partial failure.
- **Study notes:** Registration logic is compact but worth auditing for intended all-or-nothing semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videocrop/meson.build`

- **Purpose:** Build script for the `gstvideocrop` plugin library and doc-source registration.
- **Important symbols/config:**
  - `videocrop_sources`: `gstvideocrop.c`, `gstaspectratiocrop.c`, `gstvideocropplugin.c`.
  - `videocrop_headers` includes private/public headers for doc/source aggregation.
  - Feature gate: `if get_option('videocrop').disabled() subdir_done()`.
  - Library target: `library('gstvideocrop', ...)` with deps `[gst_dep, gstbase_dep, gstvideo_dep]`.
- **Dependencies:** Meson options, shared plugin args/include dirs/install dirs from parent build.
- **Integration role:** Wires source set into gst-plugins-good plugin build/install flow and plugin metadata map.
- **Risks:** Option-disabled path silently excludes element; private header in doc source list may affect doc tooling expectations.
- **Study notes:** Confirms both elements ship as one plugin artifact (`gstvideocrop`).

