# Research: sources/multimedia/ffmpeg/libavfilter/vf_chromaber_vulkan.c

Source group: `group-023508-c189f4d3a558`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `vf_blockdetect.c`
- **Purpose:** Metadata-only no-reference blockiness estimator (`blockdetect`) based on periodic edge-strength spikes, intended to detect blocking artifacts in compressed/scaled video.
- **Key symbols/config:** `BLKContext`; options `period_min`, `period_max`, `planes`; per-frame key `lavfi.block`; end-of-run log `block mean`.
- **Core algorithm:** `calculate_blockiness()` computes normalized local gradients horizontally/vertically, scans candidate periods, and uses block/non-block ratio maxima as the score.
- **Dependencies:** FFmpeg filter core (`filters.h`, `video.h`), pixel format descriptors (`pixdesc`), allocation helpers (`mem`), option system.
- **Integration role:** Pass-through video frame with attached metadata (`AVFILTER_FLAG_METADATA_ONLY`), useful for QC/monitoring pipelines and downstream decision logic.
- **Risks/notes:** Single reusable `gradients` buffer sized to full luma frame; chroma planes reuse it with smaller `w/h` (safe by indexing), but score stability depends strongly on period bounds and content type (textures/lines can mimic blocking).

## `vf_blurdetect.c`
- **Purpose:** Metadata-only no-reference blur metric (`blurdetect`) using edge detection and edge-width analysis.
- **Key symbols/config:** `BLRContext`; options `high`, `low`, `radius`, `block_pct`, `block_width`, `block_height`, `planes`; metadata key `lavfi.blur`; aggregate `blur mean`.
- **Core algorithm:** Gaussian blur -> Sobel gradients/directions -> non-maximum suppression -> double-threshold edges; `edge_width()` measures local maxima span along edge direction; pooled by block and percentile (`block_pct`).
- **Dependencies:** `edge_common.h` routines (`ff_gaussian_blur_8`, `ff_sobel_8`, `ff_non_maximum_suppression`, `ff_double_threshold`), qsort (`AV_QSORT`), filter framework.
- **Integration role:** Quality-analysis stage that emits per-frame blur estimates without altering pixel data.
- **Risks/notes:** `calculate_blur()` divides by `blkcnt` after pooling; relies on having enough qualifying edge blocks. Very smooth or edge-poor content can stress metric robustness.

## `vf_bm3d.c`
- **Purpose:** Full BM3D denoiser (`bm3d`) with basic hard-threshold mode and final Wiener mode; supports optional reference stream for final estimation.
- **Key symbols/config:** `BM3DContext`, per-thread `SliceContext`; options `sigma`, `block`, `bstep`, `group`, `range`, `mstep`, `thmse`, `hdthr`, `estim` (`basic|final`), `ref`, `planes`.
- **Core algorithm:** Block matching by SSD in search window, 2D DCT per patch + 1D group transform, coefficient shrinkage (hard/Wiener), inverse transforms, weighted aggregation via `num/den`.
- **Dependencies:** Transform API (`libavutil/tx.h`), framesync for dual-input mode, slice threading (`ff_filter_execute`), pixel-format/depth plumbing.
- **Integration role:** Heavy restoration filter in denoise pipelines; can operate single-input (self-reference) or dual-input (external/basic estimate reference).
- **Risks/notes:** High memory/CPU cost per thread (`num/den`, transform buffers, search tables). Parameter combinations (`group_size`, `range`, `block_size`) strongly affect runtime and artifacts. Numeric stability guarded (e.g., Wiener denominator floor).

## `vf_boxblur.c`
- **Purpose:** Classic separable box blur (`boxblur`) with independent luma/chroma/alpha radius and iteration power.
- **Key symbols/config:** `BoxBlurContext`; options aliases (`lr/lp`, `cr/cp`, `ar/ap`); `ff_boxblur_eval_filter_params` computes per-plane radii/powers.
- **Core algorithm:** Efficient sliding-window 1D box filter (`blur8/blur16`) applied horizontally then vertically; repeated `power` times via temp buffers.
- **Dependencies:** `boxblur.h` parameter evaluator, format negotiation (planar/non-HW), AVFrame buffer/copy utilities.
- **Integration role:** General-purpose softening stage; timeline-generic and supports broad planar formats/depths.
- **Risks/notes:** Temp buffers sized `2*max(w,h)` only for line operations (intentional). Edge handling uses mirrored indexing logic in incremental blur loops; correctness sensitive to radius math.

## `vf_bwdif.c`
- **Purpose:** CPU Bob-Weaver deinterlacer (`bwdif`) built on YADIF frame-management and BWDIF DSP kernels.
- **Key symbols/config:** `BWDIFContext` (`YADIFContext` + `BWDIFDSPContext`); options inherited from YADIF style: `mode`, `parity`, `deint`.
- **Core algorithm:** For interpolated lines, chooses among `filter_edge`, `filter_intra`, `filter_line`, `filter_line3` based on field phase and boundary conditions; copies untouched field lines directly.
- **Dependencies:** `yadif.h` control flow (`ff_yadif_filter_frame`, `ff_yadif_request_frame`), `bwdifdsp.h` SIMD-optimized line filters, slice threading.
- **Integration role:** Software deinterlace path for many YUV/GBR/GRAY formats and bit depths.
- **Risks/notes:** Boundary condition logic is dense; small-frame guardrails reject undersized chroma planes. Performance/quality depend on DSP backend availability (`filter_line3` fast path).

## `vf_bwdif_cuda.c`
- **Purpose:** CUDA hardware-frame implementation of BWDIF deinterlacing (`bwdif_cuda`) using PTX kernels.
- **Key symbols/config:** `DeintCUDAContext`; CUDA module/functions (`bwdif_uchar`, `bwdif_uchar2`, `bwdif_ushort`, `bwdif_ushort2`); YADIF options reused.
- **Core flow:** Validates CUDA hwframes input, creates output hwframe context, loads PTX module/functions, launches per-plane kernels with texture objects for `prev/cur/next`.
- **Dependencies:** CUDA hwcontext internals, `cuda/load_helper.h`, YADIF timing/state machine, FFmpeg HW frame APIs.
- **Integration role:** GPU deinterlace in CUDA pipelines, preserving hardware-frame residency.
- **Risks/notes:** Requires strict hwframe context setup; unsupported pixel packing (>2-byte samples or >2 channels) errors out. Resource lifecycle (texture objects/module/context push-pop) is critical.

## `vf_bwdif_cuda.cu`
- **Purpose:** CUDA kernel implementation of BWDIF interpolation logic used by `vf_bwdif_cuda.c`.
- **Key symbols/config:** Coefficient tables `coef_lf/hf/sp`; templated helpers `filter_intra`, `filter`; kernels `bwdif_uchar`, `bwdif_ushort`, `bwdif_uchar2`, `bwdif_ushort2`.
- **Core algorithm:** Per-pixel field-aware interpolation using temporal/spatial predictors, motion-adaptive clamping, and optional intra-only path for end field.
- **Dependencies:** CUDA texture fetch (`tex2D`), vector types (`uchar2/ushort2`), host-side launch parameters from C wrapper.
- **Integration role:** Compute core for CUDA deinterlacer, handling 1-channel and 2-channel packed variants.
- **Risks/notes:** Uses neighbor accesses up to ±4 lines; correctness relies on texture addressing behavior and caller-provided valid extents.

## `vf_bwdif_vulkan.c`
- **Purpose:** Vulkan compute variant of BWDIF (`bwdif_vulkan`) using SPIR-V shader and YADIF orchestration.
- **Key symbols/config:** `BWDIFVulkanContext`; push constants `BWDIFParameters` (`parity`, `tff`, `current_field`); shader blob `ff_bwdif_comp_spv_data`.
- **Core flow:** Initializes Vulkan filter context, compute queue, exec pool, descriptor sets for `prev/cur/next/dst`, dispatches compute per frame via `ff_vk_filter_process_Nin`.
- **Dependencies:** `vulkan_filter.h` abstraction, YADIF frame sequencing, HW frames (Vulkan-only input/output).
- **Integration role:** Hardware deinterlacing path for Vulkan graphs with internal timeline support.
- **Risks/notes:** Strict hardware-frame prerequisites and minimum plane dimensions; shader/runtime mismatch or queue-family limits will fail init.

## `vf_cas.c`
- **Purpose:** Contrast Adaptive Sharpen filter (`cas`) for 8/9/10/12/14/16-bit planar formats.
- **Key symbols/config:** `CASContext`; options `strength` (runtime), `planes`; per-depth workers `cas_slice8` / `cas_slice16`.
- **Core algorithm:** For each pixel, computes local min/max envelope from 3x3 neighborhood, derives adaptive amplification, blends cardinal neighbors with center.
- **Dependencies:** Frame threading (`ff_filter_execute`), image plane copy for unselected planes, pixdesc depth/chroma geometry.
- **Integration role:** Sharpening stage in enhancement pipelines with per-plane control.
- **Risks/notes:** Formula uses division by `mx`; local zero cases depend on floating behavior/clipping path. Strong settings can accentuate ringing/noise.

## `vf_ccrepack.c`
- **Purpose:** Repack CEA-708 closed-caption metadata timing/grouping (`ccrepack`) to correct bad `cc_count`/padding behavior.
- **Key symbols/config:** `CCRepackContext` with `CCFifo`; init via `ff_ccfifo_init(frame_rate)`, per-frame `ff_ccfifo_extract` + `ff_ccfifo_inject`.
- **Dependencies:** `ccfifo.h`, filter/video framework, frame-rate from `FilterLink`.
- **Integration role:** Metadata conditioning pass for broadcast/transport compliance before mux/output.
- **Risks/notes:** Behavior is frame-rate dependent; wrong upstream frame-rate metadata can produce incorrect repacking cadence.

## `vf_chromaber_vulkan.c`
- **Purpose:** Vulkan chromatic aberration effect (`chromaber_vulkan`) by shifting sampled chroma distortion.
- **Key symbols/config:** `ChromaticAberrationVulkanContext`; options `dist_x`, `dist_y` (normalized to multipliers around 1.0); sampler + compute shader SPIR-V.
- **Core flow:** Initializes compute resources once, dispatches single-input/single-output Vulkan compute pass with push constants.
- **Dependencies:** Vulkan filter helpers (`ff_vk_filter_*`), sampler creation, shader registration/execution framework.
- **Integration role:** GPU effect filter in Vulkan pipelines; keeps data on device.
- **Risks/notes:** Initialization deferred until first frame; option normalization mutates stored values (reconfiguration expectations should account for that).

## `vf_chromakey.c`
- **Purpose:** CPU chroma key and chroma hold filters (`chromakey`, `chromahold`) operating in YUV space, including high bit-depth support.
- **Key symbols/config:** `ChromakeyContext`; options `color`, `similarity`, `blend`, `yuv`; dual behavior selected by filter name; runtime `process_command` reconfigures key parameters.
- **Core algorithms:**  
  - `chromakey`: computes neighborhood-average UV distance and writes alpha plane (soft/hard threshold).  
  - `chromahold`: desaturates keyed chroma toward neutral midpoint instead of alpha manipulation.
- **Dependencies:** pixel descriptors/subsampling math, threaded slice execution, AV option color parsing.
- **Integration role:** Keying/compositing prep (`chromakey`) and selective color suppression (`chromahold`) in software pipelines.
- **Risks/notes:** 3x3 neighborhood sampling with boundary skips can bias edges; output alpha mode forced to straight for `chromakey`.

## `vf_chromakey_cuda.c`
- **Purpose:** CUDA-accelerated chroma keying (`chromakey_cuda`) converting supported CUDA input surfaces to YUVA420P output with generated alpha.
- **Key symbols/config:** `ChromakeyCUDAContext`; supported SW formats `{YUV420P, NV12, YUVA420P}`; options mirror CPU (`color/similarity/blend/yuv`); kernels `Process_uchar` and `Process_uchar2`.
- **Core flow:** Validates hwframe input, derives plane/channel metadata, sets output hwframe context, loads PTX functions, runs CUDA kernel using texture objects.
- **Dependencies:** CUDA hwcontext internals, FFmpeg HW frame APIs, PTX loader helper.
- **Integration role:** Device-side keying stage for CUDA workflows, outputting alpha-enabled frames for compositing.
- **Risks/notes:** Format support is intentionally narrow; output forced to YUVA420P. CUDA context push/pop and texture object lifecycle must remain balanced on all error paths.

## `vf_chromakey_cuda.cu`
- **Purpose:** CUDA kernel logic for `chromakey_cuda`, including UV-neighborhood comparison and alpha generation.
- **Key symbols/config:** `change_alpha_channel()`; kernels `Process_uchar` (separate U/V) and `Process_uchar2` (packed UV/NV12-like).
- **Core algorithm:** Samples 3x3 UV neighborhood, computes average distance to key color, applies soft/hard threshold to alpha, writes expanded alpha over luma-resolution region.
- **Dependencies:** CUDA textures (`tex2D<float/float2>`), vector helpers.
- **Integration role:** Compute backend for GPU chromakey filter.
- **Risks/notes:** Assumes integer resize ratio `width/width_uv` for alpha fill; behavior tied to 4:2:0-style layouts. Comment typo (`alpahc`) indicates minor docs quality issue only.

## `vf_chromanr.c`
- **Purpose:** Chrominance noise reduction (`chromanr`) by neighborhood averaging of U/V conditioned on YUV distance thresholds.
- **Key symbols/config:** `ChromaNRContext`; options `thres`, `threy/threu/threv`, `sizew/sizeh`, `stepw/steph`, `distance` (`manhattan|euclidean`); runtime-adjustable.
- **Core algorithm:** Copies luma/alpha untouched; for each chroma sample, scans local patch and accumulates neighboring U/V if within threshold criteria; supports base and “extra constrained” threshold variants.
- **Dependencies:** macro-generated slice implementations for 8/16-bit and distance modes, threaded execution, pixdesc/chroma subsampling utilities.
- **Integration role:** Postprocess denoise targeting chroma channels while preserving luminance detail.
- **Risks/notes:** Computationally expensive with large window/low step settings. Threshold scaling by bit depth is critical for predictable behavior.

## `vf_chromashift.c`
- **Purpose:** Channel-shift effects: `chromashift` for YUV chroma planes and `rgbashift` for planar RGB(A) channels.
- **Key symbols/config:** `ChromaShiftContext`; YUV options `cbh/cbv/crh/crv`; RGBA options `rh/rv/gh/gv/bh/bv/ah/av`; `edge` mode `smear|wrap`; runtime command support.
- **Core algorithm:** Slice functions (macro-generated for 8/16-bit) remap source sample coordinates per channel with either clamped (`smear`) or modulo (`wrap`) boundary behavior.
- **Dependencies:** pixdesc geometry, linesize helpers, threaded filter execution.
- **Integration role:** Stylization/registration-correction effect stage, with separate filter registrations for YUV vs planar RGB paths.
- **Risks/notes:** Large shifts are permitted and depend heavily on edge mode; in `chromashift` luma is copied unchanged while only chroma is shifted.

