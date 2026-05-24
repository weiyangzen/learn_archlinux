# Research: sources/multimedia/ffmpeg/libavfilter/vf_blackdetect_vulkan.c

Source group: `group-023507-340bc0daeb1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_amf_common.c`
- **Purpose:** Shared AMF GPU-filter glue for FFmpeg video filters: init/uninit, format negotiation, HW frame context setup, AVFrame↔AMFSurface conversion, and per-frame submit/query pipeline.
- **Key symbols/config:** `amf_filter_init`, `amf_filter_filter_frame`, `amf_init_filter_config`, `amf_avframe_to_amfsurface`, `amf_amfsurface_to_avframe`; handles `format_str=="same"`, scale expressions, SAR reset, HDR/color metadata propagation.
- **Dependencies:** FFmpeg filter core (`avfilter`, `formats`, `scale_eval`), AMF SDK (`AMFComponent`, `AMFSurface`), HW contexts (`hwcontext_amf`, DX11/DX9 paths behind `CONFIG_D3D11VA`/`CONFIG_DXVA2`).
- **Integration role:** Reused by AMF-backed filters to unify device derivation (from input HW frames / explicit hw_device_ctx / local AMF device), output HW frames allocation, and AMF component I/O.
- **Risks/study notes:** Complex lifetime management (Acquire/Release + AVBuffer wrappers) is error-prone; `amf_setup_input_output_formats()` appears to ignore `input_pix_fmts` and builds both sides from `output_pix_fmts`; mixed driver-era HDR/color properties can diverge; crop handling has special duplicate path when offset crop equals output size.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_amf_common.h`
- **Purpose:** Public shared declarations/state for AMF filter helpers.
- **Key symbols/config:** `AMFFilterContext` (dimensions, colorspace/range/TRC/primaries, scaler params, expressions, AMF component/device/frame refs, HDR metadata pointers).
- **Dependencies:** AMF core/component headers, FFmpeg hwcontext AMF, mastering/light metadata structs.
- **Integration role:** Central per-filter private struct used by multiple AMF filters for consistent option/state wiring.
- **Risks/study notes:** Context carries many loosely-related fields (conversion + scaler + HDR), so call-order assumptions matter; ensure `uninit` always runs to release external GPU objects.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_amplify.c`
- **Purpose:** Temporal change amplifier: compares center frame to local temporal average and boosts deviations inside threshold/tolerance bounds.
- **Key symbols/config:** `AmplifyContext`, macro `AMPLIFY_SLICE`, options `radius/factor/threshold/tolerance/low/high/planes`; ring buffer `frames[]` of `2*radius+1`.
- **Dependencies:** FFmpeg frame/thread helpers, pixel format descriptors, large planar format whitelist incl. float formats.
- **Integration role:** Timeline-internal single-input filter; delays output until temporal window is filled; slice-threaded per plane.
- **Risks/study notes:** Startup latency by `radius`; disabled path clones center frame but adjusts `pts` from oldest buffered frame (important for sync reasoning); integer `sum` type in macro depends on selected `stype`.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_aspect.c`
- **Purpose:** Implements `setdar` and `setsar` metadata-only aspect-ratio filters.
- **Key symbols/config:** `AspectContext`, `get_aspect_ratio()` expression parser (`w,h,a,dar,sar,hsub,vsub`), `setdar_config_props`, `setsar_config_props`.
- **Dependencies:** `libavutil/eval`, `parseutils`, rational math helpers.
- **Integration role:** Adjusts `sample_aspect_ratio` on link/frame metadata without touching pixel data.
- **Risks/study notes:** Expression fallback to ratio parsing can hide user mistakes; large ratios depend on `max`; no pixel rescale occurs, only signaling.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_atadenoise.c`
- **Purpose:** Adaptive Temporal Averaging Denoiser (ATA) with threshold-gated temporal accumulation.
- **Key symbols/config:** `ATADenoiseContext`, bufqueue size/radius/mid, two algorithm modes (`PARALLEL`/`SERIAL`), weighted vs unweighted row kernels (`fweight_row*` / `filter_row*`), runtime-reconfigurable options.
- **Dependencies:** `bufferqueue.h`, `atadenoise.h` DSP dispatch, optional x86 asm init.
- **Integration role:** Maintains temporal window queue, emits denoised center frame once queue is primed, handles EOF draining via `request_frame`.
- **Risks/study notes:** Option-name reuse (`s`, `p`) is easy to misread; temporal buffering increases memory/latency; reconfig via `process_command` recalculates thresholds/weights and DSP pointers.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_avgblur.c`
- **Purpose:** CPU average blur (box average) over configurable horizontal/vertical radii.
- **Key symbols/config:** `AverageBlurContext`, sliding-column-sum kernels (`FILTER(...)` macros), LUT-based fast division fallback to slow division when LUT range exceeded.
- **Dependencies:** imgutils/pixdesc, FFmpeg filter framework; broad planar format support.
- **Integration role:** Per-plane blur in single pass per frame; plane mask controls selective filtering.
- **Risks/study notes:** Memory sized using max radius assumptions (1024); large radius/high bit depth can trigger slow divide path; not slice-threaded in this implementation.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_avgblur_opencl.c`
- **Purpose:** OpenCL implementation of `avgblur_opencl` and `boxblur_opencl`.
- **Key symbols/config:** `AverageBlurOpenCLContext`, kernels `avgblur_horiz/avgblur_vert`, per-plane radius/power setup; shared path with boxblur parameter evaluator.
- **Dependencies:** FFmpeg OpenCL framework (`opencl.h`, `opencl_source.h`), `boxblur.h`, OpenCL runtime APIs.
- **Integration role:** HW-frame aware OpenCL filter on `AV_PIX_FMT_OPENCL`; allocates output + intermediate images and runs separable horizontal/vertical passes.
- **Risks/study notes:** Repeated `strcmp(filter->name, ...)` in hot path; uses legacy `clCreateCommandQueue`; failure path calls `clFinish` even when queue may be null-initialization edge case to audit.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_avgblur_vulkan.c`
- **Purpose:** Vulkan compute avgblur filter for `AV_PIX_FMT_VULKAN`.
- **Key symbols/config:** `AvgBlurVulkanContext`, push constants (`filter_norm`, `filter_len`, `planes`), SPIR-V shader `ff_avgblur_comp_spv_*`.
- **Dependencies:** FFmpeg Vulkan filter abstraction (`vulkan_filter.h`), exec pool + shader registration helpers.
- **Integration role:** Initializes compute pipeline once, then dispatches per-frame via `ff_vk_filter_process_simple`.
- **Risks/study notes:** `size_x/size_y` interpreted as radius-like values (`filter_len=size-1`) so CLI semantics should be verified; normalization is uniform across planes.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_backgroundkey.c`
- **Purpose:** Converts static background to alpha by comparing current frame against evolving background model.
- **Key symbols/config:** `BackgroundkeyContext`, 8/16-bit slice funcs, options `threshold/similarity/blend`; per-thread diff sums decide background refresh.
- **Dependencies:** planar YUVA/GBRAP formats, FFmpeg slice threading.
- **Integration role:** Needs writable input; writes alpha plane in-place and occasionally updates stored background frame when scene change sum exceeds threshold.
- **Risks/study notes:** First frame bootstraps background; aggressive thresholds can cause frequent background replacement (ghosting/flicker); assumes YUV-style 3-color diff even for GBRAP formats.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_bbox.c`
- **Purpose:** Detects luminance bounding box of non-background pixels and emits metadata/logging.
- **Key symbols/config:** `BBoxContext(min_val, depth)`, `ff_calculate_bounding_box`, metadata keys `lavfi.bbox.*`.
- **Dependencies:** `bbox.h` helper, timestamp logging utils.
- **Integration role:** Metadata-only analysis filter; passes frame unchanged.
- **Risks/study notes:** Uses only plane 0; meaning of “foreground” depends on input luma interpretation and `min_val`.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_bilateral.c`
- **Purpose:** CPU bilateral filter with separable recursive approximation.
- **Key symbols/config:** `BilateralContext`, parameters `sigmaS/sigmaR/planes`, `range_table`, three-stage threaded passes (`bilateralh`, `bilateralv`, output quantization).
- **Dependencies:** float work buffers per plane, pixdesc geometry, slice threading.
- **Integration role:** In-place if writable, else allocates output; supports many planar integer formats.
- **Risks/study notes:** Significant memory footprint per plane (multiple float maps/lines); `sigmaR==0` would create division by zero in `config_params`; allocation failure mid-loop can leak prior plane buffers until `uninit`.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_bilateral_cuda.c`
- **Purpose:** CUDA-accelerated bilateral filter wrapper (host-side setup + kernel launch).
- **Key symbols/config:** `CUDABilateralContext`, supported SW formats `{YUV420P,NV12,YUV444P}`, options `sigmaS/sigmaR/window_size`, kernel symbols `Process_uchar`/`Process_uchar2`.
- **Dependencies:** FFmpeg CUDA hwcontext internals, PTX loader (`ff_cuda_load_module`), CUDA texture objects.
- **Integration role:** Requires CUDA HW frames input; reuses input hwframes ctx for output; builds textures for each plane and launches one kernel over luma grid.
- **Risks/study notes:** 8-bit-only processing path implied by kernel names/types; some fail paths in `cuda_bilateral_filter_frame` may leave pushed CUDA context if errors occur before pop; potential UV write races stem from kernel design (see `.cu`).

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_bilateral_cuda.cu`
- **Purpose:** Device kernels implementing bilateral filtering for planar YUV and NV12.
- **Key symbols/config:** `calculate_w`, `apply_biltaeral` (typo in name), kernels `Process_uchar` (planar) and `Process_uchar2` (NV12).
- **Dependencies:** CUDA texture fetches (`tex2D`), vector helper ops.
- **Integration role:** Consumed as PTX by `vf_bilateral_cuda.c`; each output luma pixel computes weighted neighborhood in YUV space.
- **Risks/study notes:** Writes UV from every luma thread (`x/channel_ratio`, `y/channel_ratio`) causing many threads to store same UV location (data race / nondeterminism); O(window²) per pixel can be very expensive for large windows.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_bitplanenoise.c`
- **Purpose:** Measures noise characteristics of a selected bitplane and optionally outputs a noisy-pixel mask.
- **Key symbols/config:** `BPNContext(bitplane, filter)`, macro `CHECK_BIT`, metadata key `lavfi.bitplanenoise.<plane>.<bitplane>`.
- **Dependencies:** planar 8–16-bit YUV/GBR/GRAY formats.
- **Integration role:** Analysis filter that can either annotate original frame or emit visualization mask.
- **Risks/study notes:** Edge handling is explicit and asymmetric; interpretation metric `1 - 2*abs(stats-0.5)` is non-obvious and should be documented in downstream tooling.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blackdetect.c`
- **Purpose:** Detects black intervals over time with duration thresholding.
- **Key symbols/config:** `BlackDetectContext`, thresholds `pixel_black_th` + `picture_black_ratio_th`, interval tracking `black_start/black_end`, per-thread counters and function pointer `ff_blackdetect_fn`.
- **Dependencies:** `vf_blackdetect.h` for depth-specific pixel count function, timestamp utils, format query logic.
- **Integration role:** Metadata/logging analysis filter; supports alpha-based detection option and many YUV/gray formats.
- **Risks/study notes:** End timestamp at teardown uses last pts without frame duration correction (explicit FIXME); full-vs-limited range threshold mapping is critical to correctness.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blackdetect.h`
- **Purpose:** Shared black-pixel counting function type and dispatch helpers (C + arch-optimized backends).
- **Key symbols/config:** `ff_blackdetect_fn`, `count_pixels8_c`, `count_pixels16_c`, `ff_blackdetect_get_fn(depth)` with RISCV/X86 hooks.
- **Dependencies:** `config.h` arch macros.
- **Integration role:** Lightweight performance abstraction used by blackdetect CPU implementation.
- **Risks/study notes:** Non-8-bit depths all route to 16-bit counter path; ensure stride/alignment assumptions match input plane packing.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blackdetect_vulkan.c`
- **Purpose:** Vulkan GPU implementation of black interval detection.
- **Key symbols/config:** `BlackDetectVulkanContext`, compute shader + storage buffer reduction (`BlackDetectBuf` with `SLICES=16`), push threshold scalar.
- **Dependencies:** Vulkan filter helpers, mapped host-visible reduction buffer pool, timestamp utilities.
- **Integration role:** HW-frame-aware metadata-only detector on `AV_PIX_FMT_VULKAN`; dispatches compute, reads summed black pixels back on host, updates interval metadata.
- **Risks/study notes:** Requires planar non-RGB input; host-visible buffer synchronization/barriers are correctness-sensitive; uses cached `last_pts` in uninit to safely close trailing black interval.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blackframe.c`
- **Purpose:** Legacy per-frame blackness detector (percentage threshold).
- **Key symbols/config:** `BlackFrameContext` with `bamount/bthresh`, atomic `nblack`, metadata key `lavfi.blackframe.pblack`.
- **Dependencies:** slice threading + atomics for parallel luma counting.
- **Integration role:** Metadata-only detector for scene-transition style black frames, logs frame index and keyframe distance.
- **Risks/study notes:** 8-bit luma-plane threshold only; narrower format support than `blackdetect`; reports single-frame statistics rather than intervals.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blend.c`
- **Purpose:** Software `blend` (2-input) and `tblend` (temporal successive-frame) filters with many modes/expressions.
- **Key symbols/config:** `BlendContext`, per-plane `FilterParams`, huge mode enum option table, expression evaluator variables (`X,Y,W,H,SW,SH,T,N,A/B/TOP/BOTTOM`), framesync for dual input.
- **Dependencies:** `blend.h`, generated blend init (`vf_blend_init.h`), `framesync`, FFmpeg threading/expression engine.
- **Integration role:** Core compositing filter family; supports per-component modes/opacities and runtime command updates.
- **Risks/study notes:** Expression parsing per thread per plane can be costly/fragile; `tblend` buffers previous frame and drops first output by design; matching dimensions are mandatory for dual-input path.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blend_init.h`
- **Purpose:** Compile-time generation and dispatch of per-depth blend mode functions.
- **Key symbols/config:** Includes `blend_modes.c` for depths 8/9/10/12/14/16/32; `ff_blend_init()` chooses function pointers and applies opacity short-circuit copies.
- **Dependencies:** `blend.h`, optional x86 asm override `ff_blend_init_x86`.
- **Integration role:** Performance-critical function table initializer used by CPU blend/tblend.
- **Risks/study notes:** Macro-heavy code is hard to audit; correctness depends on depth-specific symbol generation matching option semantics across all modes.

## FILE: `sources/multimedia/ffmpeg/libavfilter/vf_blend_vulkan.c`
- **Purpose:** Vulkan 2-input blend filter paralleling CPU blend mode/opacities.
- **Key symbols/config:** `BlendVulkanContext`, push constants `FilterParamsVulkan{opacity[4],mode[4]}`, framesync dual-input event callback.
- **Dependencies:** Vulkan filter framework, `blend.h` mode constants, framesync.
- **Integration role:** HW-frame-aware alternative to CPU `blend`; validates matching top/bottom dimensions and same sw format before first dispatch.
- **Risks/study notes:** No expression mode support here (mode/opacities only); runtime option changes depend on `process_command` + push-constant refresh path.

