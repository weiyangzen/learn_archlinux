# Research: sources/multimedia/ffmpeg/libavfilter/vf_neighbor_opencl.c

Source group: `group-023519-6109ef713277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_minterpolate.c`
- Purpose: Frame-rate conversion via motion interpolation (`dup`, `blend`, or motion-compensated interpolation/MCI).
- Important symbols/configuration: `MIContext`; mode enums (`MI_MODE_*`, `ME_MODE_*`, `MC_MODE_*`); options `fps`, `mi_mode`, `mc_mode`, `me_mode`, `me`, `mb_size`, `search_param`, `vsbmc`, `scd`, `scd_threshold`; OBMC weight tables (`obmc_linear*`).
- Dependencies: FFmpeg motion-estimation API (`motion_estimation.h`, `ff_me_search_*`), scene SAD helper (`scene_sad.h`), filter core (`avfilter.h`, `video.h`), pixel format descriptors.
- Integration role: Registers `ff_vf_minterpolate`; maintains 4-frame ring buffer; computes MVs on luma, builds per-pixel MV/weight sets, synthesizes output frames at target time base.
- Risks: High memory/CPU cost (`pixel_mvs/weights/refs` sized `width*height`); complex recursive sub-block logic (`vsbmc`) and cluster heuristics may be fragile; heavy boundary clipping/PTS math can cause subtle artifacts; partial cleanup paths rely on global `uninit`.
- Study notes: Follow runtime flow `filter_frame -> inject_frame -> detect_scene_change -> interpolate`; compare bidirectional vs bilateral ME branches; inspect `ADD_PIXELS` and `set_frame_data` for blending semantics.

### `sources/multimedia/ffmpeg/libavfilter/vf_misc_vaapi.c`
- Purpose: VAAPI VPP wrappers for denoise and sharpening filters.
- Important symbols/configuration: `DenoiseVAAPIContext`, `SharpnessVAAPIContext`; range constants (`*_MIN/MAX/DEFAULT`); options `denoise`, `sharpness`; linear mapper `map()`.
- Dependencies: VAAPI (`vaQueryVideoProcFilterCaps`, `VAProcFilterParameterBuffer`), FFmpeg VAAPI VPP helpers (`vaapi_vpp.h`, `ff_vaapi_vpp_*`).
- Integration role: Two filters (`ff_vf_denoise_vaapi`, `ff_vf_sharpness_vaapi`) share common frame path `misc_vaapi_filter_frame`; initialize VPP context and build one VAProc filter parameter buffer.
- Risks: Capability query failure is fatal; passthrough auto-enabled at default values (easy to misread as “enabled but no effect”); behavior depends on driver caps/range mapping.
- Study notes: Check `*_build_filter_params` for host-value → driver-range conversion; inspect `vpp_ctx->passthrough` gating.

### `sources/multimedia/ffmpeg/libavfilter/vf_mix.c`
- Purpose: Pixel-wise weighted mixing for multi-input video (`mix`) and temporal frame mixing (`tmix`).
- Important symbols/configuration: `MixContext`; options `inputs/frames`, `weights`, `scale`, `planes`, `duration`; `parse_weights`; SIMD-friendly slice macros `MIX_SLICE` and `FAST_TMIX_SLICE`.
- Dependencies: `FFFrameSync` (for multi-input sync), filter threading (`ff_filter_execute`), pixel format negotiation by descriptor flags.
- Integration role: `ff_vf_mix` dynamically adds input pads and synchronizes streams; `ff_vf_tmix` keeps a rolling window of frames from one stream and reuses same mixing core.
- Risks: Runtime `weights` changes can invalidate “fast” assumptions; `tmix` keeps frame history and sum buffers (memory pressure); fractional scaling/rounding differs by depth (8/16/float).
- Study notes: Contrast fast-path constraints (`tmix && equal weights`) with generic path; inspect `duration` policy via `FFFrameSyncIn.after`.

### `sources/multimedia/ffmpeg/libavfilter/vf_monochrome.c`
- Purpose: Stylized monochrome conversion driven by chroma-distance weighting rather than simple desaturation.
- Important symbols/configuration: `MonochromeContext`; options `cb`, `cr`, `size`, `high`; shaping functions `envelope()` and `filter()`; depth-specific slices (`monochrome_slice8/16`, `clear_slice8/16`).
- Dependencies: Pixel format descriptors/subsampling metadata; slice threading.
- Integration role: Operates in-place on writable input; modifies Y plane based on UV proximity to target chroma, then neutralizes UV to gray midpoint.
- Risks: Float math per pixel can be expensive; behavior highly parameter-sensitive (`size/high`); only YUV-family formats listed.
- Study notes: The `PROCESS` macro encodes the full luminance transform; verify UV clearing step for expected neutral chroma.

### `sources/multimedia/ffmpeg/libavfilter/vf_morpho.c`
- Purpose: General morphological processing with a second input as structuring element (`erode/dilate/open/close/gradient/tophat/blackhat`).
- Important symbols/configuration: `MorphoContext`, `IPlane`, `LUT`, `chord_set`; options `mode`, `planes`, `structure` (`first` vs `all`); chord decomposition and LUT reuse per thread.
- Dependencies: Dual-input `FFFrameSync`; image utilities; per-depth min/max/diff operators.
- Integration role: `ff_vf_morpho` reads primary frame + structure frame, builds/updates chord sets, runs one or two morphology passes depending on mode.
- Risks: Very high complexity and memory footprint (`Ty[MAX_THREADS][2][4]` LUTs); dynamic allocations in chord/LUT builders can fragment/fail; correctness depends on careful border/padding logic.
- Study notes: Start from `do_morpho`; then inspect `build_chord_set` and `compute_*_lut` lifecycle to understand algorithm acceleration.

### `sources/multimedia/ffmpeg/libavfilter/vf_mpdecimate.c`
- Purpose: Drop near-duplicate frames based on block SAD thresholds.
- Important symbols/configuration: `DecimateContext`; options `max`, `keep`, `hi`, `lo`, `frac`; state counters `drop_count`/`keep_count`; `DecimateResult` enum.
- Dependencies: `av_pixelutils_get_sad_fn` (8x8 SAD), pixdesc for chroma subsampling.
- Integration role: Maintains a reference frame; each incoming frame is classified as drop/keep-with-ref-update/keep-without-update, then forwarded or discarded.
- Risks: Threshold tuning is content-dependent; signed `max_drop_count` semantics are non-obvious (positive max sequential drops, negative min interval between drops); debug logging around `cur` pointer after ownership transfer is subtle.
- Study notes: Read `decimate_frame()` decision order carefully (difference test, drop-limit gate, keep gate).

### `sources/multimedia/ffmpeg/libavfilter/vf_multiply.c`
- Purpose: Multiply one float planar video stream by another (per-pixel factor from second stream).
- Important symbols/configuration: `MultiplyContext`; options `scale`, `offset`, `planes`; only `GBRPF32/GBRAPF32` formats accepted.
- Dependencies: Dual-input `FFFrameSync`; image linesize helpers; slice threading.
- Integration role: `ff_vf_multiply` synchronizes source+factor streams, computes `dst = src * ((ref + offset) * scale)` on selected planes.
- Risks: If a plane is disabled, code copies from `ref` (not `src`) for that plane; this may be surprising and can cause mixed-origin outputs.
- Study notes: Confirm intended semantics for non-processed planes; review `config_output` sync policy (`EXT_INFINITY` on both inputs).

### `sources/multimedia/ffmpeg/libavfilter/vf_negate.c`
- Purpose: Negate selected components/planes across many planar and packed RGB/YUV/gray formats.
- Important symbols/configuration: component flags (`COMP_*`), options `components`, `negate_alpha`; context fields `planes`, `components`, `step`, `negate` fn ptr.
- Dependencies: pixdesc/draw utils (`ff_fill_rgba_map`), image copy helpers, slice threading.
- Integration role: Resolves requested component mask to plane and channel masks at config time, then runs depth- and packing-specific negate kernels.
- Risks: Component-to-plane mapping differs for RGB planar vs packed; runtime command reconfiguration calls `config_input` and can fail/rollback.
- Study notes: Trace `config_input` mask logic first; packed path uses per-channel bitmask in `negate_packed8/16`.

### `sources/multimedia/ffmpeg/libavfilter/vf_neighbor.c`
- Purpose: CPU neighborhood morphology-style filters: `erosion`, `dilation`, `deflate`, `inflate`.
- Important symbols/configuration: `NContext`; shared options `threshold0..3`, optional `coordinates` bitmask (for erosion/dilation); depth-specific kernels.
- Dependencies: pixdesc for per-plane geometry; slice threading; compile-time component toggles (`CONFIG_*_FILTER`).
- Integration role: Uses one generic engine with filter selected by `ctx->filter->name`; processes each plane with border-aware neighbor coordinate tables.
- Risks: Edge handling is hand-built and easy to regress; threshold defaults are maximal (effectively full operation unless overridden); coordinate mask ignored by deflate/inflate.
- Study notes: Compare 8-bit and 16-bit kernels; inspect `coordinateslb/coordinatesrb` for first/last-column behavior.

### `sources/multimedia/ffmpeg/libavfilter/vf_neighbor_opencl.c`
- Purpose: OpenCL acceleration for erosion/dilation counterparts.
- Important symbols/configuration: `NeighborOpenCLContext`; options `threshold0..3`, `coordinates`; lazy init (`initialised`), `coord` matrix buffer.
- Dependencies: OpenCL filter framework (`opencl.h`, `ff_opencl_filter_*`), embedded kernel source (`ff_source_neighbor_cl`), HW frames (`AV_PIX_FMT_OPENCL`).
- Integration role: For each plane, either copies unchanged data (`threshold==0`) or dispatches OpenCL kernel with threshold and 3x3 coordinate mask.
- Risks: `matrix` local array is only partially initialized before upload (potential garbage in unset entries); context resources must all release correctly on failure paths.
- Study notes: Verify kernel expectations for matrix layout and threshold normalization (`/255.0` done once in `make_filter_params`).

### `sources/multimedia/ffmpeg/libavfilter/vf_nlmeans.c`
- Purpose: CPU Non-Local Means denoiser using integral-image acceleration and DSP hooks.
- Important symbols/configuration: `NLMeansContext`; options `s`, `p/pc`, `r/rc`; `weight_lut`, `max_meaningful_diff`; per-plane patch/research half-sizes.
- Dependencies: `vf_nlmeans.h`/`vf_nlmeans_init.h` DSP interfaces, pixdesc geometry, slice threading.
- Integration role: For each offset in research window, builds SSD integral image, accumulates weighted sums, and outputs weighted average.
- Risks: Heavy O((2r+1)^2) workload; integral-image uses 32-bit accumulators (overflow risk for large windows/high contrasts); significant temporary memory.
- Study notes: Study `compute_ssd_integral_image` safe/unsafe split and `nlmeans_slice` rectangle-sum usage (`e-d-b+a`).

### `sources/multimedia/ffmpeg/libavfilter/vf_nlmeans.h`
- Purpose: Declares NLMeans DSP interface and arch init entry points.
- Important symbols/configuration: `NLMeansDSPContext` with function pointers `compute_safe_ssd_integral_image` and `compute_weights_line`; `ff_nlmeans_init_aarch64/x86`.
- Dependencies: `<stdint.h>`, `<stddef.h>`.
- Integration role: Shared contract between core filter (`vf_nlmeans.c`) and optimized arch backends.
- Risks: ABI/semantic mismatch in function-pointer contracts would silently corrupt denoising output.
- Study notes: Use this header as the canonical meaning of DSP callbacks when auditing arch-specific implementations.

### `sources/multimedia/ffmpeg/libavfilter/vf_nlmeans_init.h`
- Purpose: C reference implementations for NLMeans DSP callbacks plus runtime dispatch.
- Important symbols/configuration: `compute_safe_ssd_integral_image_c`, `compute_weights_line_c`, `ff_nlmeans_init`.
- Dependencies: `config.h` arch macros, assertions, FFmpeg macros.
- Integration role: Baseline implementation; `ff_nlmeans_init()` installs C funcs then overrides with AArch64/x86 ASM where available.
- Risks: Assumes safe-width alignment (`w` multiple of 16) in safe-path function; incorrect caller preconditions can break.
- Study notes: The integral-image rectangle math comments are key for understanding patch-difference extraction logic.

### `sources/multimedia/ffmpeg/libavfilter/vf_nlmeans_opencl.c`
- Purpose: OpenCL implementation of NLMeans denoising.
- Important symbols/configuration: `NLMeansOpenCLContext`; options mirror CPU variant (`s`, `p/pc`, `r/rc`); kernels `vert_sum`, `horiz_sum`, `weight_accum`, `average`; overflow flag buffer.
- Dependencies: OpenCL framework and embedded kernel source (`ff_source_nlmeans_cl`); accepts only specific software formats wrapped in OpenCL frames (`YUV420P`, `YUV444P`, `GBRP`).
- Integration role: Initializes OpenCL kernels/buffers once, processes planes with batched displacement pairs, then averages into output.
- Risks: TODO notes 32-bit integral overflow; batching loop processes `nb_pixel/4` groups (non-multiple-of-4 offsets risk being skipped unless kernel design compensates elsewhere); frequent temporary allocs for displacement arrays.
- Study notes: Compare this with CPU `vf_nlmeans.c` to validate algorithmic parity and edge-handling differences.

