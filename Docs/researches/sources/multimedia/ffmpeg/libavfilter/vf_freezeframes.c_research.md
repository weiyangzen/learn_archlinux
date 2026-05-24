# Research: sources/multimedia/ffmpeg/libavfilter/vf_freezeframes.c

Source group: `group-023515-e69ed68f9e32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_fps.c`
- Purpose: Enforces a constant output FPS by duplicating/dropping frames based on timestamp progression.
- Important symbols/configuration: `FPSContext`, options `fps`, `start_time`, `round`, `eof_action`; `frames[2]` buffer and `next_pts` drive cadence.
- Dependencies: `av_expr_parse_and_eval` (FPS expression), timestamp rescaling utilities, `ccfifo` for closed captions.
- Integration role: Standard single-input video filter (`activate` loop) that negotiates output `frame_rate`/`time_base` and forwards status.
- Risks: Timestamp edge cases (`AV_NOPTS_VALUE`, discontinuities, start-time rounding) can cause unexpected drops/dups; EOF behavior differs with `pass` vs `round`.
- Study notes: Core logic is in `write_frame()` conditions; inspect how CC extraction/injection avoids caption duplication on duplicated video frames.

### `sources/multimedia/ffmpeg/libavfilter/vf_framepack.c`
- Purpose: Packs left/right stereo views into one stream (side-by-side, top-bottom, interleaved lines/columns, or frame sequence).
- Important symbols/configuration: `FramepackContext`, `format` option (`sbs`, `tab`, `frameseq`, `lines`, `columns`), `input_views[2]`.
- Dependencies: Pixel format descriptors and `av_image_copy2`; stereo side-data (`AVStereo3D`).
- Integration role: Two-input synchronizing video filter; validates matching geometry/timebase/framerate and emits packed output with stereo metadata.
- Risks: Interleaved chroma handling uses averaging for subsampled planes; mismatched input timing/size hard-fails.
- Study notes: `try_push_frame()` splits behavior into spatial packing vs frame-sequence timestamp rewrite.

### `sources/multimedia/ffmpeg/libavfilter/vf_framerate.c`
- Purpose: Frame rate conversion with interpolation and optional scene-change detection.
- Important symbols/configuration: `FrameRateContext` options `fps`, `interp_start`, `interp_end`, `scene`, `flags=scd`; frames `f0/f1/work`, `delta`, `start_pts`.
- Dependencies: `scene_sad` function dispatch by bit depth, slice-threaded blending, arch-specific blend init (`ff_framerate_init_x86`).
- Integration role: Single-input timing-transform filter; generates synthetic in-between frames or selects source frames.
- Risks: Assumes progressive content; interlaced warning only. PTS anomalies (same/decreasing PTS) are dropped/reset; non-exact timebase conversion can drift.
- Study notes: `process_work_frame()` is the decision center for clone vs blend vs flush behavior.

### `sources/multimedia/ffmpeg/libavfilter/vf_framestep.c`
- Purpose: Keeps every Nth frame, drops the rest.
- Important symbols/configuration: `FrameStepContext.frame_step`, option `step`; output frame rate divided by step.
- Dependencies: Minimal (`ff_filter_link`, frame counter from `FilterLink`).
- Integration role: Lightweight decimation filter with direct `filter_frame` callback.
- Risks: Selection is count-based (`frame_count_out % step`), not timestamp-based; can desync with irregular input cadence.
- Study notes: Good baseline example of metadata-only/simple timeline-safe filter implementation.

### `sources/multimedia/ffmpeg/libavfilter/vf_frc_amf.c`
- Purpose: Hardware frame rate conversion via AMD AMF FRC component.
- Important symbols/configuration: `AMFFRCFilterContext`; options for `engine_type`, `enable`, `fallback_mode`, `profile`, `mv_search_mode`, `use_future_frame`.
- Dependencies: AMF runtime (`AMF/components/FRC.h`), shared AMF filter helpers (`vf_amf_common.h`), HW frame context.
- Integration role: HW-device filter converting AVFrames to AMF surfaces, querying multiple outputs per input.
- Risks: Runtime property toggling (`enable`) and dynamic framerate changes can stress downstream assumptions; AMF property set failures are warnings.
- Study notes: `amf_frc_filter_avframe()` shows the full submit/query loop and per-output `pts`/`duration` handling.

### `sources/multimedia/ffmpeg/libavfilter/vf_freezedetect.c`
- Purpose: Detects frozen video periods and annotates frames with metadata.
- Important symbols/configuration: `noise` threshold (`n`), minimum freeze `duration` (`d`), `reference_frame` and frame index/time tracking.
- Dependencies: `scene_sad` per bit depth, timestamp helpers (`av_ts2timestr`), metadata dictionary APIs.
- Integration role: Pass-through metadata filter; emits `lavfi.freezedetect.freeze_start/duration/end`.
- Risks: Duration fallback to frame-count estimation when PTS is missing/discontinuous can be less accurate.
- Study notes: Freeze decision is MAFD-like (`sad/count/(1<<bitdepth) <= noise`) across active planes.

### `sources/multimedia/ffmpeg/libavfilter/vf_freezeframes.c`
- Purpose: Replaces a frame range in source stream with a chosen frame from second input.
- Important symbols/configuration: `first`, `last`, `replace`; cached `replace_frame`.
- Dependencies: Dual-input activate scheduling, frame counters from `FilterLink`.
- Integration role: Two-input compositor-like utility with source timing preserved (`pts` of dropped frame copied onto replacement clone).
- Risks: Replace point is frame-count-based, not PTS-based; if replace stream never hits target index, no freezing occurs.
- Study notes: `drop`/`replace` booleans define state machine; downstream sees unchanged geometry/timebase.

### `sources/multimedia/ffmpeg/libavfilter/vf_frei0r.c`
- Purpose: Dynamic wrapper for frei0r plugins (filter and source variants).
- Important symbols/configuration: `Frei0rContext`, options `filter_name`, `filter_params`; runtime `process_command` reapplies params.
- Dependencies: Dynamic loading (`dlopen/dlsym`), frei0r API symbols, environment/path lookup (`FREI0R_PATH`, HOME, system dirs).
- Integration role: Bridges external plugin ABI into FFmpeg filter graph; supports both effect (`frei0r`) and generator (`frei0r_src`).
- Risks: Runtime/plugin ABI mismatch, missing symbols, unsafe/invalid parameter strings; loaded module path trust implications.
- Study notes: `set_param()` supports typed parsing (bool/double/color/position/string) and is key for robust plugin control.

### `sources/multimedia/ffmpeg/libavfilter/vf_fspp.c`
- Purpose: Fast Simple Post-Processing (deblocking/denoising style) based on FDCT/IDCT thresholding with QP awareness.
- Important symbols/configuration: `FSPPContext` options `quality`, `qp`, `strength`, `use_bframe_qp`; threshold matrices and DSP hooks.
- Dependencies: `vf_fsppdsp` primitives, QP extraction (`ff_qp_table_extract`, `ff_norm_qscale`), MMX cleanup (`emms_c`).
- Integration role: Single-input spatial postprocess filter, optionally in-place if writable/aligned.
- Risks: Heavy math/hotspots; behavior strongly depends on QP availability/type; alignment/multiple-of-8 paths differ.
- Study notes: The `filter()` inner loop uses cyclic block buffers and is performance-critical.

### `sources/multimedia/ffmpeg/libavfilter/vf_fsppdsp.c`
- Purpose: C DSP backend for FSPP transforms, thresholding, and slice storage.
- Important symbols/configuration: `ff_store_slice_c`, `ff_store_slice2_c`, `ff_mul_thrmat_c`, `ff_column_fidct_c`, `ff_row_idct_c`, `ff_row_fdct_c`, dither table.
- Dependencies: Fixed-point math macros, clipping helpers.
- Integration role: Algorithm kernel layer used via function pointers from `FSPPDSPContext`.
- Risks: Fixed-point overflow/precision sensitivity; comments indicate historical shortcut concerns and hotspot code paths.
- Study notes: Column/row split DCT/IDCT is central for throughput; compare with x86 optimized variants for correctness/perf parity.

### `sources/multimedia/ffmpeg/libavfilter/vf_fsppdsp.h`
- Purpose: Public internal interface for FSPP DSP dispatch.
- Important symbols/configuration: `FSPPDSPContext` function-pointer table and `ff_fsppdsp_init()` default C + x86 override.
- Dependencies: `config.h` arch flags, symbol visibility macros.
- Integration role: Abstraction boundary enabling architecture-specific acceleration without changing `vf_fspp.c`.
- Risks: Function pointer mis-init leads to hard failures; step/stride contracts must match C/asm implementations.
- Study notes: Good reference for FFmpeg DSP init pattern and cross-arch fallback structure.

### `sources/multimedia/ffmpeg/libavfilter/vf_fsync.c`
- Purpose: Re-times/duplicates/drops frames according to an external text mapping file.
- Important symbols/configuration: `file` option; line format parsed as `ptsi pts tb_num/tb_den`; buffer helpers `buf_fill/reload/line_count`.
- Dependencies: `AVIOContext` file I/O, parsing (`av_sscanf`), frame cloning.
- Integration role: Metadata-only timing sync filter that consumes one input stream and emits mapped timestamps/timebase.
- Risks: Strict parser (format errors abort); small fixed buffer (`BUF_SIZE=256`) and manual line handling are fragile for long lines.
- Study notes: Main logic compares `last_frame->pts` vs mapped `ptsi` to decide duplicate-or-drop before reading next input.

### `sources/multimedia/ffmpeg/libavfilter/vf_gblur.c`
- Purpose: CPU Gaussian blur using recursive IIR approximation (horizontal + vertical passes).
- Important symbols/configuration: options `sigma`, `sigmaV`, `steps`, `planes`; computed params `nu`, `postscale`, `boundaryscale`.
- Dependencies: `gblur.h` context, `vf_gblur_init.h` function pointers, slice threading.
- Integration role: Generic software blur filter over many integer/float planar formats.
- Risks: Extreme sigma/steps can destabilize parameter math (guarded by `isnormal` fallback); large frame buffer allocation footprint.
- Study notes: `gaussianiir2d()` orchestrates three threaded stages: horizontal, vertical, postscale/clamp.

### `sources/multimedia/ffmpeg/libavfilter/vf_gblur_init.h`
- Purpose: Default C implementations for gblur stage kernels and init dispatch.
- Important symbols/configuration: `horiz_slice_c`, `verti_slice_c`, `postscale_c`, and `ff_gblur_init()`.
- Dependencies: Optional x86 override hook `ff_gblur_init_x86`.
- Integration role: Shared inline backend setup used by `vf_gblur.c`.
- Risks: Vertical path processes columns in blocks of 8 then tail; mistakes here create subtle edge artifacts.
- Study notes: `do_vertical_columns()` is the core recurrence implementation for column filtering.

### `sources/multimedia/ffmpeg/libavfilter/vf_gblur_vulkan.c`
- Purpose: Vulkan compute implementation of Gaussian blur with separable horizontal/vertical passes.
- Important symbols/configuration: options `sigma/sigmaV`, `size/sizeV`, `planes`; kernels generated into storage buffers.
- Dependencies: FFmpeg Vulkan framework (`vulkan_filter.h`), SPIR-V blob `ff_gblur_comp_spv_data`.
- Integration role: HW-frame-aware filter on `AV_PIX_FMT_VULKAN`; uses 2-pass shader execution pipeline.
- Risks: Requires compute queue support; kernel size normalization/oddness enforcement can alter user-provided sizes.
- Study notes: `init_gblur_pipeline()` shows descriptor setup + kernel upload; useful template for Vulkan compute filters.

### `sources/multimedia/ffmpeg/libavfilter/vf_geq.c`
- Purpose: Per-pixel programmable filter using expressions over coordinates/time and sampled input pixels.
- Important symbols/configuration: plane expressions (`lum/cb/cr/a` or `r/g/b/a`), interpolation mode, function set (`p`, `sum` variants), per-thread parsed ASTs.
- Dependencies: `av_expr` parser/evaluator, pixel format descriptors, slice threading.
- Integration role: Highly flexible math filter that can synthesize or transform channels from arbitrary formulas.
- Risks: Expression complexity is expensive; integral-sum allocation can be large; recursive boundary logic in `getpix_integrate_internal` is subtle.
- Study notes: There appears to be a cleanup bug: `geq_uninit()` uses `av_freep(&geq->pixel_sums)` instead of freeing each `pixel_sums[i]`.

### `sources/multimedia/ffmpeg/libavfilter/vf_gradfun.c`
- Purpose: Debanding by comparing pixels to blurred neighborhood and selectively smoothing, then dithering to 8-bit.
- Important symbols/configuration: options `strength`, `radius`; precomputed dither matrix and function pointers `blur_line`/`filter_line`.
- Dependencies: `gradfun.h` context, optional x86 optimized init.
- Integration role: Single-input luminance/chroma debanding filter for 8-bit planar formats.
- Risks: Radius/strength tuning is content-sensitive; for small planes (`min(w,h) <= 2r`) filter skips and copies.
- Study notes: `filter()` maintains rolling blur buffers; this is the core performance/quality path.

### `sources/multimedia/ffmpeg/libavfilter/vf_grayworld.c`
- Purpose: White-balance correction using log-LAB gray-world assumption on linear RGB float frames.
- Important symbols/configuration: matrix transforms `rgb2lms/lms2lab/lab2lms/lms2rgb`; temporary LAB buffers and per-line accumulators.
- Dependencies: Float planar GBR formats (`GBRPF32/GBRAPF32`), thread executor.
- Integration role: Color-correction filter computing global `a/b` means then subtracting from each pixel in LAB space.
- Risks: Assumes linear light; warns on transfer characteristics but still runs. Uses large temporary memory (`w*h*3` floats).
- Study notes: Two-pass design: `convert_frame` (and accumulation) then `correct_frame`.

### `sources/multimedia/ffmpeg/libavfilter/vf_guided.c`
- Purpose: Guided image filtering (edge-preserving smoothing), optionally with separate guidance input.
- Important symbols/configuration: options `radius`, `eps`, `mode` (`basic`/`fast` with `sub`), `guidance` (`off/on`), `planes`.
- Dependencies: `FFFrameSync` for dual-input mode, slice-threaded box filtering over float work buffers.
- Integration role: Dynamic-input filter; in OFF mode self-guided (source as guide), in ON mode uses second stream.
- Risks: Naive box filter is O(r²) per pixel and can be expensive; large full-frame float allocations in `config_output`.
- Study notes: `GUIDED` macro instantiates 8/16-bit paths; fast mode reduces resolution via subsampling then upsamples coefficients.

### `sources/multimedia/ffmpeg/libavfilter/vf_hflip.c`
- Purpose: Horizontally flips video frames across many software pixel formats.
- Important symbols/configuration: runtime `flip_line[plane]` dispatch from `ff_hflip_init`, per-plane geometry from pixdesc.
- Dependencies: `vf_hflip_init.h` scalar/asm line kernels, slice threading.
- Integration role: Core geometric transform filter; allocates output and processes rows in parallel.
- Risks: Format filtering excludes problematic packed/chroma-asymmetric cases; step-size dispatch must match format layout.
- Study notes: `query_formats()` carefully rejects unsupported/hwaccel/bitstream formats.

### `sources/multimedia/ffmpeg/libavfilter/vf_hflip_init.h`
- Purpose: C line-flip primitives and initialization dispatcher for hflip.
- Important symbols/configuration: per-pixel-size kernels (`byte/short/dword/b24/b48/qword`) and `ff_hflip_init`.
- Dependencies: Optional x86 specialization hook.
- Integration role: Backend selector used by `vf_hflip.c` to map pixel step size to function.
- Risks: Unsupported step sizes return `AVERROR_BUG`; bayer handling multiplies step by `bayer_plus1`.
- Study notes: Good compact example of per-format kernel dispatch with arch override.

### `sources/multimedia/ffmpeg/libavfilter/vf_histeq.c`
- Purpose: Global histogram equalization on RGB-family packed formats, with optional anti-banding jitter.
- Important symbols/configuration: options `strength`, `intensity`, `antibanding`; LUT and in/out histograms.
- Dependencies: Packed RGB pixel format utils (`ff_fill_rgba_map`), simple LCG RNG for dithering-like perturbation.
- Integration role: Single-input color remapping filter; computes luma histogram then rescales RGB channels by LUT-derived target luma.
- Risks: Global equalization may over-amplify noise/contrast; non-linear scaling can clip channel maxima.
- Study notes: Uses alpha-byte storage slot as temporary luma buffer during processing, then writes final RGB.

