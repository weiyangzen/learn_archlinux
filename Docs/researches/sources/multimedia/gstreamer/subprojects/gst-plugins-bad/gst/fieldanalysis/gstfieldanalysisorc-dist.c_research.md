# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysisorc-dist.c

Source group: `group-024453-1b35f6ada171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysis.c`
- **Purpose:** Implements `fieldanalysis` GStreamer element: inspects luma-field relationships across adjacent frames to classify output as progressive, interlaced, or telecine/mixed, then sets buffer flags (`INTERLACED`, `TFF`, `ONEFIELD`, `RFF`) and possibly updates output caps interlace mode.
- **Important symbols/config:** Property-driven metric selection (`field-metric`, `frame-metric`, `comb-method`) via function pointers (`same_field`, `same_frame`, `block_score_for_row`). Threshold/config knobs: `noise_floor`, `field_thresh`, `frame_thresh`, `spatial_thresh`, `block_width/height`, `block_thresh`, `ignored_lines`. Caps restricted to `{YUY2, UYVY, Y42B, I420, YV12}`.
- **Core logic:** `gst_field_analysis_process_buffer()` is the decision engine. It computes 5 scores (`f,t,b,t_b,b_t`) and applies a large telecine/interlace state machine using prior frame `holding/drop/conclusion` state to decide how to emit/decorate the previous buffer.
- **Dependencies:** GStreamer core/video APIs (`GstElement`, pads, events, caps, `GstVideoFrame`), and ORC kernels declared in `gstfieldanalysisorc.h` for inner-loop metric math.
- **Integration role:** Sits as an analyzing filter in a pipeline before deinterlace/post-processing; rewrites stream metadata/caps so downstream elements can choose blend/deinterlace behavior correctly.
- **Risks/bugs visible in code:**  
  - `block_score_for_row_*()` frees `filter->comb_mask` and `filter->block_scores` via local aliases, leaving dangling pointers in `filter`; later reuse/realloc/reset paths can trigger UAF/double-free behavior.  
  - `PROP_BLOCK_HEIGHT` allows `0`; `opposite_parity_windowed_comb()` loops with `j += block_height`, so zero can cause non-terminating loop.  
  - Mixed signed/unsigned arithmetic in comb loop bound (`height - ignored_lines - block_height`) can underflow when thresholds exceed frame height, risking out-of-bounds line offsets.
- **Study notes:** Focus first on `gst_field_analysis_process_buffer()` and `gst_field_analysis_decorate()`; understanding `holding` semantics (`-1/0/1/2/3`) is key to following emitted field behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysis.h`
- **Purpose:** Public/private type and state definitions for the element.
- **Important symbols:**  
  - `FieldAnalysisConclusion` (`PROGRESSIVE`, `INTERLACED`, `TELECINE_PROGRESSIVE`, `TELECINE_MIXED`).  
  - `FieldParity` (`TOP_FIELD`, `BOTTOM_FIELD`, `BOTH_FIELDS`).  
  - `FieldAnalysis` score/state struct (`f,t,b,t_b,b_t`, `conclusion`, `holding`, `drop`).  
  - `GstFieldAnalysis` instance struct with frame history, function pointers, runtime buffers, and all tunable properties.
- **Dependencies:** `gst/gst.h` and `GstVideoFrame/GstVideoInfo` types used by implementation.
- **Integration role:** Contract between class implementation and ORC/meson-generated headers; defines plugin API surface (`GST_ELEMENT_REGISTER_DECLARE(fieldanalysis)`).
- **Risks:** `holding` uses magic integer encoding rather than enum; easy to misuse in future edits and hard to validate statically.
- **Study notes:** Keep this file open while reading `gstfieldanalysis.c`; it is the map for every state field manipulated in the decision tree.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysisorc-dist.c`
- **Purpose:** Auto-generated C implementation of ORC kernels for metric primitives (SAD, SSD, 3-tap, opposite-parity 5-tap).
- **Important symbols/config:** Exported functions `fieldanalysis_orc_*`; dual-path build behavior with `#ifdef DISABLE_ORC` (pure C fallback) vs runtime-compiled ORC bytecode (`OrcProgram`, `OrcExecutor`, `OrcOnce`).
- **Dependencies:** GLib types plus Orc runtime (`orc/orc.h`) when enabled.
- **Integration role:** Performance-critical inner loops called per scanline/pixel by `gstfieldanalysis.c`; isolates vectorizable math from control logic.
- **Risks:** Generated file; manual edits are fragile and overwritten. ABI/signature must stay aligned with `.orc` source and header declarations.
- **Study notes:** Treat as generated artifact; for algorithm intent read `.orc` source first, then use this file only for low-level debugging or platform-specific behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysisorc-dist.h`
- **Purpose:** Auto-generated declarations and ORC typedef/macro portability layer for the generated kernels.
- **Important symbols:** Prototypes for 4 kernel functions used by `gstfieldanalysis.c`.
- **Dependencies:** `glib.h`; optional C/C++ linkage handling.
- **Integration role:** Included when ORC headers are configured/generated, ensuring callers compile regardless of compiler integer typedef environment.
- **Risks:** Generated; should not diverge from `gstfieldanalysisorc.orc`/`-dist.c`.
- **Study notes:** Use only as interface reference; behavior details are in `.orc` and generated `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/gstfieldanalysisorc.orc`
- **Purpose:** Canonical ORC DSL source defining metric kernels used for field comparison/combing detection.
- **Important symbols/config:** Four `.function` blocks map directly to runtime calls: SAD, SSD, same-parity 3-tap `[1,4,1]`, opposite-parity 5-tap `[1,-3,4,-3,1]`. Each uses threshold param `nt` to ignore low-noise differences before accumulation.
- **Dependencies:** Orc compiler (`orcc`) in build; emitted C/header used by plugin.
- **Integration role:** Single source of truth for optimized per-pixel math; meson generates `gstfieldanalysisorc.c/.h` (or uses `-dist` fallback).
- **Risks:** Any signature/order changes require synchronized updates across callers and generated artifacts.
- **Study notes:** Best place to verify metric math independent of GStreamer control flow complexity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/fieldanalysis/meson.build`
- **Purpose:** Build wiring for the `gstfieldanalysis` plugin and ORC code generation/fallback.
- **Important symbols/config:**  
  - Feature gate: `if get_option('fieldanalysis').disabled() subdir_done()`.  
  - ORC path: generate from `.orc` when `have_orcc`; otherwise copy `*-dist.c/h`.  
  - Library target: `library('gstfieldanalysis', fielda_sources, orc_c, orc_h, ...)` with deps `gstbase_dep`, `gstvideo_dep`, `orc_dep`.
- **Dependencies:** Meson, GStreamer bad-plugin build globals (`gst_plugins_bad_args`, `plugins_install_dir`), Orc tool/runtime.
- **Integration role:** Ensures plugin is packaged into gst-plugins-bad and exposes docs/plugin source mapping (`plugin_sources`).
- **Risks:** Fallback to dist files can mask drift if `.orc` changed but generated dist artifacts were not refreshed.
- **Study notes:** For reproducibility/debugging, check whether a given build used `orcc` generation or `-dist` fallback path.

