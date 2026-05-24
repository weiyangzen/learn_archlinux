# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vmaf/gstvmafelement.h

Source group: `group-024344-e11387f60e6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vmaf/gstvmafelement.c`

- **Purpose:** Implements the `vmaf` GStreamer element as a `GstVideoAggregator` with two sink pads (`ref_sink`, `dist_sink`) and one src pad that forwards reference frames while computing perceptual quality metrics via libvmaf.
- **Important symbols/configuration:**
  - Pad templates: `src_factory`, `ref_factory`, `dist_factory` with explicit raw YUV format caps.
  - Defaults: model `vmaf_v0.6.1`, pool method `MEAN`, subsample `1`, optional feature flags (`psnr`, `ssim`, `ms-ssim`), optional per-frame bus messaging.
  - Runtime enums exposed as GTypes: pool method, results format, log level.
  - Core lifecycle/helpers: `gst_vmaf_context_init/free/flush`, `gst_vmaf_model_init`, `gst_vmaf_model_collection_init`.
  - Scoring/reporting: `gst_vmaf_post_frame_score`, `gst_vmaf_post_pooled_score`, optional `vmaf_write_output`.
- **Dependencies:** GStreamer core/video/aggregator APIs; libvmaf context/model/feature APIs (`vmaf_init`, `vmaf_read_pictures`, `vmaf_score_*`, `vmaf_use_feature`, `vmaf_write_output`).
- **Integration role:** Main functional unit of the plugin; wires into aggregator virtual methods (`aggregate_frames`, `create_output_buffer`, `sink_event`, `flush`, `start`, `stop`) and emits `VMAF` element messages for downstream/monitoring.
- **Risks / sharp edges:**
  - `gst_vmaf_fill_picture()` copies `width` bytes per row only; for 10-bit formats this may under-copy luma data (likely needs bytes-per-sample handling).
  - `ref_frame == NULL` path logs error but still continues into processing path; potential null dereference.
  - Pooled score posting occurs in EOS handling and in aggregator flush path; possible duplicate pooled messages/output writes depending on pipeline behavior.
  - `frame-message` forces libvmaf `n_threads = 0` in config (different behavior/perf than normal threaded path).
  - Subsample/frame-index logic is intentionally delayed (`scored_frame = frame_index - 2`) and non-obvious; easy area for off-by-one regressions.
- **Study notes:**
  - Validate exact libvmaf picture memory expectations for high bit depth.
  - Trace EOS/flush interactions in GStreamer aggregator state transitions.
  - Check how `conf-interval` mode changes model load path and message semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vmaf/gstvmafelement.h`

- **Purpose:** Declares `GstVmaf`/`GstVmafClass` and public type macros for the element.
- **Important symbols/configuration:**
  - Type macros: `GST_TYPE_VMAF`, cast/check helpers.
  - `GstVmaf` struct embeds `GstVideoAggregator` and stores:
    - pad refs (`ref_pad`, `dist_pad`)
    - all runtime config fields mirroring properties (model, pooling, feature toggles, threading, logging, output settings)
    - processing state (`flushed`, `initialized`, `processed_frames`, `pix_fmt`)
    - libvmaf handles (`VmafContext`, `VmafModel`, `VmafModelCollection`).
- **Dependencies:** GStreamer video aggregator headers and libvmaf public headers.
- **Integration role:** Contract between implementation and plugin registration; also defines instance memory layout used by GObject type system.
- **Risks / sharp edges:**
  - Tight compile-time coupling to libvmaf types in header increases ABI sensitivity.
  - State/config are mutable and lock-protected in `.c`; correctness depends on consistent lock discipline across all call paths.
- **Study notes:** Cross-check property definitions in `.c` against struct fields for one-to-one mapping and default initialization coverage.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vmaf/gstvmafplugin.c`

- **Purpose:** Plugin entrypoint and element registration wrapper.
- **Important symbols/configuration:**
  - `plugin_init()` registers element name `"vmaf"` with `GST_TYPE_VMAF`.
  - `GST_PLUGIN_DEFINE(...)` sets plugin metadata (description, license, package/origin, version).
- **Dependencies:** GStreamer plugin system and `gstvmafelement.h`.
- **Integration role:** Connects compiled shared object to GStreamer plugin discovery/registry.
- **Risks / sharp edges:** Minimal logic; primary failure mode is registration failure (returns `FALSE` from `plugin_init`).
- **Study notes:** Behavior is intentionally thin; most runtime behavior is entirely in `gstvmafelement.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vmaf/meson.build`

- **Purpose:** Build-system definition for compiling/installing the VMAF plugin.
- **Important symbols/configuration:**
  - Source/header lists and `plugin_sources` doc mapping.
  - Feature gating via Meson option `vmaf`; early `subdir_done()` when disabled/missing dependency.
  - Dependency resolution: `dependency('libvmaf', required: get_option('vmaf'), fallback: ...)`.
  - Builds `library('gstvmaf', ...)` with `-DGST_USE_UNSTABLE_API`, links `gstvideo_dep`, `gstbase_dep`, `gst_dep`, `libvmaf_dep`, installs plugin and generates pkg-config metadata.
- **Dependencies:** Meson options, GStreamer build variables, libvmaf pkg-config/subproject fallback.
- **Integration role:** Controls whether plugin is built and how it is linked/installed into GStreamer plugin dirs.
- **Risks / sharp edges:**
  - On MSVC Windows, fallback subproject is intentionally disabled (`[]`), so missing system libvmaf means plugin silently not built.
  - Uses unstable GStreamer API define; potential breakage across GStreamer internals/API changes.
- **Study notes:** Confirm CI matrices include both `vmaf=disabled` and `vmaf=enabled` with real libvmaf presence to catch packaging/config drift.

