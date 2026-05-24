# Research: sources/multimedia/ffmpeg/libswscale/hscale_fast_bilinear.c

Source group: `group-023609-9a21e6e57d15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/Makefile`
- **Purpose:** Build definition for `libswscale` (image scaling/colorspace lib) and related tests.
- **Important symbols/config:** `OBJS` core compilation units; `OBJS-$(CONFIG_UNSTABLE)` adds new ops pipeline sources only when unstable mode is enabled; `include .../vulkan/Makefile` gated by `CONFIG_UNSTABLE=yes`; `SHLIBOBJS` duplicates shared utility objects (`log2_tab.o`, `half2float.o`); `TESTPROGS` includes classic and new ops tests.
- **Dependencies:** Pulls objects from libswscale plus shared utility objects and optional GNU windres resource (`swscaleres.o`).
- **Integration role:** Central switchboard deciding whether legacy-only or legacy+new-ops(+Vulkan) code is built.
- **Risks:** Build-time feature skew (`CONFIG_UNSTABLE` changes object graph substantially); generated `aarch64/ops_entries.c` target mutates source tree during test/gen step.

## `sources/multimedia/ffmpeg/libswscale/alphablend.c`
- **Purpose:** Implements `ff_sws_alphablendaway` to remove/compose alpha into background target (including checkerboard mode).
- **Important symbols/config:** Uses `SwsInternal` options (`src_format`, `alpha_blend`, dimensions), `AVPixFmtDescriptor`, `target_table` for background values, planar vs packed branches, 8-bit vs >=9-bit paths, endian-aware 16-bit handling.
- **Dependencies:** `swscale_internal.h`, pixel format helpers (`isGray`, `isBE`), libavutil clip/bswap/assert macros.
- **Integration role:** Post/pre-processing step in conversion pipeline when alpha blending mode is requested.
- **Risks:** Complex branching around subsampling and endianness; assumptions like `plane_count == nb_components - 1` assert hard; checkerboard pattern indexing `((x^y)>>5)&1` is implicit behavior to preserve.

## `sources/multimedia/ffmpeg/libswscale/bayer_template.c`
- **Purpose:** Macro template generating Bayer demosaic helpers for multiple Bayer layouts and bit-depth/endian variants.
- **Important symbols/config:** Compile-time defines (`BAYER_BGGR/RGGB/GBRG/GRBG`, `BAYER_8/16LE/16BE`), copy vs interpolate macros for RGB24/RGB48/YV12 paths, `BAYER_RENAME(...)` naming indirection.
- **Dependencies:** Uses `AV_RL16`/`AV_RB16`, and `ff_rgb24toyv12` via `rgb24toyv12_2x2`.
- **Integration role:** Shared codegen-like template to avoid duplicating nearly identical demosaic functions across format variants.
- **Risks:** Heavy macro metaprogramming is brittle and hard to debug; edge handling depends on outer call conventions (first/last columns use copy path).

## `sources/multimedia/ffmpeg/libswscale/cms.c`
- **Purpose:** Core color-management and tone-mapping LUT generation (static 3D LUT, split dynamic LUTs, 1D tone LUT) for gamut/transfer adaptation.
- **Important symbols/config:** `SwsColorMap`, `Gamut`, `CmsCtx`; intents (`PERCEPTUAL`, `RELATIVE`, `ABSOLUTE`, `SATURATION`); IPT/ICh math; `tone_map_setup`, `tone_map_apply`, `clip_gamma`, `saturate`, `generate_slice`; multithread generation via slicethread.
- **Dependencies:** `cms.h`, `csputils.h`, `format.h`, libavutil CSP/EOTF/slicethread/assert.
- **Integration role:** Supplies LUTs consumed by graph/lut3d path for HDR/SDR and wide-gamut mapping.
- **Risks:** Numerically sensitive iterative solvers (binary/golden-section searches, thresholds like `maxDelta`); behavior depends on metadata quality (`frame_peak/frame_avg`); incorrect intent/metadata can produce visible hue/sat artifacts.

## `sources/multimedia/ffmpeg/libswscale/cms.h`
- **Purpose:** Public internal interface for CMS/tone-map generation and tuning constants.
- **Important symbols/config:** Perceptual constants (`PERCEPTUAL_*`, `SOFTCLIP_KNEE`, `COLORIMETRIC_GAMMA`); `SwsColorMap` struct; LUT generation function declarations.
- **Dependencies:** `csputils.h`, `swscale.h`, `format.h`, libavutil CSP types.
- **Integration role:** Contract between graph/lut3d/cms implementation and callers.
- **Risks:** Constants are global compile-time policy knobs; changing them shifts output rendering behavior across many conversions.

## `sources/multimedia/ffmpeg/libswscale/csputils.c`
- **Purpose:** Shared colorspace math utilities (3x3 matrix ops, RGB/XYZ/IPT transforms, chromatic adaptation, gamut containment, PQ EOTF LUT).
- **Important symbols/config:** `ff_sws_matrix3x3_*`, `ff_sws_rgb2xyz/xyz2rgb`, CAT16 matrices, `ff_sws_get_adaptation`, `ff_sws_ipt_rgb2lms/lms2rgb`, `ff_prim_superset`, `ff_pq_eotf_lut`.
- **Dependencies:** `csputils.h`, `format.h`, libavutil CSP rational ops.
- **Integration role:** Foundational math backend used by CMS and format/color conversion logic.
- **Risks:** Matrix inversion has no explicit singularity guard; chromatic adaptation correctness depends on primary/whitepoint metadata; LUT precision/size tradeoff impacts HDR mapping fidelity/perf.

## `sources/multimedia/ffmpeg/libswscale/csputils.h`
- **Purpose:** Declarations/types/constants for colorspace utility layer.
- **Important symbols/config:** `SwsMatrix3x3`; vector structs (`v2u16_t`, `v3u16_t`); PQ constants and inline `pq_eotf/pq_oetf`; `smoothstepf`, `fmixf`; `PQ_LUT_SIZE`.
- **Dependencies:** libavutil attributes/common/csp/pixfmt.
- **Integration role:** Shared include for CMS and other color-processing modules.
- **Risks:** Inline math is performance critical and widely reused; small changes can alter tone/gamut behavior globally.

## `sources/multimedia/ffmpeg/libswscale/filters.c`
- **Purpose:** Generates resampling filter kernels/offset tables for scaling (point/bilinear/bicubic/gaussian/sinc/lanczos/spline/area behavior).
- **Important symbols/config:** `SwsFilterFunction` table, `ff_sws_filter_generate`, `compute_row`, `est_filter_radius`, quantization to `SWS_FILTER_SCALE`, parameter validation and downscale stretch logic.
- **Dependencies:** `filters.h`, libavutil mem/refstruct/assert/logging.
- **Integration role:** Produces convolution weights consumed by new ops scaling path (horizontal/vertical filter ops).
- **Risks:** Integer quantization/error diffusion can introduce subtle ringing/energy errors; large downscale ratios may hit tap limit and require fallback cascading upstream.

## `sources/multimedia/ffmpeg/libswscale/filters.h`
- **Purpose:** API/types for generated filter kernels and generation parameters.
- **Important symbols/config:** `SWS_FILTER_SCALE` (14-bit fixed-point), `SWS_FILTER_SIZE_MAX` (256 taps), `SwsFilterParams`, `SwsFilterWeights`.
- **Dependencies:** `swscale.h`, libavutil `refstruct`.
- **Integration role:** Defines data contract between filter generator, optimizer, and execution ops.
- **Risks:** Fixed-point design constraints directly cap quality for extreme scaling cases; callers must unref refstruct members correctly.

## `sources/multimedia/ffmpeg/libswscale/format.c`
- **Purpose:** Format capability checks, frame->`SwsFormat` normalization, color metadata inference, and (under `CONFIG_UNSTABLE`) op-list generation for decode/colorspace/scale/encode.
- **Important symbols/config:** Large `legacy_format_entries` support table; `ff_fmt_from_frame`; HDR metadata parsing (mastering display + HDR10+); `ff_infer_colors`; unstable path functions (`ff_sws_decode_pixfmt`, `ff_sws_encode_pixfmt`, `ff_sws_decode_colors`, `ff_sws_encode_colors`, `ff_sws_add_filters`, `ff_sws_op_list_generate`).
- **Dependencies:** `format.h`, `csputils.h`, `ops_internal.h`, `filters` path via `ff_sws_filter_generate`, many libavutil metadata/pixdesc APIs.
- **Integration role:** Bridges external AVFrame metadata to internal normalized representation and builds conversion pipeline.
- **Risks:** Huge surface area; implicit defaults for unspecified metadata can silently change output; unstable path currently excludes many formats/packing/subsampling edge cases.

## `sources/multimedia/ffmpeg/libswscale/format.h`
- **Purpose:** Core structs/helpers describing normalized format/color state and conversion entry points.
- **Important symbols/config:** `SwsColor`, `SwsFormat`, equality helpers (`ff_color_equal`, `ff_fmt_equal`), field enum, function declarations for decode/encode/filter/oplist.
- **Dependencies:** libavutil CSP/pixdesc; `swscale.h`.
- **Integration role:** Shared schema across graph, CMS, and format pipeline logic.
- **Risks:** Equality/normalization semantics are central to cache/reinit behavior; mistakes here cause unnecessary reinit or incorrect no-op decisions.

## `sources/multimedia/ffmpeg/libswscale/framepool.c`
- **Purpose:** Reuses libavfilter framepool implementation directly (`#include "libavfilter/framepool.c"`).
- **Important symbols/config:** No local symbols besides transitive included implementation.
- **Dependencies:** Hard source-level dependency on libavfilter internal framepool code.
- **Integration role:** Provides pool behavior in libswscale without duplicating source.
- **Risks:** Tight coupling to another library’s C file can break with upstream structural changes; debugging symbols point into included foreign unit.

## `sources/multimedia/ffmpeg/libswscale/gamma.c`
- **Purpose:** Gamma table application pass for 16-bit RGB data.
- **Important symbols/config:** `GammaContext` (lookup table), `gamma_convert` pass function, `ff_init_gamma_convert`.
- **Dependencies:** `swscale_internal.h`, libavutil memory and endian read/write macros.
- **Integration role:** Optional filter descriptor in legacy cascade pipeline when gamma correction is enabled.
- **Risks:** In-place mutation requirement (expects writable src slice); assumes 16-bit RGB packing layout (`j*4` component stepping) and little-endian read/write macros.

## `sources/multimedia/ffmpeg/libswscale/graph.c`
- **Purpose:** Builds and executes pass-based conversion graph (color adaptation, conversion, scaling, legacy/new ops integration, threading, buffer management).
- **Important symbols/config:** `SwsPass` lifecycle (`ff_sws_graph_add_pass`, `pass_alloc_output`, `ff_sws_graph_run`); legacy wrappers (`run_legacy_swscale`, cascaded contexts/slice contexts); optional LUT3D color adaptation pass; graph reinit/noop detection.
- **Dependencies:** `graph.h`, `format.h`, `cms.h`, `lut3d.h`, legacy `swscale_internal.h`, unstable ops headers, optional Vulkan ops.
- **Integration role:** Runtime orchestrator that composes all module outputs into executable pipeline per frame/field.
- **Risks:** Complex mixed legacy/new paths; threading/slice context management is delicate; metadata updates must stay synced with reinit heuristics.

## `sources/multimedia/ffmpeg/libswscale/graph.h`
- **Purpose:** Declarations for graph/pass model and runtime interfaces.
- **Important symbols/config:** `SwsPassFunc`, `SwsPassSetup`, `SwsPassBuffer`, `SwsPass`, `SwsGraph`; APIs for init/create/reinit/run/add/rollback/free.
- **Dependencies:** `swscale.h`, `format.h`, libavutil slicethread/buffer.
- **Integration role:** Structural contract for graph execution engine and pass providers.
- **Risks:** Pass API is low-level (manual slice semantics, ownership callbacks), so misuse can cause data races or lifetime bugs.

## `sources/multimedia/ffmpeg/libswscale/half2float.c`
- **Purpose:** Reexports libavutil half-float conversion implementation by direct inclusion.
- **Important symbols/config:** No local logic; pulls in `libavutil/half2float.c`.
- **Dependencies:** libavutil internal source file.
- **Integration role:** Supplies conversion tables/helpers needed by swscale shared build (`SHLIBOBJS` mentions this object).
- **Risks:** Same C-file-include coupling risk as `framepool.c`.

## `sources/multimedia/ffmpeg/libswscale/hscale.c`
- **Purpose:** Legacy horizontal scaling and planar color conversion descriptors for luma/chroma/alpha paths.
- **Important symbols/config:** `FilterContext`, `ColorContext`; processing funcs `lum_h_scale`, `chr_h_scale`, `lum_convert`, `chr_convert`, `no_chr_scale`; init entry points `ff_init_desc_*`.
- **Dependencies:** `swscale_internal.h`; function pointers in `SwsInternal` (`hyScale`, `hcScale`, fast paths, range conversion callbacks, planar readers).
- **Integration role:** Core building blocks used by descriptor-based legacy scaling pipeline.
- **Risks:** Many implicit invariants (sliceY offsets, subsampling math, plane availability); mixed fast/general code paths can diverge behavior if not kept aligned.

## `sources/multimedia/ffmpeg/libswscale/hscale_fast_bilinear.c`
- **Purpose:** C fallback fast bilinear horizontal scaling for luma/chroma (`ff_hyscale_fast_c`, `ff_hcscale_fast_c`).
- **Important symbols/config:** Fixed-point stepping via `xInc` and `xpos`; 7-bit interpolation scale; tail clamp loop for edge pixels.
- **Dependencies:** `swscale_internal.h`.
- **Integration role:** Performance-oriented fast path selected by legacy scaling code when conditions allow.
- **Risks:** Uses manual fixed-point arithmetic and boundary correction loop; sensitive to `xInc/srcW` assumptions and off-by-one behavior at right edge.

## Study Notes Across This Group
- The directory clearly contains **two coexisting pipelines**: legacy descriptor/callback scaling path and newer unstable ops/filter graph path.
- Color management work is concentrated in `cms.*` + `csputils.*` and is integrated at graph level as LUT-based passes.
- Build flags (`CONFIG_UNSTABLE`, Vulkan availability) strongly affect runtime architecture, not just optional features.
- For deeper study, prioritize call-chain tracing: `ff_sws_graph_run` -> pass implementations, and format normalization (`ff_fmt_from_frame`) -> color map generation (`cms`).

