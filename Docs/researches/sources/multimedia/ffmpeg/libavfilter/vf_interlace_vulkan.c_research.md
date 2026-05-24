# Research: sources/multimedia/ffmpeg/libavfilter/vf_interlace_vulkan.c

Source group: `group-023516-e3c33aa4dbc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_histogram.c`
- **Purpose:** Implements `histogram` and `thistogram` video filters to render per-component level histograms (single-frame and temporal).
- **Key symbols/config:** `HistogramContext`; `query_formats`; `config_input`/`config_output`; `filter_frame`; options for `display_mode`, `levels_mode`, `components`, opacity, color schemes, temporal `slide`, `envelope`.
- **Dependencies:** `libavutil` pixel format/color helpers, `avfilter` core, FFmpeg format negotiation (`ff_formats_ref`, `ff_make_pixel_format_list`).
- **Integration role:** Produces visualization frames in negotiated output pixel formats, including RGB/YUV and multiple bit depths; `thistogram` keeps persistent `s->out` state across frames.
- **Risks/study notes:** Color-mode branching is dense and easy to regress; temporal modes (`replace/scroll/picture`) have non-obvious buffering semantics; high-bit-depth paths rely on 16-bit writes and `mult` scaling.

## `sources/multimedia/ffmpeg/libavfilter/vf_hqdn3d.c`
- **Purpose:** High-quality 3D denoiser (spatial + temporal), ported from MPlayer.
- **Key symbols/config:** `lowpass`, `denoise_temporal`, `denoise_spatial`, `denoise_depth`; `precalc_coefs` LUT generation; runtime-tunable strengths via `process_command`.
- **Dependencies:** `vf_hqdn3d.h` context, optional x86 SIMD init (`ff_hqdn3d_init_x86`), slice threading (`ff_filter_execute`).
- **Integration role:** Standard single-input video filter with per-plane processing and frame history (`frame_prev`) preserved across frames.
- **Risks/study notes:** Memory use grows with resolution (`frame_prev` uint16 buffers); very high strengths can strongly flatten detail; first-frame initialization path is critical for correctness.

## `sources/multimedia/ffmpeg/libavfilter/vf_hqdn3d.h`
- **Purpose:** Shared context/interface for `hqdn3d`.
- **Key symbols/config:** `HQDN3DContext` (coefs, line buffers, previous-frame buffers, strengths, chroma subsampling, bit depth, optional row-optimized callbacks).
- **Dependencies:** `libavutil/opt.h`; x86 init declaration.
- **Integration role:** ABI contract between generic C implementation and architecture-specific optimizations.
- **Risks/study notes:** `denoise_row[17]` keyed by depth is sparse and requires careful depth indexing discipline.

## `sources/multimedia/ffmpeg/libavfilter/vf_hqx.c`
- **Purpose:** Pixel-art upscaler (`hq2x`/`hq3x`/`hq4x`) for `RGB32`.
- **Key symbols/config:** `HQXContext`, large `rgbtoyuv` table, pattern macros (`P`, `SHF`, `WDIFF`), interpolation kernels for 2x/3x/4x.
- **Dependencies:** FFmpeg threading (`ff_filter_execute`), pixel format restriction `FILTER_SINGLE_PIXFMT(AV_PIX_FMT_RGB32)`.
- **Integration role:** CPU slice-threaded magnification stage in filter graphs for retro/pixel content.
- **Risks/study notes:** `rgbtoyuv[1<<24]` is large (~64 MiB) and expensive at init; rule-heavy branch logic is hard to maintain and validate.

## `sources/multimedia/ffmpeg/libavfilter/vf_hsvkey.c`
- **Purpose:** Implements `hsvkey` (alpha keying) and `hsvhold` (desaturate non-matching regions) in YUV space.
- **Key symbols/config:** `do_hsvkey_pixel` distance metric; 8/16-bit slice funcs; runtime options `hue/sat/val/similarity/blend`.
- **Dependencies:** planar YUV(A) formats, slice threading, per-format chroma subsampling handling.
- **Integration role:** In-place writable filter for compositing/keying workflows.
- **Risks/study notes:** Hue normalization (`526 - abs(hue_opt)`) is non-obvious and worth re-deriving; uses float-heavy per-pixel math, so performance depends on CPU/vectorization and thread count.

## `sources/multimedia/ffmpeg/libavfilter/vf_hue.c`
- **Purpose:** Classic hue/saturation/brightness adjustment for YUV(+alpha), with expression evaluation per frame.
- **Key symbols/config:** `HueContext` expression ASTs (`AVExpr*`), LUT builders (`create_luma_lut`, `create_chrominance_lut`), runtime command updates (`h/s/H/b`).
- **Dependencies:** `libavutil/eval`, image copy helpers, pixdesc/chroma subsampling metadata.
- **Integration role:** General-purpose color grading block supporting animated parameter expressions (`n`, `t`, `pts`, `r`, `tb`).
- **Risks/study notes:** Very large LUT footprint in context (notably 10-bit chroma LUTs); LUT rebuild triggers depend on parameter changes and should be tested with dynamic expressions.

## `sources/multimedia/ffmpeg/libavfilter/vf_huesaturation.c`
- **Purpose:** RGB-domain hue/saturation/intensity filter with optional selective color targeting.
- **Key symbols/config:** 4x4 transform matrix pipeline (`colorscale`, `saturation`, hue rotation), macro-generated 8/16-bit slice kernels, `colors` mask + `strength`.
- **Dependencies:** RGBA mapping (`ff_fill_rgba_map`), packed RGB pixel formats including 16-bit variants.
- **Integration role:** In-place writable RGB adjustment filter for creative color edits.
- **Risks/study notes:** Math path is dense; selective-color blending depends on custom heuristics (`flags` + `f`) that merit edge-case tests; `transform_point` has unusual `x = y` assignment and should be reviewed carefully.

## `sources/multimedia/ffmpeg/libavfilter/vf_hwdownload.c`
- **Purpose:** Transfers hardware frames to software frames.
- **Key symbols/config:** `HWDownloadContext` with cached `hwframes_ref`; format negotiation via `av_hwframe_transfer_get_formats`.
- **Dependencies:** `libavutil/hwcontext`, FFmpeg hwframe-aware filter plumbing.
- **Integration role:** Bridge from GPU pipeline stages back to CPU-accessible frames.
- **Risks/study notes:** Strict context matching check (`input->hw_frames_ctx` pointer identity) can reject mixed-context graphs; output format must be in transfer-supported set.

## `sources/multimedia/ffmpeg/libavfilter/vf_hwmap.c`
- **Purpose:** Maps frames between software/hardware contexts or across hardware devices/types.
- **Key symbols/config:** options `mode` flags (`read/write/overwrite/direct`), `derive_device`, `reverse`; complex `hwmap_config_output`.
- **Dependencies:** hwcontext APIs for derived devices/frames and `av_hwframe_map`.
- **Integration role:** Central interoperability filter for zero/low-copy mappings across heterogeneous acceleration paths.
- **Risks/study notes:** `reverse` mode intentionally rewires upstream `hw_frames_ctx` (“naughty bit” comment); high integration risk if upstream assumes stricter frame constraints.

## `sources/multimedia/ffmpeg/libavfilter/vf_hwupload.c`
- **Purpose:** Uploads software frames to a generic hardware device/context.
- **Key symbols/config:** `hwupload_init`, `hwupload_query_formats` from device constraints, dynamic frame pool creation in `hwupload_config_output`.
- **Dependencies:** device context on filter (`AVFILTER_FLAG_HWDEVICE`), hwframe constraints/transfer APIs.
- **Integration role:** Entry point from CPU-decoded frames into hardware filter/encoder pipelines.
- **Risks/study notes:** Requires valid device context; passthrough path when input already hardware format relies on inherited `hw_frames_ctx`.

## `sources/multimedia/ffmpeg/libavfilter/vf_hwupload_cuda.c`
- **Purpose:** CUDA-specific upload filter (`hwupload_cuda`) from system memory (and optional Vulkan input format when enabled).
- **Key symbols/config:** `device` option (`device_idx`), explicit CUDA device creation, CUDA hwframe context setup.
- **Dependencies:** CUDA hwdevice type, hwframe transfer API, optional Vulkan format support compile-time.
- **Integration role:** Specialized fast path for CUDA graphs/encoders.
- **Risks/study notes:** Device index must match runtime hardware topology; transfer failures surface as generic upload errors.

## `sources/multimedia/ffmpeg/libavfilter/vf_hysteresis.c`
- **Purpose:** Two-input hysteresis growth: seeds from `base` expand through connected `alt` pixels above threshold.
- **Key symbols/config:** `FFFrameSync` dual-input sync; DFS/stack helpers (`push/pop` over `xy`), `hysteresis8`/`hysteresis16`.
- **Dependencies:** `framesync`, planar format support across many YUV/GBR/gray depths.
- **Integration role:** Morphological/edge-linking operation in analytical or compositing pipelines.
- **Risks/study notes:** Per-frame `map`/`xy` reset scales with full luma dimensions; byte-vs-sample width handling in copy/clear paths is worth auditing for >8-bit planes.

## `sources/multimedia/ffmpeg/libavfilter/vf_iccdetect.c`
- **Purpose:** Metadata-only filter that parses ICC side data and sets frame `color_primaries` / `color_trc`.
- **Key symbols/config:** `IccDetectContext` cache (`profile`, detected enums), `force` option for overwriting existing tags.
- **Dependencies:** LittleCMS (`lcms2`), FFmpeg ICC helpers (`fflcms2.h`), color primaries mapping (`av_csp_primaries_id_from_desc`).
- **Integration role:** Normalizes/recovers color metadata from embedded ICC profiles before color-managed stages.
- **Risks/study notes:** Invalid ICC payload returns error and can stop pipeline; cached profile pointer identity optimization assumes stable side-data buffer semantics.

## `sources/multimedia/ffmpeg/libavfilter/vf_iccgen.c`
- **Purpose:** Metadata-only filter generating and attaching ICC profiles from frame/static color metadata.
- **Key symbols/config:** options `color_primaries`, `color_trc`, `force`; defaults infer transfer from RGB/range/bit depth and primaries to BT.709 when unspecified.
- **Dependencies:** LittleCMS + FFmpeg ICC helper layer (`ff_icc_profile_generate`, `ff_icc_profile_attach`).
- **Integration role:** Ensures downstream consumers get explicit ICC side data when missing.
- **Risks/study notes:** Cached profile invalidation condition uses `prim != old && trc != old`; if only one changes, stale cache risk should be reviewed.

## `sources/multimedia/ffmpeg/libavfilter/vf_identity.c`
- **Purpose:** Implements `identity` (pixel-equality ratio) and `msad` (mean SAD-like score) between two synchronized video streams.
- **Key symbols/config:** `FFFrameSync`; per-thread score buffers; per-frame metadata output keys `lavfi.identity.*` / `lavfi.msad.*`.
- **Dependencies:** `scene_sad` backend (`ff_scene_sad_get_fn`), format support for YUV/GBR/gray, slice threading.
- **Integration role:** QA/analysis filter for regression testing and objective comparison in filter graphs.
- **Risks/study notes:** Requires matching geometry and compatible timebases; heavy per-frame metadata/logging can impact very high-FPS runs.

## `sources/multimedia/ffmpeg/libavfilter/vf_idet.c`
- **Purpose:** Interlace detector with single-frame and multi-frame classification plus repeated-field detection.
- **Key symbols/config:** thresholds (`intl_thres`, `prog_thres`, `rep_thres`), `half_life` decay, optional `analyze_interlaced_flag` mode, rolling `history`.
- **Dependencies:** `vf_idetdsp` line filter primitives; metadata-only behavior with frame flag updates.
- **Integration role:** Diagnostics/correction aid for interlacing metadata before deinterlace/encode decisions.
- **Risks/study notes:** Stateful 3-frame window adds latency and EOF edge handling complexity; flag-analysis mode temporarily overrides interlaced flags to evaluate accuracy.

## `sources/multimedia/ffmpeg/libavfilter/vf_idetdsp.c`
- **Purpose:** DSP primitives for `idet` line scoring (8-bit and 16-bit).
- **Key symbols/config:** `ff_idet_filter_line_c`, `ff_idet_filter_line_c_16bit`, `ff_idet_dsp_init`.
- **Dependencies:** optional x86 specialization hook.
- **Integration role:** Hot inner-loop abstraction enabling architecture-optimized replacements.
- **Risks/study notes:** Correctness is straightforward; performance sensitivity is high since called per line/component.

## `sources/multimedia/ffmpeg/libavfilter/vf_idetdsp.h`
- **Purpose:** Public internal header defining `IDETDSPContext` and DSP function contracts.
- **Key symbols/config:** `ff_idet_filter_func`, init APIs, C fallbacks declarations.
- **Dependencies:** consumed by `vf_idet.c` and arch backends.
- **Integration role:** Interface boundary for portable vs optimized implementations.
- **Risks/study notes:** Function signatures must stay aligned with all arch-specific implementations.

## `sources/multimedia/ffmpeg/libavfilter/vf_il.c`
- **Purpose:** Field interleave/deinterleave transformer (`il`) with separate luma/chroma/alpha modes and swap controls.
- **Key symbols/config:** `IlContext` modes (`none/interleave/deinterleave`), `interleave()` core routine, per-plane settings.
- **Dependencies:** format query excludes paletted/hwaccel formats; image line size helpers.
- **Integration role:** Utility block for interlaced workflow preparation/restructuring.
- **Risks/study notes:** Behavior depends on even/odd field assumptions (`h >> 1`); odd heights and chroma subsampling should be validated in tests.

## `sources/multimedia/ffmpeg/libavfilter/vf_interlace_vulkan.c`
- **Purpose:** Vulkan compute filter converting progressive frames into interlaced output.
- **Key symbols/config:** `InterlaceVulkanContext`; shader setup (`ff_interlace_comp_spv_*`), options `scan` (`tff/bff`) and `lowpass` (`off/linear/complex`).
- **Dependencies:** Vulkan filter framework (`vulkan_filter.h`), compute queue family, shader/descriptor pipeline helpers.
- **Integration role:** GPU-native interlacing stage inside Vulkan-only frame graphs.
- **Risks/study notes:** Operates on frame pairs (`s->cur` + incoming), so odd trailing frame is not emitted; queue/shader init failures are hard stop errors.

## `sources/multimedia/ffmpeg/libavfilter/vf_kerndeint.c`
- **Purpose:** Kernel deinterlacer using adaptive per-pixel decision between temporal reuse and spatial interpolation.
- **Key symbols/config:** options `thresh`, `map`, `order`, `sharp`, `twoway`; persistent previous-frame temp buffer.
- **Dependencies:** supports YUV420P, YUYV422, and packed RGB(A/BGR*) formats; image alloc/copy utilities.
- **Integration role:** CPU deinterlace alternative with tunable aggressiveness and debug map mode.
- **Risks/study notes:** Heavy pointer arithmetic and many neighboring taps make boundary handling fragile; only 8-bit family formats supported here.

## `sources/multimedia/ffmpeg/libavfilter/vf_lagfun.c`
- **Purpose:** Temporal “persistence” effect by decaying historical brighter values (`old = max(cur, old*decay)`), optionally per selected planes.
- **Key symbols/config:** `LagfunContext`; macro-generated kernels for 8/16/float and disabled pass-through variants; `decay`, `planes`.
- **Dependencies:** broad planar YUV/GBR/gray including float formats; slice threading.
- **Integration role:** Stateful per-frame effect filter used for trails/afterglow style processing.
- **Risks/study notes:** Stores full-frame float history per plane (memory-heavy at high resolution); stateful behavior means seeking/reset semantics matter for deterministic outputs.

