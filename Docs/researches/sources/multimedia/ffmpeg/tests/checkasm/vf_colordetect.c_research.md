# Research: sources/multimedia/ffmpeg/tests/checkasm/vf_colordetect.c

Source group: `group-023632-626a4ca9ba4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_rgb.c`
- **Purpose:** Validates and benchmarks many `libswscale` RGB/YUV byte-shuffle, planar/interleaved conversion, and packed-output paths against reference implementations.
- **Important symbols/config:** `check_shuffle_bytes`, `check_uyvy_to_422p`, `check_rgb24toyv12` (with negative-stride coverage), `check_interleave_bytes`, `check_deinterleave_bytes`, `check_rgb_to_y/uv`, `check_rgba_to_a`, `check_yuv2packed1/2/X`; extensive format lists in `packed_rgb_fmts`, `rgb_formats`.
- **Dependencies:** `libswscale` internals (`SwsContext`, `SwsInternal`, `ff_sws_init_scale`, `ff_sws_rgb2rgb_init`, conversion callbacks), pixel descriptors, `checkasm` harness macros.
- **Integration role:** Core SIMD-regression net for RGB-centric swscale kernels; catches wrong math, stride handling bugs, and overwrite issues before architecture-specific code ships.
- **Risks:** Some checks allow tolerance (`cmp_off_by_n(...,1)`), which may hide subtle drift; random inputs improve coverage but are not exhaustive for edge-value saturation/rounding.
- **Study notes:** Map each `ctx->...` callback to its init point in `swscale` to understand which CPU path each test actually exercises.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_scale.c`
- **Purpose:** Tests swscale plane scaling primitives (yuv2plane1/X, NV12 chroma pack, hscale) across bit depths, filter sizes, offsets, and rounding modes.
- **Important symbols/config:** `yuv2planeX_8_ref`, `check_yuv2yuv1`, `check_yuv2yuvX`, `check_yuv2nv12cX`, `check_hscale`; `accurate` toggles `SWS_ACCURATE_RND`; synthetic coefficient generation with negative values and controlled sums.
- **Dependencies:** `SwsContext/SwsInternal`, `ff_sws_init_scale`, `ff_shuffle_filter_coefficients`, internal function pointers (`yuv2planeX`, `hcScale`).
- **Integration role:** Protects foundational resampling math and SIMD shuffles used broadly by swscale conversion pipelines.
- **Risks:** Heavy use of random filters/inputs may miss deterministic corner cases unless reproduced with fixed seeds; 8-bit `yuv2planeX` has special calling convention branches (`use_mmx_vfilter`) that are fragile.
- **Study notes:** Correlate `hscale_pairs` (`srcBpc/dstBpc`) with actual optimized kernels to verify all advertised bit-depth combinations are covered.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_xyz2rgb.c`
- **Purpose:** Checks XYZ12LE → RGB48LE conversion kernel (`xyz12Torgb48`) for correctness and benchmark behavior.
- **Important symbols/config:** `check_xyz12Torgb48le`, width sweep including odd/misaligned sizes, heights `1..NUM_LINES`, `ff_sws_init_xyzdsp`, `ff_sws_fill_xyztables`.
- **Dependencies:** `libswscale` XYZ DSP init/table setup, pixfmt descriptors, `checkasm_check`.
- **Integration role:** Dedicated guard for a newer/specialized color-space path (`sw_xyz2rgb`) where SIMD regressions would be hard to detect in generic tests.
- **Risks:** Tests only `AV_PIX_FMT_XYZ12LE` → `AV_PIX_FMT_RGB48LE`; no BE variants or alternate XYZ layouts in this file.
- **Study notes:** Review `ff_sws_fill_xyztables` to understand precision/rounding assumptions the SIMD implementation must preserve.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_yuv2rgb.c`
- **Purpose:** Validates `convert_unscaled` YUV-family to RGB-family conversions across several source and destination pixel formats.
- **Important symbols/config:** `dst_fmts` list (ARGB/ABGR/RGBA/BGRA/RGB24/BGR24/RGB565/BGR565/RGB555/BGR555/GBRP), per-format comparators (`cmp_off_by_n`, `cmp_555_by_n`, `cmp_565_by_n`), dynamic chroma stride via `av_image_get_linesize`.
- **Dependencies:** `sws_getContext`, `SwsInternal->convert_unscaled`, `libavutil` pixdesc/imgutils.
- **Integration role:** Ensures unscaled fast-path color conversion consistency and format-specific tolerance expectations.
- **Risks:** Tolerances up to 3 for byte formats and 2 for 5/6-bit channels can mask small SIMD deviations; only `NUM_LINES=4` slices tested.
- **Study notes:** Trace how `srcStride` is derived for planar vs semiplanar (`NV12/NV21`) to understand why `av_image_get_linesize` is required.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_yuv2yuv.c`
- **Purpose:** Tests semiplanar (`NV24/NV42`) to planar (`YUV420P`) unscaled conversion correctness.
- **Important symbols/config:** `check_semiplanar`, source format set `{NV24, NV42}`, fixed small-height slices, `convert_unscaled` callback checks.
- **Dependencies:** `sws_getContext`, `SwsInternal->convert_unscaled`, pixdesc chroma subsampling fields.
- **Integration role:** Narrow but important regression test for interleaved-UV split logic and chroma channel ordering.
- **Risks:** Destination coverage is limited to `YUV420P`; may not catch issues in other yuv2yuv permutations.
- **Study notes:** Compare NV24 vs NV42 expected U/V ordering in swscale codepaths to verify this test’s discrimination power.

### `sources/multimedia/ffmpeg/tests/checkasm/synth_filter.c`
- **Purpose:** Verifies `synth_filter_float` DSP routine used in DCA synthesis filter against reference.
- **Important symbols/config:** `BUF_SIZE=32`, `randomize_input` in `[-16,16)`, repeated wrap-around test (`20` iterations), dual FIR windows (`perfect`/`nonperfect`), strict float comparison via `float_near_abs_eps_ulp`.
- **Dependencies:** `AVTX` MDCT init (`av_tx_init`), `ff_synth_filter_init`, DCA FIR tables.
- **Integration role:** Audio decode quality guard for synthesis stage where tiny floating-point deviations can accumulate.
- **Risks:** Floating-point tolerance is finite; architecture-dependent FP behavior may still produce borderline diffs.
- **Study notes:** Inspect how `offset` wrap-around and `buf2` state evolve between calls; stateful behavior is the primary bug vector here.

### `sources/multimedia/ffmpeg/tests/checkasm/takdsp.c`
- **Purpose:** Tests TAK decorrelation DSP functions (`ls`, `sr`, `sm`, `sf`) for bit-exact equivalence.
- **Important symbols/config:** `BUF_SIZE=1024`, randomized int32 buffers, `dshift`/`dfactor` randomization for `decorrelate_sf`.
- **Dependencies:** `TAKDSPContext` via `ff_takdsp_init`, `sign_extend` helper.
- **Integration role:** Protects lossless audio decode math from SIMD regressions in channel decorrelation steps.
- **Risks:** Bench runs sometimes on mutated buffers after ref call; correctness is still checked first, but bench context may not represent pristine inputs.
- **Study notes:** Verify in codec path whether in-place aliasing assumptions match those used here (`p1`, `p2` separate or shared).

### `sources/multimedia/ffmpeg/tests/checkasm/utvideodsp.c`
- **Purpose:** Checks UTVideo RGB plane restoration routines for 8-bit and 10-bit samples.
- **Important symbols/config:** Macro-driven `CHECK_RESTORE(type)` generates test body for `restore_rgb_planes` and `restore_rgb_planes10`; padded strides (`WIDTH_PADDED`).
- **Dependencies:** `UTVideoDSPContext`, `ff_utvideodsp_init`, checkasm compare helpers.
- **Integration role:** Ensures SIMD restore passes preserve exact per-plane results with padded line strides.
- **Risks:** Macro-heavy style can obscure debug flow; only one frame geometry (`240x120`) is exercised.
- **Study notes:** Examine UTVideo decoder callsites to confirm this width/stride pattern reflects realistic alignment conditions.

### `sources/multimedia/ffmpeg/tests/checkasm/v210dec.c`
- **Purpose:** Validates packed v210 unpacker (`unpack_frame`) output planes Y/U/V from randomized legal 10-bit triplets.
- **Important symbols/config:** `get_v210()` packs three 10-bit values into 32-bit words; `pixels` forced to multiple of 6 samples.
- **Dependencies:** `V210DecContext`, `ff_v210dec_init`, function pointer `h.unpack_frame`.
- **Integration role:** Guards SIMD unpack correctness for professional 10-bit 4:2:2 ingest paths.
- **Risks:** Single alignment mode (`aligned_input=0`) here; aligned-input path behavior is not covered in this test.
- **Study notes:** Check v210 decoder init for alternate unpack functions selected when aligned input is enabled.

### `sources/multimedia/ffmpeg/tests/checkasm/v210enc.c`
- **Purpose:** Tests planar-to-v210 line packers for 8-bit and 10-bit input paths.
- **Important symbols/config:** `check_pack_line(type, mask)` macro, width stepped by pixel-group quantum (`step = 12/sizeof(type)`), randomized source offsets to stress alignment.
- **Dependencies:** `V210EncContext`, `ff_v210enc_init`, `pack_line_8`, `pack_line_10`.
- **Integration role:** Symmetric counterpart to v210 decode tests; catches packing bitfield mistakes and overwrite issues.
- **Risks:** Uses many random widths but all in one bounded range (`< BUF_SIZE-15`), potentially missing very large-line behavior.
- **Study notes:** Confirm packed output size assumptions (`width * 8 / 3`) against encoder write contracts.

### `sources/multimedia/ffmpeg/tests/checkasm/vc1dsp.c`
- **Purpose:** Broad VC-1 DSP test suite: inverse transforms, loop filters, unescape buffer, and mspel interpolation.
- **Important symbols/config:** Complex coefficient generation with matrix math (`generate_inverse_quantized_transform_coefficients`), `ATTENUATION` to keep tests practical for 16-bit-limited SIMD, macro-generated test descriptors by offset in `VC1DSPContext`.
- **Dependencies:** `ff_vc1dsp_init`, numerous VC1DSP callbacks, `av_malloc/av_free`, checkasm MMX declarations.
- **Integration role:** High-value regression net for decode correctness/perf-critical VC-1 blocks across many specialized kernels.
- **Risks:** Intentional attenuation reduces spec-extreme coverage; function-pointer-by-offsetof pattern is powerful but brittle to struct layout changes.
- **Study notes:** Track which tests require `declare_func_emms` to understand MMX state-sensitive routines.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_blackdetect.c`
- **Purpose:** Validates black-pixel counting kernels for 8-bit and 16-bit depth in blackdetect filter DSP.
- **Important symbols/config:** `ff_blackdetect_get_fn(depth)`, threshold `16 << (depth-8)`, odd-tail check with `w - 8`.
- **Dependencies:** `libavfilter/vf_blackdetect.h` function selector, checkasm.
- **Integration role:** Ensures optimized pixel-threshold scan returns exact counts used in black-frame detection heuristics.
- **Risks:** Random frame with single pass/fail count check may miss rare vector-tail bugs beyond tested width pattern.
- **Study notes:** Review the runtime caller to see whether stride and width assumptions here match full-frame scan usage.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_blend.c`
- **Purpose:** Tests many blend modes for 8-bit and 16-bit pipelines, including alignment-offset variants.
- **Important symbols/config:** `check_blend_func(depth)` macro, `ff_blend_init(&param, depth*8)` dispatch, `FilterParams.mode` iteration over many `BLEND_*` enums.
- **Dependencies:** `vf_blend_init`, `FilterParams`, `SliceParams`, `av_malloc/free`.
- **Integration role:** Regression and perf coverage for blend filter’s SIMD mode implementations.
- **Risks:** One apparent oddity: `check_and_report(xor_16, BLEND_SUBTRACT, 2)` uses subtract enum for label `xor_16`, worth auditing.
- **Study notes:** Validate each mode-name/report mapping against intended enum to detect copy-paste mistakes in tests themselves.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_bwdif.c`
- **Purpose:** Exercises deinterlacing line filters (`filter_line`, `line3`, `edge`, `intra`) for 8/10-bit paths, with overflow-focused cases.
- **Important symbols/config:** `BODY(type, depth)` macro for main line filter; explicit randomized and overflow-check patterns (`0` or `mask` values).
- **Dependencies:** `BWDIFDSPContext`, `ff_bwdif_init_filter_line`, fallback to `ff_bwdif_filter_line3_c` if missing.
- **Integration role:** Protects deinterlacer SIMD correctness across edge and parity-dependent branches.
- **Risks:** Test mostly depth-8 for advanced variants (`line3/edge/intra`); 10-bit coverage is narrower.
- **Study notes:** Compare `filter_line3` and `filter_edge` interfaces to understand separation of main-body vs border processing.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_colordetect.c`
- **Purpose:** Validates color-range and alpha-consistency detectors for 8/16-bit input.
- **Important symbols/config:** `check_range_detect`, `check_alpha_detect`; depth-adjusted MPEG range constants; alpha predictor parameters (`alpha_max`, `mpeg_range`, `offset`).
- **Dependencies:** `FFColorDetectDSPContext`, `ff_color_detect_dsp_init`, `AVCOL_RANGE_*`.
- **Integration role:** Ensures SIMD detection paths used by `colordetect` filter make identical range/alpha decisions.
- **Risks:** Focused on boolean/int result equivalence, not on profiling false-positive/false-negative distributions.
- **Study notes:** The forced-overflow setup for 16-bit MPEG alpha path is a key targeted edge case to preserve.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_colorspace.c`
- **Purpose:** Tests colorspace DSP matrix operations: `yuv2yuv`, `yuv2rgb`, `rgb2yuv`, `multiply3x3` across formats and bit depths.
- **Important symbols/config:** 3-format set (`444/422/420`), depth tiers (8/10/12), manually built coefficient/offset vectors, separate randomization for byte vs signed 16-bit domains.
- **Dependencies:** `ColorSpaceDSPContext`, `ff_colorspacedsp_init`.
- **Integration role:** Core correctness safety net for vectorized matrix transforms in `colorspace` filter internals.
- **Risks:** Uses synthetic matrices, not standardized BT.601/709 full parameter sets end-to-end; may miss matrix-range corner interactions.
- **Study notes:** Map `idepth/odepth/fmt` indices to table dimensions in `dsp.yuv2yuv[][][]` etc. for coverage auditing.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_convolution.c`
- **Purpose:** Tests Sobel convolution filter kernel implementation selected by `ff_sobel_init`.
- **Important symbols/config:** `check_sobel`, `ConvolutionContext`, setup callbacks `s.setup[0]`, row-slice iteration.
- **Dependencies:** `libavfilter/convolution.h`, `ff_sobel_init`, filter/setup function tables.
- **Integration role:** Ensures SIMD Sobel output matches reference under randomized source content.
- **Risks:** Variable naming swaps (`height = WIDTH`, `width = HEIGHT`) are equal numerically here, but can hide logic issues if constants change.
- **Study notes:** Verify memcmp span (`slice_end - step`) truly matches produced output length per slice; this area is easy to mis-size.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_eq.c`
- **Purpose:** Checks `eq` filter processing routine (`eq.process`) for randomized contrast/brightness parameters.
- **Important symbols/config:** Random contrast in roughly `[-8, +8)`, brightness in `[-1, +1)`, `EQParameters`, `ff_eq_init`.
- **Dependencies:** `EQContext`, `vf_eq.h`, checkasm.
- **Integration role:** Confirms SIMD and C brightness/contrast transforms remain equivalent.
- **Risks:** Single frame geometry and one random parameter draw per run may miss rare saturation-edge regressions.
- **Study notes:** Consider deterministic parameter sweeps around extrema for stronger regression sensitivity.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_fspp.c`
- **Purpose:** Validates FSPP DSP primitives: `store_slice/store_slice2`, `mul_thrmat`, `column_fidct`.
- **Important symbols/config:** Extensive stride/negative-stride/random-width variation in `check_store_slice`; signed-bit-range randomization via `sign_extend`; constrained ranges for `column_fidct`.
- **Dependencies:** `FSPPDSPContext`, `ff_fsppdsp_init`.
- **Integration role:** Protects postprocessing filter’s SIMD helper correctness and buffer-boundary behavior.
- **Risks:** Complex pointer setup in `store_slice` tests is easy to misunderstand; false assumptions can creep in when extending.
- **Study notes:** Distinguish behaviors of `store_slice` vs `store_slice2` (different reset rows) when mapping failures.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_gblur.c`
- **Purpose:** Tests Gaussian blur DSP slices (`horiz_slice`, `verti_slice`, `postscale_slice`) using float comparison.
- **Important symbols/config:** Fixed parameters (`steps=2`, `nu=0.101`, `bscale=1.112`, `postscale=0.0603`), tolerances (`0.01f`, `FLT_EPSILON`), `GBlurContext` init.
- **Dependencies:** `ff_gblur_init`, `av_malloc/free`, float comparison helpers.
- **Integration role:** Ensures numerical equivalence of optimized blur stages and guards against unstable FP regressions.
- **Risks:** Limited parameter space; some SIMD paths might only diverge for different `steps`/`nu` combinations.
- **Study notes:** Runtime frees `s.localbuf`; ownership/lifetime behavior is part of integration correctness to keep in mind.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_hflip.c`
- **Purpose:** Verifies horizontal flip line kernels for byte and short element sizes.
- **Important symbols/config:** `check_hflip(step, report_name)`, `ff_hflip_init` with `step_array`, tests all widths `1..w-1`, source pointer starts at row end.
- **Dependencies:** `FlipContext`, `vf_hflip_init.h`, checkasm.
- **Integration role:** Detects SIMD regressions in mirror-copy logic across element widths.
- **Risks:** Single-line test only; multi-line integration effects are outside this file.
- **Study notes:** `step==2` halves logical width and uses 2-byte elements; verify callers interpret `w` similarly.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_idet.c`
- **Purpose:** Checks interlace-detection line filter (`filter_line`) for 8 and 16-bit modes.
- **Important symbols/config:** `ff_idet_dsp_init(&dsp, depth > 8)`, odd-tail check with `WIDTH-8`.
- **Dependencies:** `IDETDSPContext`, idet DSP init.
- **Integration role:** Guards primitive used in idet’s field-order heuristics.
- **Risks:** Input randomization is byte-wise even for depth-16 mode (as stored in `uint8_t` buffers), so semantic 16-bit distribution is not explicitly modeled.
- **Study notes:** Confirm 16-bit path interprets width in samples as used here, not bytes.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_nlmeans.c`
- **Purpose:** Tests NLMeans DSP helpers: SSD integral image computation and per-line weight accumulation.
- **Important symbols/config:** `compute_safe_ssd_integral_image` tested across offset window `[-r,+r]`; integral image bounds (`ii_lz_32`) and safe overlap math; LUT-driven `compute_weights_line`.
- **Dependencies:** `NLMeansDSPContext`, `ff_nlmeans_init`, `av_assert0`, aligned allocators.
- **Integration role:** High-impact correctness checks for denoiser internals where memory addressing and FP accumulation are tricky.
- **Risks:** Large state space; tests are strong but still synthetic (not full filter end-to-end with frame neighborhoods).
- **Study notes:** The safe-region derivation around `s1/s2` offsets is the main logic to understand before modifying SIMD code.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_pp7.c`
- **Purpose:** Minimal check for PP7 DSP `dctB` transform routine.
- **Important symbols/config:** `check_dctB`, fixed-size aligned src/dst arrays, prefilled destination noise to catch partial-write issues.
- **Dependencies:** `PP7DSPContext`, `ff_pp7dsp_init`.
- **Integration role:** Lightweight SIMD regression sentinel for PP7 transform core.
- **Risks:** Only one function tested; narrow coverage of PP7 pipeline.
- **Study notes:** `static_assert(!(sizeof(buf)%4))` in randomizer enforces safe 32-bit writes; maintain that if buffer sizes change.

### `sources/multimedia/ffmpeg/tests/checkasm/vf_threshold.c`
- **Purpose:** Validates threshold filter kernel for 8-bit and 16-bit paths.
- **Important symbols/config:** `ThresholdContext.depth`, `ff_threshold_init`, line-based invocation with five equally sized line strides.
- **Dependencies:** `vf_threshold_init.h`, checkasm.
- **Integration role:** Ensures per-pixel threshold select (`min/max`) SIMD output matches C.
- **Risks:** Compares only `WIDTH` bytes even in depth-16 mode, so byte-count assumptions should be double-checked against intended sample count.
- **Study notes:** Review kernel signature semantics (`w` in samples) to verify comparison length is sufficient.

### `sources/multimedia/ffmpeg/tests/checkasm/videodsp.c`
- **Purpose:** Tests `emulated_edge_mc` for 8-bit video DSP across many out-of-bounds source coordinates.
- **Important symbols/config:** Macros `check_emu_edge_size`, `iter_1d`; sweeps `src_x/src_y` around all borders for multiple source sizes.
- **Dependencies:** `VideoDSPContext`, `ff_videodsp_init`.
- **Integration role:** Critical safety test for motion-comp edge emulation used across codecs.
- **Risks:** 8-bit only in this file; no high-bit-depth edge emulation coverage.
- **Study notes:** Understand pointer arithmetic with `src + y*pw + x` under negative indices; this is where SIMD edge bugs often surface.

### `sources/multimedia/ffmpeg/tests/checkasm/vorbisdsp.c`
- **Purpose:** Verifies Vorbis inverse coupling DSP routine on float vectors.
- **Important symbols/config:** Gaussian-like randomized inputs via `av_bmg_get`, `LEN=512`, element-wise `FLT_EPSILON` comparisons.
- **Dependencies:** `VorbisDSPContext`, `ff_vorbisdsp_init`, checkasm float helpers.
- **Integration role:** Audio quality guard for channel coupling reconstruction step.
- **Risks:** Strict epsilon may be sensitive across architectures if instruction ordering changes, though this is intentional for precision.
- **Study notes:** Inverse coupling is in-place and dual-buffer; aliasing expectations should be preserved in future optimizations.

### `sources/multimedia/ffmpeg/tests/checkasm/vp3dsp.c`
- **Purpose:** Covers VP3 DSP functions: pixel averaging (`put_no_rnd_pixels_l2`), IDCT variants, and loop filters.
- **Important symbols/config:** Randomized stride/misalignment/negative-stride cases, IDCT bit-range controls (`idct_put/idct_add` limited to avoid overflow artifacts), loop filter test descriptors including aligned/unaligned variants.
- **Dependencies:** `VP3DSPContext`, `ff_vp3dsp_init`, `ff_vp3dsp_set_bounding_values`.
- **Integration role:** Codec-decoding correctness and perf baseline for VP3/Theora family DSP kernels.
- **Risks:** Intentional reduced-IDCT range may under-test extreme-coefficient behavior; test comments acknowledge spec/implementation mismatch.
- **Study notes:** Pay attention to alignment constraints (`VP3_LOOP_FILTER_NO_UNALIGNED_SUPPORT`) when analyzing architecture failures.

### `sources/multimedia/ffmpeg/tests/checkasm/vp6dsp.c`
- **Purpose:** Tests VP6 diagonal 4-tap interpolation (`vp6_filter_diag4`) with randomized filter tables and alignment/stride variations.
- **Important symbols/config:** Uses `vp6_block_copy_filter[select][x8/y8]` weights; buffer has explicit padding for neighbor access.
- **Dependencies:** `VP6DSPContext`, `ff_vp6dsp_init`, VP6 filter coefficient tables.
- **Integration role:** Ensures motion-comp interpolation SIMD path matches reference under realistic boundary conditions.
- **Risks:** Single function coverage only in this file; other VP6 DSP helpers are not exercised here.
- **Study notes:** The source window margins (`rows above/below`, `cols left/right`) encode interpolation tap reach; keep consistent if filter size changes.

### `sources/multimedia/ffmpeg/tests/checkasm/vp8dsp.c`
- **Purpose:** Large VP8/VP7 DSP test suite: IDCT/DC variants, WHT, motion compensation (epel/bilinear), and loop filters.
- **Important symbols/config:** Local reference transforms (`dct4x4`, `wht4x4`) to synthesize realistic coefficients; broad function-table coverage (`put_vp8_*`, loopfilter variants, VP7 init path when enabled).
- **Dependencies:** `VP8DSPContext`, `ff_vp78dsp_init`, `ff_vp8dsp_init`, optional `ff_vp7dsp_init`, config gates.
- **Integration role:** Primary regression harness for VP8/VP7 SIMD decode primitives.
- **Risks:** Some tests use non-production strides (not always multiple-of-16), which is good for robustness but may not mirror all decoder assumptions.
- **Study notes:** Distinguish test coverage between generic `ff_vp78dsp_init` MC and codec-specific VP8/VP7 transform/filter init paths.

### `sources/multimedia/ffmpeg/tests/checkasm/vp9dsp.c`
- **Purpose:** Comprehensive VP9 DSP checks: intra prediction, inverse transforms (with sub-IDCT targeting), loop filters, and MC at 8/10/12-bit.
- **Important symbols/config:** Multi-depth masks; hand-built forward transform generators (`fdct/fadst/fwht`) to derive coefficients; `copy_subcoefs` uses VP9 scan tables to trigger optimized eob paths; extensive function-table naming.
- **Dependencies:** `VP9DSPContext`, `ff_vp9dsp_init`, VP9 data/scans/filter tables, MMX state handling.
- **Integration role:** Central SIMD regression and benchmark suite for VP9 decode-critical kernels across bit depths and transform modes.
- **Risks:** Synthetic transform generation is strong but complex; mismatches can stem from test math as well as kernel bugs, so debugging requires care.
- **Study notes:** When failures occur, first isolate by `(bit_depth, tx size, txtp, sub)` tuple; sub-IDCT path selection is often the decisive differentiator.

