# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/libimagequant.h

Source group: `group-024448-db48981f89d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/CHANGELOG`
- **Purpose:** Release history for libimagequant/pngquant features, quality/speed changes, and platform support.
- **Important config/symbol cues:** API additions like fixed palette colors (`2.4`), quality handling tweaks, OpenMP/SSE/compiler portability notes.
- **Dependencies noted over time:** Optional/legacy ties to `libpng`, `Little CMS`, OpenMP, compiler-specific support.
- **Integration role:** Helps map behavior in this vendored snapshot (`LIQ_VERSION 2.4.1`) to expected API/algorithm semantics.
- **Risks/study notes:** Version claims are historical narrative; verify code paths in current source when debugging behavior regressions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/COPYRIGHT`
- **Purpose:** License and copyright notices for upstream contributors.
- **Important symbols/configuration:** BSD-style redistribution terms plus older permissive Jef Poskanzer notice.
- **Dependencies:** None in code; legal dependency for redistribution/compliance.
- **Integration role:** Governs how this third-party code can be shipped in GStreamer plugin tree.
- **Risks/study notes:** Ensure binary/source redistributions carry notice text in docs/artifacts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/README.md`
- **Purpose:** Public API usage guide, build instructions, and algorithm-facing options.
- **Important symbols/configuration:** Core flow (`liq_attr` → `liq_image` → `liq_result`), quality/speed/dither/gamma APIs, ownership flags, threading/OpenMP behavior.
- **Dependencies:** Claims no external runtime deps for core library; optional external libs only for file decoding/encoding outside libimagequant.
- **Integration role:** Canonical contract for callers like `dvbsubenc` using raw RGBA in-memory conversion to indexed palette.
- **Risks/study notes:** README examples should be validated against this vendored header/source (small API/behavior drift is possible).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/blur.c`
- **Purpose:** Local image morphology/blur helpers for contrast/noise map generation.
- **Important symbols/configuration:** `transposing_1d_blur`, `liq_blur`, `liq_max3`, `liq_min3`; box-blur radius `size`.
- **Dependencies:** `pam.h` macros/types (`MIN/MAX`), exported via `blur.h`.
- **Integration role:** Used by `contrast_maps()` in `libimagequant.c` to shape dither/noise guidance.
- **Risks/study notes:** Border-row selection uses `j > 1` for previous row (likely off-by-one at row 1); worth targeted visual tests around edge behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/blur.h`
- **Purpose:** Internal declarations for blur/morphology functions.
- **Important symbols/configuration:** `liq_blur`, `liq_max3`, `liq_min3` with `LIQ_PRIVATE` visibility.
- **Dependencies:** Requires `LIQ_PRIVATE` macro from public header context.
- **Integration role:** Internal module boundary consumed by `libimagequant.c`.
- **Risks/study notes:** No include guards here; relies on include discipline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/libimagequant.c`
- **Purpose:** Main implementation of libimagequant API: attribute/image/result lifecycle, quantization pipeline, remapping, dithering, palette post-processing.
- **Important symbols/configuration:** `liq_attr`, `liq_image`, `liq_result`; quality↔MSE conversion; speed knobs (`voronoi_iterations`, `feedback_loop_trials`, `use_dither_map`); OpenMP paths; magic-header pointer validation.
- **Dependencies:** Core algorithm modules (`pam`, `mediancut`, `nearest`, `viter`, `blur`), libc, optional OpenMP, optional SSE checks.
- **Integration role:** Orchestrator from histogram construction → palette search/Voronoi refinement → remap/dither output for callers.
- **Risks/study notes:**  
  - `liq_set_dithering_level()` validates `res->dither_level` instead of input `dither_level` (likely bug).  
  - In `remap_to_palette_floyd()`, error components are computed with `spx.r - xp.g/b/a` (looks like channel-typo bug).  
  - Intentional crash-on-invalid-pointer logic is aggressive; misuse by callers can abort process.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/libimagequant.h`
- **Purpose:** Public C API surface and versioning for libimagequant.
- **Important symbols/configuration:** `LIQ_VERSION 20401`, `liq_attr/image/result` opaque types, `liq_error`, ownership flags, quantization/remap/query APIs.
- **Dependencies:** `glib.h` (for `bool`/utility in this vendored context), C/C++ compatibility guards.
- **Integration role:** Contract boundary between plugin code and quantization engine.
- **Risks/study notes:** ABI/API consumers must honor object lifetimes and buffer sizing (`width*height` output bytes).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/mediancut.c`
- **Purpose:** Median-cut palette construction with weighted splitting and quality-aware stopping.
- **Important symbols/configuration:** `mediancut()`, `box` struct, variance-based channel ranking, custom quickselect/partition helpers, target/max MSE gating.
- **Dependencies:** `pam` histogram/colormap types and `colordifference`, plus allocator hooks.
- **Integration role:** First-stage palette candidate generation before Voronoi iterations (`viter`).
- **Risks/study notes:** Complex heuristics and in-place histogram reordering make it sensitive to numeric/ordering changes; good area for regression tests when tuning speed/quality.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/mediancut.h`
- **Purpose:** Internal declaration for `mediancut()`.
- **Important symbols/configuration:** Signature carries `target_mse`, `max_mse`, allocator hooks.
- **Dependencies:** `histogram`/`colormap` types from `pam.h`.
- **Integration role:** Called from `find_best_palette()` in main pipeline.
- **Risks/study notes:** Tight coupling to histogram internals; API is not stable/public.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/mempool.c`
- **Purpose:** Arena-like chained allocator used by performance-critical structures.
- **Important symbols/configuration:** `mempool_create`, `mempool_alloc`, `mempool_destroy`; 16-byte alignment guarantees.
- **Dependencies:** Standard allocators passed in from caller; used with custom alloc/free hooks.
- **Integration role:** Reduces allocation churn in hash/nearest construction paths.
- **Risks/study notes:** Capacity math and alignment assumptions are critical; failures propagate as nulls in upstream modules.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/mempool.h`
- **Purpose:** Internal interface for mempool allocator.
- **Important symbols/configuration:** Opaque `mempool` pointer type and allocator APIs.
- **Dependencies:** `size_t`; `LIQ_PRIVATE` visibility macro.
- **Integration role:** Shared utility for `pam.c` and `nearest.c`.
- **Risks/study notes:** No thread-safety semantics documented; current usage assumes single-threaded ownership per pool.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/nearest.c`
- **Purpose:** Fast nearest-palette lookup using precomputed “heads” (vantage points + candidate subsets).
- **Important symbols/configuration:** `nearest_map`, `nearest_init`, `nearest_search`; `fast` mode controls error margins/fallback behavior.
- **Dependencies:** `pam` color distance math, `mempool` allocation, `qsort`.
- **Integration role:** Hot path for both histogram iteration (`viter`) and pixel remapping.
- **Risks/study notes:** Heuristic pruning correctness depends on distance bounds; fallback head mitigates misses but speed/quality tradeoff should be benchmarked when changing palette logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/nearest.h`
- **Purpose:** Internal nearest-neighbor API declarations.
- **Important symbols/configuration:** `nearest_init/search/free`; guessed index parameter for temporal locality.
- **Dependencies:** `colormap`, `f_pixel`, `bool`.
- **Integration role:** Shared by remapping and Voronoi modules.
- **Risks/study notes:** Signature exposes performance-sensitive guess input; callers should pass last/best-known index to benefit.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/pam.c`
- **Purpose:** Histogram/hash/colormap infrastructure plus gamma LUT conversion helper.
- **Important symbols/configuration:** `pam_computeacolorhash`, `pam_allocacolorhash`, `pam_acolorhashtoacolorhist`, `pam_colormap`, `pam_duplicate_colormap`, `to_f_set_gamma`.
- **Dependencies:** `mempool`, `pam.h` types/macros, alloc/free hooks.
- **Integration role:** Supplies weighted color statistics and palette containers used by `mediancut`, `viter`, and main API flow.
- **Risks/study notes:** Hash growth and freestack reuse are intricate; failure paths can be subtle under high-color/high-resolution inputs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/pam.h`
- **Purpose:** Core internal math/types header for color representation, distance metrics, histograms, and colormaps.
- **Important symbols/configuration:** `f_pixel` premultiplied-alpha space, `internal_gamma`, `colordifference` (SSE/non-SSE), histogram/colormap structs, `USE_SSE` compile gating.
- **Dependencies:** math/assert/std libs, optional SSE intrinsics, compiler feature macros.
- **Integration role:** Foundational shared layer across all algorithm modules.
- **Risks/study notes:** Numeric behavior (gamma, premultiplication, SSE path) is central to output quality; any refactor here has broad algorithmic impact.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/viter.c`
- **Purpose:** Voronoi-style iterative palette refinement using nearest-color assignment accumulators.
- **Important symbols/configuration:** `viter_init/update_color/finalize`, `viter_do_iteration`; thread-sharded accumulation with OpenMP.
- **Dependencies:** `nearest` for matching, `pam` types, optional OpenMP.
- **Integration role:** Improves median-cut palette quality and computes weighted error for optimization loops.
- **Risks/study notes:** Accuracy/performance depend on nearest-map behavior and histogram weights; parallel reduction correctness is important for deterministic quality.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/libimagequant/viter.h`
- **Purpose:** Internal interface and state definitions for Voronoi iteration.
- **Important symbols/configuration:** `viter_state`, `VITER_CACHE_LINE_GAP`, callback type for per-hist-item adjustment.
- **Dependencies:** `hist_item`, `colormap`, `f_pixel`, `bool`.
- **Integration role:** Connects feedback-loop palette search and iteration control in `libimagequant.c`.
- **Risks/study notes:** Cache-line gap assumption (`64B`) is heuristic; useful for avoiding false sharing but architecture-dependent.

