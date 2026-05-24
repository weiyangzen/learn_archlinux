# Research: sources/multimedia/ffmpeg/libavfilter/x86/vf_convolution_init.c

Source group: `group-023542-5a2b736ff89d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/x86/Makefile`
- **Purpose:** Build-map for x86-optimized `libavfilter` objects; ties feature flags to C/ASM object inclusion.
- **Important config/symbols:** `OBJS-*` (C objs), `X86ASM-OBJS-*` (asm-backed objs), many `CONFIG_*_FILTER` gates, plus `CONFIG_GPL` conditional (`removegrain`).
- **Dependencies/integration:** Depends on FFmpeg configure-time feature macros; each init file wires runtime CPU dispatch.
- **Risks/study notes:** Shared objs are reused across filters (e.g., `vf_blend` for `blend`/`tblend`, `vf_convolution` for `convolution`/`sobel`), so behavior changes can cross-impact multiple filters.

## `sources/multimedia/ffmpeg/libavfilter/x86/af_afir.asm`
- **Purpose:** SIMD complex multiply-accumulate kernel for AFIR DSP (`ff_fcmul_add_*`).
- **Important symbols:** `FCMUL_ADD` macro, SSE3/AVX/FMA3 variants; tail scalar handling after vector loop.
- **Dependencies/integration:** Called via `AudioFIRDSPContext->fcmul_add`; uses `x86util.asm` macros and alignment assumptions (`movaps`).
- **Risks/study notes:** `movaps` requires aligned accesses; subtle numeric differences among SSE3/AVX/FMA3 paths possible.

## `sources/multimedia/ffmpeg/libavfilter/x86/af_afir_init.c`
- **Purpose:** Runtime CPU dispatch for AFIR `fcmul_add`.
- **Important symbols:** `ff_afir_init_x86`, `EXTERNAL_SSE3`, `EXTERNAL_AVX_FAST`, `EXTERNAL_FMA3_FAST`.
- **Dependencies/integration:** Writes function pointer in `AudioFIRDSPContext`.
- **Risks/study notes:** Selection order upgrades implementation progressively; later checks overwrite earlier ones.

## `sources/multimedia/ffmpeg/libavfilter/x86/af_anlmdn.asm`
- **Purpose:** SSE implementation of SSD distance for ANLMDN (`ff_compute_distance_ssd_sse`).
- **Important symbols:** vector+remainder loops, horizontal sum reduction, 32-bit x86 float-return compatibility block.
- **Dependencies/integration:** Bound to `AudioNLMDNDSPContext->compute_distance_ssd`.
- **Risks/study notes:** Mixed aligned/unaligned access (`movups`), and ABI-specific return logic on x86_32.

## `sources/multimedia/ffmpeg/libavfilter/x86/af_anlmdn_init.c`
- **Purpose:** CPU-gated registration for ANLMDN SSD kernel.
- **Important symbols:** `ff_anlmdn_init_x86`, `EXTERNAL_SSE`.
- **Dependencies/integration:** Assigns `s->compute_distance_ssd`.
- **Risks/study notes:** Only SSE specialization present here; no higher-tier override in this file.

## `sources/multimedia/ffmpeg/libavfilter/x86/af_volume.asm`
- **Purpose:** SIMD sample scaling for volume filter (`s16`, `s32`).
- **Important symbols:** `scale_samples_s16`, `scale_samples_s32` (SSE2/AVX/SSSE3 atom), constants for rounding/clipping.
- **Dependencies/integration:** Used by `VolumeContext->scale_samples`.
- **Risks/study notes:** Documented non-bit-identical behavior in one `s32` path (`[-INT_MAX, INT_MAX]` clipping).

## `sources/multimedia/ffmpeg/libavfilter/x86/af_volume_init.c`
- **Purpose:** Chooses best scaler by sample format, CPU, and volume constraints.
- **Important symbols:** `AV_SAMPLE_FMT_S16/S32`, `vol->volume_i < 32768`, Atom-specific SSSE3 path.
- **Dependencies/integration:** Updates `scale_samples` and `samples_align`.
- **Risks/study notes:** Atom path intentionally overrides generic SSE2 for specific CPUs.

## `sources/multimedia/ffmpeg/libavfilter/x86/avf_showcqt.asm`
- **Purpose:** SIMD CQT computation core for `showcqt`.
- **Important symbols:** `Coeffs` struct layout, `CQT_CALC`, `CQT_SEPARATE`, multi-ISA emits (`sse/sse3/avx/fma3/fma4`).
- **Dependencies/integration:** Consumes coefficient arrays and FFT-domain source arrays; output written in complex bins.
- **Risks/study notes:** Highly macro-dense and architecture-split (x86_64 vs x86_32), high maintenance complexity.

## `sources/multimedia/ffmpeg/libavfilter/x86/avf_showcqt_init.c`
- **Purpose:** Dispatch + coefficient permutation policy for CQT kernels.
- **Important symbols:** `SELECT_CQT_CALC`, `permute_coeffs_01452367`, `cqt_align`.
- **Dependencies/integration:** Initializes `ShowCQTContext` function pointers and pre-permute hook.
- **Risks/study notes:** AVX/FMA3 require coefficient reordering; mismatch here would corrupt results.

## `sources/multimedia/ffmpeg/libavfilter/x86/colorspacedsp.asm`
- **Purpose:** Large SSE2 colorspace conversion suite (YUV↔YUV, YUV→RGB, RGB→YUV, 3x3 matrix multiply).
- **Important symbols:** macro-generated families by subsampling (`420/422/444`) and bit depth (`8/10/12`).
- **Dependencies/integration:** Backend for `ColorSpaceDSPContext` conversion tables.
- **Risks/study notes:** Very broad combinatorial surface; rounding/offset constants and clipping logic are critical.

## `sources/multimedia/ffmpeg/libavfilter/x86/colorspacedsp_init.c`
- **Purpose:** Binds all SSE2 conversion variants into `ColorSpaceDSPContext` lookup tables.
- **Important symbols:** `assign_yuv2yuv_fns`, `assign_yuv2rgb_fns`, `assign_rgb2yuv_fns`, `multiply3x3`.
- **Dependencies/integration:** x86_64 + SSE2 gated.
- **Risks/study notes:** Function-table indexing (`BPP_*`, `SS_*`) must remain consistent with callers.

## `sources/multimedia/ffmpeg/libavfilter/x86/f_ebur128.asm`
- **Purpose:** AVX DSP for EBU R128 filtering and 2-channel peak detection.
- **Important symbols:** `Biquad`, `DSP` struct offsets; `ebur128_filter_channels`; `ebur128_find_peak_2ch`.
- **Dependencies/integration:** Uses running-state buffers (`y/z`, caches/sums) maintained in context.
- **Risks/study notes:** Stateful filter layout coupling to struct offsets is brittle to struct changes.

## `sources/multimedia/ffmpeg/libavfilter/x86/f_ebur128_init.c`
- **Purpose:** AVX dispatch for channel filter and stereo peak finder.
- **Important symbols:** `nb_channels` gating (`>=2` for filter, `==2` for peak fast-path).
- **Dependencies/integration:** Assigns `EBUR128DSPContext` callbacks.
- **Risks/study notes:** No fallback assignment here; assumes generic C path exists elsewhere.

## `sources/multimedia/ffmpeg/libavfilter/x86/scene_sad.asm`
- **Purpose:** SIMD row/block SAD accumulation for scene-change metrics (8/16-bit variants by ISA).
- **Important symbols:** `SAD_INIT`, `PSADQ`, `SAD_LOOP`; AVX2/AVX512 add 16-bit path.
- **Dependencies/integration:** Returns vector-lane partial sums to C wrapper.
- **Risks/study notes:** Width passed as bytes for 16-bit kernels; caller-side conversion must match.

## `sources/multimedia/ffmpeg/libavfilter/x86/scene_sad_init.c`
- **Purpose:** Wraps ASM cores, reduces lane sums, handles tail via C scalar fallback, selects best fn.
- **Important symbols:** `SCENE_SAD_FUNC`, `SCENE_SAD16_FUNC`, `ff_scene_sad_get_fn_x86`.
- **Dependencies/integration:** Chooses by `depth` and CPU flags.
- **Risks/study notes:** Notes 16-bit routine safe only up to 15-bit depth.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_atadenoise.asm`
- **Purpose:** SSE4 row filters for ATADenoise 8-bit in parallel and serial algorithm variants.
- **Important symbols:** `atadenoise_filter_row8`, `atadenoise_filter_row8_serial`, threshold checks with early-stop masks.
- **Dependencies/integration:** Consumes temporal frame window pointer array (`srcf`).
- **Risks/study notes:** Kernel assumes weight/sigma conditions handled by init; early termination logic is correctness-sensitive.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_atadenoise_init.c`
- **Purpose:** Registers row kernels when algorithm/depth/sigma match optimized assumptions.
- **Important symbols:** `PARALLEL` vs `SERIAL`, `sigma[p] == INT16_MAX`.
- **Dependencies/integration:** Per-plane function pointer assignment in `ATADenoiseDSPContext`.
- **Risks/study notes:** Strict sigma equality gate means many configs intentionally fall back to C.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_blackdetect.asm`
- **Purpose:** AVX2 pixel-threshold counter for blackdetect (8-bit and 16-bit).
- **Important symbols:** `count_pixels_fn`, `pmovmskb+popcnt` accumulation, tail handling with `shlx`.
- **Dependencies/integration:** Called through depth-specific function pointer.
- **Risks/study notes:** Tail-bit shifting logic is compact but easy to misread; width interpreted in elements then byte-adjusted for 16-bit.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_blackdetect_init.c`
- **Purpose:** Returns AVX2 implementation pointer for selected depth.
- **Important symbols:** `ff_blackdetect_get_fn_x86`, ternary depth dispatch.
- **Dependencies/integration:** Uses `EXTERNAL_AVX2_FAST`.
- **Risks/study notes:** For non-AVX2 CPUs returns `NULL`; caller must handle fallback.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_blend.asm`
- **Purpose:** SIMD implementation set for many blend modes (8-bit + x86_64 16-bit).
- **Important symbols:** macro families (`BLEND_SIMPLE`, `GRAINEXTRACT`, `MULTIPLY`, `SCREEN`, etc.), ISA tiers SSE2/SSSE3/SSE4/AVX2.
- **Dependencies/integration:** Backing kernels for `FilterParams->blend`.
- **Risks/study notes:** Large macro-generated surface; shared arithmetic helpers mean subtle regressions can affect many modes.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_blend_init.c`
- **Purpose:** Chooses blend kernel by depth, mode, opacity, CPU.
- **Important symbols:** exhaustive `switch` maps for 8-bit and 16-bit modes.
- **Dependencies/integration:** Requires `param->opacity == 1` for these integer fast paths.
- **Risks/study notes:** Dispatch precedence overwrites earlier selections with stronger ISA.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_bwdif.asm`
- **Purpose:** SIMD line filter core for bwdif deinterlacing (8-bit and 12-bit paths).
- **Important symbols:** `FILTER` macro pipeline, coefficient tables (`pw_coef*`), ISA variants up to AVX512ICL.
- **Dependencies/integration:** Consumes prev/cur/next lines and temporal refs (`prefs/mrefs*` params).
- **Risks/study notes:** Very register-heavy; parity-dependent path selection and clipping are key correctness points.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_bwdif_init.c`
- **Purpose:** Dispatches `filter_line` function by bit depth and CPU capability.
- **Important symbols:** separate function families for <=8 and <=12 bit.
- **Dependencies/integration:** Writes `BWDIFDSPContext->filter_line`.
- **Risks/study notes:** 10/12-bit funnel to “12bit” kernels; no path for >12 here.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_colordetect.asm`
- **Purpose:** AVX2/AVX512 kernels for color range detection and alpha-style detection.
- **Important symbols:** `detect_range*`, `detect_alpha*_(full|limited)`, `FF_ALPHA_STRAIGHT`.
- **Dependencies/integration:** Used by colordetect DSP init wrappers; supports 8/16-bit semantics.
- **Risks/study notes:** Return semantics are bitfield-like (`straight` short-circuit + other flags); caller interpretation matters.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_colordetect_init.c`
- **Purpose:** Tail-safe wrappers around ASM and runtime dispatch to AVX2/AVX512.
- **Important symbols:** `DETECT_RANGE_FUNC`, `DETECT_ALPHA_FUNC` macros; combines ASM + C tail.
- **Dependencies/integration:** Initializes `FFColorDetectDSPContext` based on `depth` and `AVColorRange`.
- **Risks/study notes:** Correct byte/element width conversion (`SHIFT`) is critical for tail math.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_convolution.asm`
- **Purpose:** SIMD convolution kernels: 3x3 generic SSE4 and Sobel AVX512ICL.
- **Important symbols:** `FILTER_3X3`, `FILTER_SOBEL`, Sobel coefficient/permutation tables.
- **Dependencies/integration:** Called from convolution/sobel filter contexts.
- **Risks/study notes:** Sobel optimized path is AVX512-only; scalar tails embedded and should match vector numerics closely.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_convolution_init.c`
- **Purpose:** Enables optimized convolution/sobel callbacks under strict mode/depth constraints.
- **Important symbols:** `MATRIX_SQUARE`, `matrix_length == 9`, `depth == 8`.
- **Dependencies/integration:** Assigns per-plane `s->filter[i]`.
- **Risks/study notes:** SIMD path intentionally narrow; many convolution setups remain on generic path.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_eq.asm`
- **Purpose:** SSE2 per-line EQ transform (`contrast`, `brightness`) for 8-bit planes.
- **Important symbols:** `process_one_line`, vector main loop + scalar remainder.
- **Dependencies/integration:** Called by wrapper that precomputes fixed-point params.
- **Risks/study notes:** Fixed-point scaling constants must stay in sync with C-side parameter derivation.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_eq_init.c`
- **Purpose:** Sets `EQContext->process` to SSE2 wrapper.
- **Important symbols:** `process_sse2`, `contrast/brightness` fixed-point conversion formula.
- **Dependencies/integration:** Invokes `ff_process_one_line_sse2` per row.
- **Risks/study notes:** Conversion formula affects output parity with non-SIMD path.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_framerate.asm`
- **Purpose:** SIMD frame blending for framerate interpolation (8-bit SSSE3/AVX2 and 16-bit SSE4/AVX2).
- **Important symbols:** `blend_frames*`, factor broadcasts, interleaved multiply-accumulate with rounding.
- **Dependencies/integration:** Called by framerate filter’s `blend` callback.
- **Risks/study notes:** Factor/half parameters from caller define interpolation quality; wrong scaling gives visible artifacts.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_framerate_init.c`
- **Purpose:** Chooses blend function by bit depth and CPU.
- **Important symbols:** `ff_blend_frames_*` / `ff_blend_frames16_*`.
- **Dependencies/integration:** Sets `FrameRateContext->blend`.
- **Risks/study notes:** Clean precedence (`AVX2_FAST` over legacy ISA).

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_fspp.asm`
- **Purpose:** Legacy DSP primitives for FSPP (store slices, threshold matrix scaling, FDCT/IDCT pieces).
- **Important symbols:** `store_slice`, `store_slice2`, `mul_thrmat`, `column_fidct`, `row_idct`, `row_fdct`.
- **Dependencies/integration:** Mixes SSE2 and MMX routines; uses external `fspp_dither`.
- **Risks/study notes:** Old MMX codepath and hand-tuned DCT math are maintenance-risky; ABI/path correctness important.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_fspp_init.c`
- **Purpose:** Hooks FSPP DSP callbacks based on MMX/SSE2 support.
- **Important symbols:** `ff_fsppdsp_init_x86`.
- **Dependencies/integration:** Populates `FSPPDSPContext` function table.
- **Risks/study notes:** Mixed ISA usage means build/runtime testing should cover both assignments.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_gblur.asm`
- **Purpose:** High-performance Gaussian blur passes: horizontal/vertical recursive filters, postscale.
- **Important symbols:** complex AVX2/AVX512 transpose/gather/scatter macros; `horiz_slice`, `verti_slice`, `postscale_slice`.
- **Dependencies/integration:** Relies on local temporary buffer and stride conventions from init/context.
- **Risks/study notes:** Most complex file in set; mask/tail/gather-scatter logic is error-prone and architecture-specific.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_gblur_init.c`
- **Purpose:** Dispatches gblur kernels and allocates `localbuf` for vectorized horiz pass.
- **Important symbols:** `s->stride` (8 or 16), AVX512 upgrades for postscale/verti/horiz.
- **Dependencies/integration:** Uses `av_malloc` sized by plane 0 dimensions.
- **Risks/study notes:** Allocation failure early-returns with partial init state; callers must tolerate fallback behavior.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_gradfun.asm`
- **Purpose:** SSSE3 filter-line and SSE2 blur-line kernels for gradfun debanding.
- **Important symbols:** `gradfun_filter_line`, `gradfun_blur_line_movdqa`, `gradfun_blur_line_movdqu`.
- **Dependencies/integration:** Blur uses aligned/unaligned variants chosen in C.
- **Risks/study notes:** Threshold math and dither add path are perceptually sensitive.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_gradfun_init.c`
- **Purpose:** Initializes gradfun DSP callbacks and provides wrappers for tails/alignment.
- **Important symbols:** `gradfun_filter_line_ssse3` wrapper with scalar tail; `gradfun_blur_line_sse2` alignment branch.
- **Dependencies/integration:** Sets `GradFunContext` function pointers.
- **Risks/study notes:** Wrapper correctness around non-multiple-of-8 widths is crucial.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_hflip.asm`
- **Purpose:** Byte/word horizontal flip kernels (SSSE3, AVX2).
- **Important symbols:** `pb_flip_byte`, `pb_flip_short`, macro `HFLIP`.
- **Dependencies/integration:** Used per plane according to pixel step.
- **Risks/study notes:** Tail scalar fallback handles widths not divisible by SIMD chunk.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_hflip_init.c`
- **Purpose:** Per-plane function selection by `step[i]` and CPU.
- **Important symbols:** `flip_line[i]` assignments for byte/short modes.
- **Dependencies/integration:** Works with `FlipContext` plane metadata.
- **Risks/study notes:** AVX2 path overrides SSSE3 if available.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_hqdn3d.asm`
- **Purpose:** Scalar-x86 optimized row denoise kernels for 8/9/10/16-bit HQDN3D.
- **Important symbols:** `LOWPASS`, `LOAD`, `HQDN3D_ROW` macro family.
- **Dependencies/integration:** Uses spatial/temporal LUTs provided by caller.
- **Risks/study notes:** Bit-depth scaling and LUT indexing (`lut_bits`) must match C-side LUT generation.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_hqdn3d_init.c`
- **Purpose:** Directly installs x86 row functions for supported bit depths.
- **Important symbols:** `denoise_row[8|9|10|16]`.
- **Dependencies/integration:** No runtime CPU flag gating in this file.
- **Risks/study notes:** Assumes these scalar x86 routines are always valid on target builds.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_idetdsp.asm`
- **Purpose:** SIMD line metrics for interlace detection (`idet`) in 8-bit and 16-bit forms.
- **Important symbols:** `idet_filter_line`, `idet_filter_line_16bit`, ISA variants SSE2/AVX2/AVX512ICL.
- **Dependencies/integration:** Returns per-line score sums to init wrappers.
- **Risks/study notes:** 16-bit path expands to dword sums; overflow behavior and span assumptions handled by wrapper.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_idetdsp_init.c`
- **Purpose:** Creates tail-safe wrappers and selects best ISA implementation by depth.
- **Important symbols:** `FUNC_MAIN_DECL*` macros, `left_over` handling.
- **Dependencies/integration:** Assigns `IDETDSPContext->filter_line`.
- **Risks/study notes:** Wrapper byte-offset logic for 16-bit (`offset = w_main << 1`) is key.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_interlace.asm`
- **Purpose:** SIMD lowpass/interlace helper lines for byte/word and “complex” variants.
- **Important symbols:** `lowpass_line`, `lowpass_line_16`, `lowpass_line_complex`, `lowpass_line_complex_12`.
- **Dependencies/integration:** Used by interlace/tinterlace-related DSP init paths.
- **Risks/study notes:** Multiple algorithms with same conceptual role; parity with C reference should be tested per bit depth.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_limiter.asm`
- **Purpose:** Pixel clamping kernels for 8-bit (SSE2) and 16-bit (SSE4).
- **Important symbols:** `limiter_8bit`, `limiter_16bit`, row loops with min/max clipping.
- **Dependencies/integration:** Backs `LimiterDSPContext->limiter`.
- **Risks/study notes:** Width conversion for 16-bit (`w<<1`) must stay consistent with caller element semantics.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_limiter_init.c`
- **Purpose:** Selects limiter kernel by bpp and CPU.
- **Important symbols:** `bpp <= 8` uses SSE2 path; `bpp > 8` uses SSE4 path.
- **Dependencies/integration:** Initializes `LimiterDSPContext`.
- **Risks/study notes:** No AVX override; straightforward fallback behavior expected.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_lut3d.asm`
- **Purpose:** SIMD tetrahedral interpolation for LUT3D on planar float16/float32-like processing flows.
- **Important symbols:** large struct offset usage (`LUT3DContext`, `Lut3DPreLut`, `AVFrame`), prelut application, gather/scatter, `interp_tetrahedral`.
- **Dependencies/integration:** Generated entrypoints `interp_tetrahedral_{pf32,p16}_{sse2,avx,avx2}`.
- **Risks/study notes:** Heavy dependence on struct layout and planar GBRA channel ordering; high complexity around gather fallback paths.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_lut3d_init.c`
- **Purpose:** Thread-job wrappers + runtime dispatch for LUT3D tetrahedral SIMD functions.
- **Important symbols:** `DEFINE_INTERP_FUNC` macro, checks for planar/float/depth and ISA.
- **Dependencies/integration:** Sets `LUT3DContext->interp`.
- **Risks/study notes:** AVX2 path also requires FMA3; dispatch is intentionally strict.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_maskedclamp.asm`
- **Purpose:** SIMD masked clamp (8-bit SSE2, 16-bit SSE4).
- **Important symbols:** `maskedclamp8`, `maskedclamp16`, undershoot/overshoot adjustment then clamp.
- **Dependencies/integration:** Used by `MaskedClampDSPContext`.
- **Risks/study notes:** In-place saturation behavior depends on unsigned arithmetic (`psubus*`, `paddus*`).

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_maskedclamp_init.c`
- **Purpose:** Registers maskedclamp kernel by depth and CPU.
- **Important symbols:** depth split (`<=8` vs `>8`), `EXTERNAL_SSE2`/`EXTERNAL_SSE4`.
- **Dependencies/integration:** Sets `dsp->maskedclamp`.
- **Risks/study notes:** No AVX path; simple deterministic dispatch.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_maskedmerge.asm`
- **Purpose:** SSE2 masked merge for 8-bit planes using weighted blend by mask.
- **Important symbols:** `maskedmerge8`, constants `pw_255`, `pw_32897` for divide-by-255 approximation.
- **Dependencies/integration:** Consumes base/overlay/mask planes with per-line strides.
- **Risks/study notes:** Only 8-bit implementation shown in this chunk; verify where higher bit-depth handling lives.

