# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/iqa/meson.build

Source group: `group-024276-46167829acb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/iqa/iqa.c`

- **Purpose**
  - Implements the `iqa` GStreamer video analyzer element (subclass of `GstVideoAggregator`) for full-reference image quality comparison across multiple sink pads.
  - First available sink frame acts as reference; other sink frames are compared against it per aggregation cycle.
  - Emits per-frame bus messages (`GstMessage` with structure `"IQA"`) containing metric results and timestamp; outputs an RGBA heatmap for the worst (max DSSIM) compared pad.

- **Important symbols / configuration**
  - Pad templates:
    - Sink: request pads `sink_%u`, many raw formats (`AYUV`, `I420`, `NV12`, `RGB`, etc.).
    - Src: always-present RGBA only.
  - Properties:
    - `do-dssim` (`PROP_DO_SSIM`, only when built with DSSIM): enable DSSIM computation.
    - `dssim-error-threshold` (`PROP_SSIM_ERROR_THRESHOLD`): posts STREAM/FAILED error if exceeded; `< 0` disables threshold check.
    - `mode` flags (`PROP_MODE`): currently `strict` (`GST_IQA_MODE_STRICT`) for strict frame-count alignment behavior.
  - Core flow:
    - `gst_iqa_aggregate_frames()` loops sink pads, picks first prepared frame as reference, compares remaining via `compare_frames()`.
    - `do_dssim()` performs DSSIM compare, fills heatmap, updates per-pad metric structure.

- **Dependencies**
  - GStreamer core/base/video/aggregator APIs (`gstvideoaggregator`, `GstChildProxy`, `GstStructure`, element messaging).
  - Optional external `dssim` C library behind `#ifdef HAVE_DSSIM`.
  - Uses plugin registration macros (`GST_ELEMENT_REGISTER_DEFINE`, `GST_PLUGIN_DEFINE`).

- **Integration role**
  - Runtime QA/analysis element for pipelines that need objective frame-by-frame quality checks between streams (reference vs candidates).
  - Produces machine-readable bus metadata (`IQA` structure) suitable for test automation, monitoring, or regression checks.
  - As a video aggregator, naturally fits multi-input comparison topologies in GStreamer graphs.

- **Risks / caveats**
  - **Locking fragility:** `do_dssim()` unlocks/relocks object lock internally to post errors; safe intent is documented, but this pattern is subtle and easy to regress.
  - **Memory handling assumptions:** alloc/free across GLib (`g_malloc/g_free`) and libc (`free` for `map_meta.data`) relies on library ownership conventions being correct.
  - **Format assumption:** DSSIM path maps buffers as if 4-byte RGBA rows; correctness depends on upstream conversion behavior of `GstVideoAggregatorConvertPad`.
  - **Strict mode behavior:** missing aligned frame in any pad triggers hard element error, which may be too aggressive for lossy/live sources.
  - **Licensing warning:** explicit FIXME notes effective license should be AGPL3+, while plugin macro uses project license macro; potential compliance ambiguity.

- **Study notes**
  - Verify how prepared frames are converted to RGBA by `GstVideoAggregatorConvertPad` before DSSIM row-pointer construction.
  - Inspect bus message consumers in repo/tests to confirm expected `"IQA"`/`"dssim"` schema stability.
  - Check how `segment.position` is advanced and interpreted for timestamp semantics in aggregated output.
  - Review downstream handling when `GST_FLOW_ERROR` is returned after compare failure.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/iqa/iqa.h`

- **Purpose**
  - Declares the `GstIqa` type and class as a `GstVideoAggregator` subclass; provides public type macros and element registration declaration.

- **Important symbols / configuration**
  - Type macros: `GST_TYPE_IQA`, `GST_IQA()`, `GST_IS_IQA()`, class equivalents.
  - Struct fields in instance:
    - `do_dssim` (metric enable),
    - `ssim_threshold` (error cutoff),
    - `max_dssim` (tracks largest observed per cycle for heatmap selection),
    - `mode` (flags from `GstIqaMode` in `.c`).
  - Declares `gst_iqa_get_type()` and `GST_ELEMENT_REGISTER_DECLARE(iqa)`.

- **Dependencies**
  - Requires GStreamer core + video + video aggregator headers.
  - No DSSIM header dependency here; DSSIM-specific logic stays in `.c`.

- **Integration role**
  - ABI/API boundary for element type; used by plugin loader/registration and any in-tree users referencing the element type directly.

- **Risks / caveats**
  - `mode` stored as `gint`; flag type safety depends on property layer and callers.
  - Public struct fields (not fully private) can tighten ABI constraints if layout changes.

- **Study notes**
  - Confirm whether plugin intends this as fully opaque in practice; currently only “opaque” in docs, not in C layout.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/iqa/meson.build`

- **Purpose**
  - Build script for optional `gstiqa` plugin, with GPL gating and conditional DSSIM dependency resolution.

- **Important symbols / configuration**
  - `iqa_opt = get_option('iqa').require(gpl_allowed, ...)` enforces explicit GPL enablement when requested.
  - `dssim_dep = dependency('dssim', required: iqa_opt)`:
    - If plugin explicitly requested, DSSIM becomes required.
    - Otherwise plugin is silently skipped when DSSIM missing.
  - Library build guarded by `if dssim_dep.found()`; adds compile defs:
    - `-DGST_USE_UNSTABLE_API`
    - `-DHAVE_DSSIM`
    - plus supported warning suppression `-Wno-aggregate-return`.
  - Registers doc/plugin source mapping via `plugin_sources += { 'iqa': ... }`.

- **Dependencies**
  - Build-time: Meson options (`iqa`, `gpl`), compiler arg probing, `dssim`.
  - Link-time: `gstvideo_dep`, `gstbase_dep`, `gst_dep`, `dssim_dep`.

- **Integration role**
  - Controls whether IQA exists in final plugin set and ensures DSSIM-enabled codepath is compiled only when dependency is present.
  - Enforces policy boundary for (A)GPL-licensed plugin builds.

- **Risks / caveats**
  - Feature availability is compile-time binary: no DSSIM dep means no plugin, not degraded runtime mode.
  - License gating may surprise packagers if `-Dgpl=enabled` is omitted while `-Diqa=enabled` is set.

- **Study notes**
  - Check top-level Meson option defaults (`iqa`, `gpl`) to understand when this plugin is built by default in this repo.
  - Validate packaging/docs mention DSSIM prerequisite and GPL gating clearly.

