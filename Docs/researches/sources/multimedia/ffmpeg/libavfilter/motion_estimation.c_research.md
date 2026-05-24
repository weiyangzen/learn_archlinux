# Research: sources/multimedia/ffmpeg/libavfilter/motion_estimation.c

Source group: `group-023505-6b9c723e3d6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/graphparser.c`
- **Purpose:** Core parser and applicator for FFmpeg filtergraph strings; builds `AVFilterGraphSegment`, creates filters, applies options, initializes, and links pads.
- **Key symbols/config:** `avfilter_graph_parse2()`, `avfilter_graph_parse_ptr()`, `avfilter_graph_segment_*()` pipeline, label parsing (`parse_link_name`, `linklabels_parse`), chain/filter parse (`chain_parse`, `filter_parse`), and default `[in]/[out]` handling.
- **Dependencies/integration:** Uses `avfilter` core APIs (`avfilter_get_by_name`, `avfilter_graph_alloc_filter`, `avfilter_link`, `avfilter_init_dict`) plus `libavutil` token/dict/mem helpers.
- **Risks:** Complex ownership/error paths; partial failures trigger full graph teardown; label mismatches and leftover options can produce non-obvious runtime errors.
- **Study notes:** Understand lifecycle order: parse → create filters → apply opts → init → link; this file is the compatibility bridge between old parse APIs and new segment APIs.

## `sources/multimedia/ffmpeg/libavfilter/hermite.h`
- **Purpose:** Inline cubic Hermite interpolation utility.
- **Key symbols/config:** `hermite_interpolation(x, x0, x1, p0, p1, m0, m1)`; computes polynomial coefficients `ct0..ct3`.
- **Dependencies/integration:** Header-only math helper; no external FFmpeg state.
- **Risks:** Division by zero if `x0 == x1`; caller must provide valid interval/tangents.
- **Study notes:** Tangents are width-scaled internally (`m0 *= width`, `m1 *= width`), so caller inputs are slope-like values.

## `sources/multimedia/ffmpeg/libavfilter/hflip.h`
- **Purpose:** Shared context for horizontal-flip filter implementations.
- **Key symbols/config:** `FlipContext` plane geometry (`planewidth/height`), pixel step (`max_step`), Bayer hint (`bayer_plus1`), per-plane function pointers `flip_line[4]`.
- **Dependencies/integration:** Consumed by C and optimized backends; x86 init hook `ff_hflip_init_x86`.
- **Risks:** Function pointer setup must match pixel format/plane count.
- **Study notes:** `flip_line` abstraction isolates hot inner loop from filter orchestration logic.

## `sources/multimedia/ffmpeg/libavfilter/lavfutils.c`
- **Purpose:** Utility to load a single image file into an `AVFrame`.
- **Key symbols/config:** `ff_load_image()` opens via `image2pipe`, probes stream, opens decoder, reads one packet, decodes one frame.
- **Dependencies/integration:** Uses libavformat + libavcodec; intended for filters needing image assets.
- **Risks:** Assumes stream index 0 exists and one packet is enough; limited robustness for unusual containers/multi-frame images.
- **Study notes:** Centralizes image decode path so filters avoid repeating demux/decode setup.

## `sources/multimedia/ffmpeg/libavfilter/lavfutils.h`
- **Purpose:** Public declaration/docs for `ff_load_image`.
- **Key symbols/config:** `int ff_load_image(struct AVFrame **outframe, const char *filename, void *log_ctx);`
- **Dependencies/integration:** Shared header within `libavfilter`.
- **Risks:** Caller owns returned frame and must free it.
- **Study notes:** Simple API contract: success returns allocated frame via output pointer.

## `sources/multimedia/ffmpeg/libavfilter/libavfilter.v`
- **Purpose:** Linker version script controlling exported symbols.
- **Key symbols/config:** Exports `avfilter_*` and `av_*`; marks everything else local.
- **Dependencies/integration:** Used by build/link step for ABI/symbol hygiene.
- **Risks:** Wrong patterns can accidentally hide needed APIs or leak internals.
- **Study notes:** Critical for stable shared-library ABI surface.

## `sources/multimedia/ffmpeg/libavfilter/limiter.h`
- **Purpose:** DSP interface for limiter operations.
- **Key symbols/config:** `LimiterDSPContext` with `limiter(...)` function pointer; x86 init `ff_limiter_init_x86`.
- **Dependencies/integration:** Used by limiter filters to dispatch scalar/SIMD kernels.
- **Risks:** Kernel contract depends on line sizes, bounds (`min/max`), and pixel depth assumptions.
- **Study notes:** Typical FFmpeg DSP pattern: context + arch init override.

## `sources/multimedia/ffmpeg/libavfilter/log2_tab.c`
- **Purpose:** Re-exports/instantiates `libavutil` log2 lookup table code in this compilation unit.
- **Key symbols/config:** Single include of `"libavutil/log2_tab.c"`.
- **Dependencies/integration:** Compile-time code sharing trick.
- **Risks:** Inclusion-based reuse can obscure ownership and duplicate-definition expectations if misconfigured.
- **Study notes:** Common FFmpeg pattern for table/code reuse without separate linkage unit duplication.

## `sources/multimedia/ffmpeg/libavfilter/lswsutils.c`
- **Purpose:** Utility to scale/convert an image with libswscale.
- **Key symbols/config:** `ff_scale_image(...)` creates `SwsContext`, allocates destination image, calls `sws_scale`.
- **Dependencies/integration:** Depends on libswscale and libavutil image helpers.
- **Risks:** Function allocates `dst_data`; caller must free image buffers correctly; limited sws flag configurability.
- **Study notes:** Convenience wrapper mainly for internal filter support code.

## `sources/multimedia/ffmpeg/libavfilter/lswsutils.h`
- **Purpose:** Declaration for `ff_scale_image`.
- **Key symbols/config:** Includes `libswscale/swscale.h`; documents scale helper.
- **Dependencies/integration:** Shared internal header.
- **Risks:** Ownership semantics for `dst_data` must be understood by callers.
- **Study notes:** Thin contract, no policy beyond invoking swscale.

## `sources/multimedia/ffmpeg/libavfilter/lut3d.h`
- **Purpose:** Shared types/state for 3D LUT and HALD CLUT filters.
- **Key symbols/config:** `enum interp_mode`, `Lut3DPreLut`, `LUT3DContext` (LUT data, interpolation fn, file path, optional framesync CLUT state), constants `MAX_LEVEL`, `PRELUT_SIZE`.
- **Dependencies/integration:** Uses `AVPixFmtDescriptor`, `FFFrameSync`, `avfilter_action_func`; x86 init hook `ff_lut3d_init_x86`.
- **Risks:** Large LUT memory footprint; interpolation mode and pixel-format handling are correctness-critical.
- **Study notes:** `CONFIG_HALDCLUT_FILTER` gates extra runtime path in shared context.

## `sources/multimedia/ffmpeg/libavfilter/maskedclamp.h`
- **Purpose:** DSP interface for masked clamp operation.
- **Key symbols/config:** `MaskedClampDSPContext.maskedclamp(...)`; x86 init `ff_maskedclamp_init_x86`.
- **Dependencies/integration:** Used by masked clamp filter implementations.
- **Risks:** Depth-dependent arithmetic must match selected kernel.
- **Study notes:** Minimal ABI for plugging optimized row/plane kernels.

## `sources/multimedia/ffmpeg/libavfilter/maskedmerge.h`
- **Purpose:** Context definition for masked merge filter.
- **Key symbols/config:** Geometry (`width/height/linesize`), plane mask settings, bit-depth values (`half/depth/max`), `FFFrameSync`, and `maskedmerge(...)` kernel pointer.
- **Dependencies/integration:** Multi-input synchronization via framesync; x86 init `ff_maskedmerge_init_x86`.
- **Risks:** Requires correct frame alignment/timing across inputs.
- **Study notes:** Frame sync + per-plane kernel dispatch is the key structure.

## `sources/multimedia/ffmpeg/libavfilter/median.h`
- **Purpose:** Runtime context for median/percentile filtering.
- **Key symbols/config:** Radius (`radius`, `radiusV`), `percentile`, per-plane sizes, histogram buffers (`coarse`, `fine`), helper vector ops (`hadd/hsub/hmuladd`), plane worker callback.
- **Dependencies/integration:** Consumed by depth-specialized template code.
- **Risks:** Histogram buffer sizing/thread partitioning errors can corrupt output or crash.
- **Study notes:** Designed for sliding-histogram median implementation, not naive neighborhood sorting.

## `sources/multimedia/ffmpeg/libavfilter/median_template.c`
- **Purpose:** Macro-templated median filter plane kernel for `DEPTH` specializations.
- **Key symbols/config:** `fn(filter_plane)` generated per depth; coarse/fine histogram bins (`SHIFT/BINS/MASK`), rolling updates across rows/columns.
- **Dependencies/integration:** Uses `MedianContext` function pointers for histogram arithmetic; compiled multiple times with different `DEPTH`.
- **Risks:** High algorithmic complexity and many boundary conditions; off-by-one errors are hard to debug.
- **Study notes:** Performance comes from incremental histogram maintenance and limited-bin search.

## `sources/multimedia/ffmpeg/libavfilter/motion_estimation.c`
- **Purpose:** Software block motion-estimation algorithms used by filters/tools.
- **Key symbols/config:** Cost macros (`COST_MV`, `COST_P_MV`), SAD metric (`ff_me_cmp_sad`), search methods `ESA/TSS/TDLS/NTSS/FSS/DS/HEXBS/EPZS/UMH`.
- **Dependencies/integration:** Uses `AVMotionEstContext` from header; caller sets frame buffers/limits/predictors.
- **Risks:** Search window bounds and predictor quality directly affect both quality and speed; no sub-pixel refinement here.
- **Study notes:** Good reference implementation of classic ME patterns for experimentation/comparison.

## `sources/multimedia/ffmpeg/libavfilter/motion_estimation.h`
- **Purpose:** API/contracts for motion-estimation module.
- **Key symbols/config:** Method IDs (`AV_ME_METHOD_*`), predictor structs, `AVMotionEstContext`, function prototypes.
- **Dependencies/integration:** Consumed by filters requiring block MV search.
- **Risks:** Caller must initialize context and provide valid image pointers/limits.
- **Study notes:** `get_cost` callback enables swapping SAD for other metrics if needed.

## `sources/multimedia/ffmpeg/libavfilter/ocio_wrapper.cpp`
- **Purpose:** C++ bridge between FFmpeg filters and OpenColorIO processor APIs.
- **Key symbols/config:** Opaque handle `OCIOState`, processor constructors (colorspace/display-view/file transform), `ocio_finalize_processor`, `ocio_apply`, `AVFrame2ImageDescSlice`.
- **Dependencies/integration:** Links OCIO C++ API, exposes C ABI for C filters via `extern "C"` and `ocio_wrapper.hpp`.
- **Risks:** Pixel-format mapping coverage is partial; planar channel mapping assumptions are sensitive; manual `new/delete` path risks leaks on exceptional paths.
- **Study notes:** Distinct two-step lifecycle: create processor graph first, then finalize CPU processor for input/output bit depth.

## `sources/multimedia/ffmpeg/libavfilter/ocio_wrapper.hpp`
- **Purpose:** C-facing API declaration for OCIO wrapper module.
- **Key symbols/config:** `OCIOHandle`, create/finalize/apply/destroy function prototypes.
- **Dependencies/integration:** Included from C filters to call C++ implementation safely.
- **Risks:** Header assumes FFmpeg/AV types are visible to includers.
- **Study notes:** Keeps OCIO usage isolated behind opaque handle and stable C signatures.

## `sources/multimedia/ffmpeg/libavfilter/opencl.c`
- **Purpose:** Shared OpenCL filter support (device wiring, frame contexts, program loading, utility helpers).
- **Key symbols/config:** `ff_opencl_filter_config_input/output`, `ff_opencl_filter_load_program(_from_file)`, `ff_opencl_filter_work_size_from_image`, `ff_opencl_get_event_time`.
- **Dependencies/integration:** Uses FFmpeg HW contexts (`AVHWDeviceContext`, `AVHWFramesContext`) and OpenCL runtime API.
- **Risks:** Runtime/device compatibility and kernel build failures; resource lifecycle must release program/device refs.
- **Study notes:** Central infra to avoid duplicating OpenCL boilerplate across many filters.

## `sources/multimedia/ffmpeg/libavfilter/opencl.h`
- **Purpose:** OpenCL helper types/macros/API declarations for libavfilter.
- **Key symbols/config:** `OpenCLFilterContext`, kernel/buffer/queue macros (`CL_CREATE_KERNEL`, `CL_ENQUEUE_KERNEL_WITH_ARGS`, etc.), config/load utility prototypes.
- **Dependencies/integration:** Pulls OpenCL hwcontext and FFmpeg logging/buffer types.
- **Risks:** Macros require local variables/labels (`cle`, `err`, `fail`); misuse can create fragile control flow.
- **Study notes:** Designed for concise kernel-launch code in filter implementations.

## `sources/multimedia/ffmpeg/libavfilter/opencl_source.h`
- **Purpose:** Declarations for embedded OpenCL kernel source strings.
- **Key symbols/config:** `extern const char *ff_source_*_cl` for multiple filters.
- **Dependencies/integration:** Used by OpenCL filters to compile built-in kernels.
- **Risks:** Symbol availability tied to build-generated/linked source objects.
- **Study notes:** Registry-like header for kernel-source assets.

## `sources/multimedia/ffmpeg/libavfilter/palette.c`
- **Purpose:** Color-space/math utilities for palette-related workflows using integer arithmetic.
- **Key symbols/config:** sRGB↔linear lookup tables, integer cube-root (`cbrt01_int`), OkLab conversion (`ff_srgb_u8_to_oklab_int`, `ff_oklab_int_to_srgb_u8`), hash `ff_lowbias32`.
- **Dependencies/integration:** Implements functions declared in `palette.h`.
- **Risks:** Fixed-point constants/rounding are precision-sensitive; table fidelity tradeoffs (9-bit linear2srgb).
- **Study notes:** Optimized for deterministic, fast color-distance operations without floating-point heavy paths.

## `sources/multimedia/ffmpeg/libavfilter/palette.h`
- **Purpose:** API for palette color conversions and hash utility.
- **Key symbols/config:** `struct Lab`, conversion prototypes, `ff_lowbias32`.
- **Dependencies/integration:** Used by palette generation/quantization code.
- **Risks:** Integer Lab space is implementation-specific; consumers must not assume external-library equivalence.
- **Study notes:** Encapsulates perceptual color operations for palette quality improvements.

## `sources/multimedia/ffmpeg/libavfilter/perlin.c`
- **Purpose:** Perlin noise generator implementation with configurable randomization and octaves.
- **Key symbols/config:** `ff_perlin_init`, `ff_perlin_get`, permutation initialization modes (`KEN`, random seed, explicit seed), helpers `fade/grad/lerp`.
- **Dependencies/integration:** Uses `AVLFG` RNG and random seed utilities.
- **Risks:** Parameter misuse (`octaves`, persistence, period) can cause unexpected texture characteristics/performance cost.
- **Study notes:** `ff_perlin_get` normalizes octave sum by accumulated amplitude (`max_value`).

## `sources/multimedia/ffmpeg/libavfilter/perlin.h`
- **Purpose:** Public context/API for Perlin module.
- **Key symbols/config:** `FFPerlin` fields (`period`, `octaves`, `persistence`, `permutations`, random mode/seed), init/get prototypes.
- **Dependencies/integration:** Consumed by filters needing procedural noise.
- **Risks:** Caller must initialize before use.
- **Study notes:** Supports deterministic noise via seed mode for reproducible outputs.

## `sources/multimedia/ffmpeg/libavfilter/phase_template.c`
- **Purpose:** Depth-specialized analysis kernel for field-order/progressive detection in phase filter logic.
- **Key symbols/config:** `fn(analyze_plane)`, `DIFF` macro, mode handling (`AUTO`, `ANALYZE`, `TOP_FIRST/BOTTOM_FIRST/...`).
- **Dependencies/integration:** Template compiled per `DEPTH`; depends on `PhaseMode` enums defined elsewhere.
- **Risks:** Sensitive to interlaced flags and metric assumptions; misclassification affects output cadence.
- **Study notes:** Computes comparative squared-difference metrics (`tdiff`, `bdiff`, `pdiff`) and selects minimal mode.

## `sources/multimedia/ffmpeg/libavfilter/preserve_color.h`
- **Purpose:** Inline helpers for preserving different color characteristics during processing.
- **Key symbols/config:** preserve modes (`P_LUM`, `P_MAX`, `P_AVG`, `P_SUM`, `P_NRM`, `P_PWR`), helpers `normalize`, `power`, dispatcher `preserve_color(...)`.
- **Dependencies/integration:** Header-only; uses `FFMAX3/FFMIN3`.
- **Risks:** `max` normalization parameter must be valid/non-zero.
- **Study notes:** Encodes policy choices for “what to preserve” when remapping RGB components.

## `sources/multimedia/ffmpeg/libavfilter/psnr.c`
- **Purpose:** Initializes PSNR DSP function for SSE accumulation.
- **Key symbols/config:** scalar kernels `sse_line_8bit` and `sse_line_16bit`, `ff_psnr_init` with x86 override.
- **Dependencies/integration:** Paired with `PSNRDSPContext`; optionally replaced by assembly kernels.
- **Risks:** None major; arithmetic width differs by bit depth.
- **Study notes:** Small but central for per-line MSE/SSE throughput.

## `sources/multimedia/ffmpeg/libavfilter/psnr.h`
- **Purpose:** PSNR DSP interface definition.
- **Key symbols/config:** `PSNRDSPContext.sse_line`, init prototypes (`ff_psnr_init`, `ff_psnr_init_x86`).
- **Dependencies/integration:** Used by PSNR filter and related quality metrics.
- **Risks:** Caller must initialize context before use.
- **Study notes:** Standard FFmpeg pattern for architecture-specific acceleration dispatch.

## `sources/multimedia/ffmpeg/libavfilter/pthread.c`
- **Purpose:** Libavfilter graph-level slice-thread execution backend.
- **Key symbols/config:** `ThreadContext`, worker trampoline, `ff_graph_thread_init/free`, `thread_execute`.
- **Dependencies/integration:** Built on `avpriv_slicethread_*`; stored in `FFFilterGraph`.
- **Risks:** Job return handling is per-job array only; thread setup falls back to single-thread mode.
- **Study notes:** Filters call graph `thread_execute` to parallelize per-slice callbacks.

## `sources/multimedia/ffmpeg/libavfilter/qp_table.c`
- **Purpose:** Extracts legacy-style macroblock QP table from `AVVideoEncParams` side data.
- **Key symbols/config:** `ff_qp_table_extract(...)`, supports MPEG2/H264 enc-param types, fallback to frame-global `qp`.
- **Dependencies/integration:** Uses frame side-data API and video-enc-params block accessor.
- **Risks:** Returns `ENOSYS` for unsupported types/block layouts; caller handles allocated table.
- **Study notes:** Bridge utility for filters expecting libpostproc-compatible per-MB qscale arrays.

## `sources/multimedia/ffmpeg/libavfilter/qp_table.h`
- **Purpose:** Declarations for QP extraction and normalization helper.
- **Key symbols/config:** `ff_qp_table_extract`, inline `ff_norm_qscale`.
- **Dependencies/integration:** Uses `AVVideoEncParamsType`.
- **Risks:** `ff_norm_qscale` currently only meaningfully handles MPEG2.
- **Study notes:** Explicit FIXME indicates incomplete normalization support.

## `sources/multimedia/ffmpeg/libavfilter/qrencode.c`
- **Purpose:** Implements both `qrencodesrc` (source) and `qrencode` (overlay filter) using libqrencode.
- **Key symbols/config:** `QREncodeContext` (expressions/colors/text expansion/render buffers), dynamic expressions (`x/y/q/Q`), text expansion functions (`expr`, `metadata`, `pts`, etc.), `draw_qrcode`.
- **Dependencies/integration:** Depends on `libqrencode`, FFmpeg draw utilities, text expansion utilities, and swscale for nearest-neighbor scaling.
- **Risks:** Many dynamic allocations/reallocations tied to changing QR size; expression errors and empty-text cases need careful handling.
- **Study notes:** Same render core supports two modes: standalone generated frame vs blended overlay on input video.

## `sources/multimedia/ffmpeg/libavfilter/qsvvpp.c`
- **Purpose:** Base implementation for Intel QSV/oneVPL video post-processing filters.
- **Key symbols/config:** Session setup (`init_vpp_session`, `ff_qsvvpp_create_mfx_session`), frame/surface mapping, async pipeline (`QSVAsyncFrame` FIFO), VPP init/reset/query, error mapping/printing.
- **Dependencies/integration:** Heavy integration with Media SDK/oneVPL (`mfx*`), FFmpeg hwframe contexts (`AVHWFramesContext`, `AVQSV*`), and generic filter links.
- **Risks:** Complex memory-mode matrix (system/video/opaque), async syncpoint handling, and runtime-version conditionals; error handling must avoid leaked surfaces/sessions.
- **Study notes:** This is shared infrastructure used by multiple QSV filters; understanding it is prerequisite for QSV filter debugging.

## `sources/multimedia/ffmpeg/libavfilter/qsvvpp.h`
- **Purpose:** Public internal interface/types for QSV VPP base layer.
- **Key symbols/config:** `QSVVPPContext`, `QSVVPPParam`, `QSVFrame`, crop descriptors, version/runtime macros, API functions (`init/close/filter_frame/...`).
- **Dependencies/integration:** Requires `mfxvideo.h` and FFmpeg QSV hwcontext headers.
- **Risks:** Callback contracts (`filter_frame`, `set_frame_ext_params`) are powerful but easy to misuse.
- **Study notes:** Encodes separation of generic VPP engine and filter-specific extension buffers/callbacks.

## `sources/multimedia/ffmpeg/libavfilter/removegrain.h`
- **Purpose:** Shared context for removegrain filter.
- **Key symbols/config:** Per-plane mode array, geometry/plane info, parity skip flags, function pointers for per-pixel mode ops and line filters, x86 init.
- **Dependencies/integration:** Consumed by C core and SIMD-specific implementations.
- **Risks:** Mode-function mapping must remain consistent with filter options.
- **Study notes:** Split between scalar mode logic (`rg`) and line traversal kernels (`fl`).

## `sources/multimedia/ffmpeg/libavfilter/scale_eval.c`
- **Purpose:** Evaluates and adjusts scale expressions into concrete output dimensions.
- **Key symbols/config:** `ff_scale_eval_dimensions` (expression parser/evaluator with vars like `iw/ih/sar/hsub`), `ff_scale_adjust_dimensions` (handles `-n` factors, force OAR modes, divisibility).
- **Dependencies/integration:** Uses `libavutil/eval`, pixel format descriptors, rational math.
- **Risks:** Self-referential/invalid expressions; overflow/invalid non-positive results; aspect-ratio forcing can override divisibility unless configured.
- **Study notes:** Two-phase flow is intentional: evaluate symbolic expressions first, then enforce scaling policy.

## `sources/multimedia/ffmpeg/libavfilter/scale_eval.h`
- **Purpose:** API and enums for scale-expression evaluation/adjustment.
- **Key symbols/config:** `SCALE_FORCE_OAR_*`, prototypes for `ff_scale_eval_dimensions` and `ff_scale_adjust_dimensions`.
- **Dependencies/integration:** Used by scaling filters to share consistent sizing semantics.
- **Risks:** Caller must invoke adjust phase after eval phase.
- **Study notes:** Header docs clearly define `-n` semantics and `w_adj` usage.

## `sources/multimedia/ffmpeg/libavfilter/scene_sad.c`
- **Purpose:** Scene-change SAD primitives with depth-aware dispatch.
- **Key symbols/config:** `ff_scene_sad_c`, `ff_scene_sad16_c`, `ff_scene_sad_get_fn`.
- **Dependencies/integration:** Optional x86 SIMD hook `ff_scene_sad_get_fn_x86`.
- **Risks:** Depth mismatch between frame data and selected function yields incorrect sums.
- **Study notes:** Straightforward per-pixel SAD accumulation; reusable for threshold-based scene detection.

## `sources/multimedia/ffmpeg/libavfilter/scene_sad.h`
- **Purpose:** Declarations/macros for scene SAD module.
- **Key symbols/config:** `SCENE_SAD_PARAMS` macro signature, function pointer type `ff_scene_sad_fn`, prototypes.
- **Dependencies/integration:** Included by scene-detection filters and SIMD backends.
- **Risks:** Macro-based signature can obscure type mismatches if edited inconsistently.
- **Study notes:** Keeps call signatures consistent across C and arch-specific implementations.

## `sources/multimedia/ffmpeg/libavfilter/setpts.c`
- **Purpose:** `setpts`/`asetpts` filters for timestamp rewriting via expression evaluation.
- **Key symbols/config:** Variable table (`PTS`, `N`, `TB`, `T`, `PREV_*`, `RTCTIME`, etc.), `SetPTSContext`, `eval_pts`, command-time expression replacement (`process_command`), optional `strip_fps` for video.
- **Dependencies/integration:** Uses `libavutil/eval`, standard FF filter activate loop, works for both audio and video.
- **Risks:** Bad expressions can generate non-monotonic or invalid PTS; runtime command changes reset `T_CHANGE`.
- **Study notes:** EOF status PTS is also transformed through the same expression path.

## `sources/multimedia/ffmpeg/libavfilter/settb.c`
- **Purpose:** `settb`/`asettb` filters to redefine output link time base.
- **Key symbols/config:** Expression vars (`AVTB`, `intb`, `sr`), `config_output_props` to parse desired TB, `rescale_pts` for frame/status timestamps and durations.
- **Dependencies/integration:** Shared for audio/video variants; metadata-only filter behavior.
- **Risks:** Invalid/non-positive TB expressions fail config; rescaling changes timestamp granularity and rounding.
- **Study notes:** Must be paired thoughtfully with PTS-generating filters to avoid unintended drift/quantization.

