# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/huffyuvdsp_init_aarch64.c

Source group: `group-023411-cbb4c25c72e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcdsp_deblock_neon.S`
- Purpose: AArch64 NEON HEVC deblocking for luma/chroma, horizontal and vertical edges, for 8/10/12-bit paths.
- Important symbols/configuration: `hevc_loop_filter_chroma_start/body`, `hevc_h_loop_filter_chroma`, `hevc_v_loop_filter_chroma`, `hevc_loop_filter_luma_body`, `hevc_loop_filter_luma`; heavy macro specialization by `bitdepth`; `x15` return flag from luma body indicates skip/update.
- Dependencies: `libavutil/aarch64/asm.S`, local `neon.S` transpose/clip helpers, ABI-compatible prototypes from HEVC DSP init.
- Integration role: Implements function symbols consumed by `hevcdsp_init_aarch64.c` (`ff_hevc_*_loop_filter_*_*_neon`) and selected into `HEVCDSPContext`.
- Risks/edge cases: `_no_p/_no_q` params are present in C signatures but not used in this assembly (assumes caller-side gating); complex weak/strong mask logic is correctness-sensitive; bitdepth clipping relies on helper `clip`.
- Study notes: Trace path as `wrapper -> load/transpose -> body -> optional store`, and validate masks (`beta`, `tc`, skip mask) first before micro-optimizations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcdsp_dequant_neon.S`
- Purpose: NEON HEVC dequant post-scaling kernels for 4x4/8x8/16x16/32x32 at 8/10/12-bit.
- Important symbols/configuration: `ff_hevc_dequant_*_{8,10,12}_neon`; uses `srshr` for rounded right shifts, `shl` for negative-shift cases (12-bit large blocks), and identity returns for shift=0 cases.
- Dependencies: `libavutil/aarch64/asm.S`; wired through C dispatch in `hevcdsp_init_aarch64.c`.
- Integration role: Called via bitdepth/log2-size switch wrappers (`hevc_dequant_*_neon`) assigned to `c->dequant`.
- Risks/edge cases: Assumes formula/shift semantics exactly match HEVC template path; no explicit overflow guards on left-shift paths (depends on input range guarantees upstream).
- Study notes: Cross-check each block-size shift against comments (`shift = 15 - bit_depth - log2_size`) and compare with scalar `dsp_template.c` behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcdsp_idct_neon.S`
- Purpose: NEON HEVC inverse transforms, DC-only transforms, and residual-add paths for multiple block sizes and bit depths.
- Important symbols/configuration: `ff_hevc_add_residual_*`, `ff_hevc_idct_{4,8,16,32}x*`, `idct_dc` macros, large transform macro stack (`tr_4x4`, `tr_8x4`, `tr_16x4`, `tr_32x4`), constant table `trans`.
- Dependencies: `asm.S`, `neon.S` transposes; symbols exported to HEVC DSP init.
- Integration role: Supplies core reconstruction stages after entropy/quant decode; init file selects 8/10-bit full IDCT and 8/10/12-bit DC variants.
- Risks/edge cases: Very high macro complexity and register pressure; stack scratch buffers (`sp` allocations) must stay ABI-safe; 12-bit full IDCT not exported here (only DC path wired in init), so fallback behavior matters.
- Study notes: Read in layers: residual add kernels, then 4x4/8x8, then 16/32 via first/second-pass helper functions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcdsp_init_aarch64.c`
- Purpose: Runtime dispatch initializer that installs AArch64 NEON HEVC DSP function pointers by bit depth and CPU features.
- Important symbols/configuration: `ff_hevc_dsp_init_aarch64`; `hevc_dequant_{8,10,12}_neon` wrappers; macro-based bulk assignment for qpel/epel (`NEON8_FNASSIGN*`); optional i8mm overrides.
- Dependencies: `libavutil` CPU detection, `h26x/dsp.h`, `hevc/dsp.h`, many external NEON symbols.
- Integration role: Central glue from codec runtime to SIMD kernels in deblock/idct/dequant/interpolation/SAO.
- Risks/edge cases: Partial table assignment macros intentionally alias some widths to shared kernels; correctness depends on width-index conventions staying consistent; bitdepth 12 lacks full IDCT assignment by design.
- Study notes: Verify function-table coverage by dimension/mode index, especially qpel/epel horizontal special-casing and i8mm replacement paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcpred_init_aarch64.c`
- Purpose: Initializes HEVC intra-prediction NEON hooks (currently 8-bit).
- Important symbols/configuration: `ff_hevc_pred_init_aarch64`, `pred_dc_neon` switch on `log2_size`, assignments for planar and reference filters.
- Dependencies: `av_get_cpu_flags`, `have_neon`, `hevc/pred.h`, external symbols from `hevcpred_neon.S`.
- Integration role: Populates `HEVCPredContext` with DC/planar/filter implementations for intra prediction.
- Risks/edge cases: Only bit-depth 8 path is populated; 10/12 rely on other implementations.
- Study notes: Ensure `log2_size` contract (2..5) matches callers; `av_unreachable` enforces invariant.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hevcpred_neon.S`
- Purpose: NEON implementations of HEVC intra DC/planar prediction and reference-sample filtering (3-tap + strong smoothing), 8-bit.
- Important symbols/configuration: `ff_hevc_pred_dc_{4,8,16,32}_8_neon`, `ff_hevc_pred_planar_{4,8,16,32}_8_neon`, `ff_hevc_ref_filter_3tap_*`, `ff_hevc_ref_filter_strong_8_neon`, weight tables (`planar_weights_*`, `filter_strong_weights_*`).
- Dependencies: `asm.S`; dispatch from `hevcpred_init_aarch64.c`.
- Integration role: Intra-mode predictor generation and reference preprocessing prior to transform/quant stages.
- Risks/edge cases: Comments mention angular signatures but this file only covers DC/planar/filtering; pointer assumptions for `[-1]` and padded loads are critical in filter paths.
- Study notes: Validate formula decomposition (base + decrement per row) against HEVC spec equations; this file is highly comment-rich and good for algorithm onboarding.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hpeldsp_init_aarch64.c`
- Purpose: Initializes half-pel/interpolation put/avg function tables for NEON.
- Important symbols/configuration: `ff_hpeldsp_init_aarch64`, assignments into `put_pixels_tab`, `put_no_rnd_pixels_tab`, `avg_pixels_tab`, `avg_no_rnd_pixels_tab`.
- Dependencies: `hpeldsp.h`, CPU feature detection, external symbols from `hpeldsp_neon.S`.
- Integration role: Motion-compensation primitive setup for codecs using HpelDSP abstraction.
- Risks/edge cases: Only NEON-gated; no dotprod/i8mm specialization here.
- Study notes: Mapping is table-index based (block width family + interpolation mode), so verify indices when extending.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/hpeldsp_neon.S`
- Purpose: Macro-generated AArch64 NEON implementations for put/avg pixel copy and half-pel interpolations (x2/y2/xy2), with rounded and no-round variants.
- Important symbols/configuration: core macros `pixels16*`, `pixels8*`, generator macros `pixfunc`/`pixfunc2`; runtime behavior toggled by macro-defined `avg`, `mshrn`, `NRND`.
- Dependencies: `asm.S`; exported names consumed by `hpeldsp_init_aarch64.c`.
- Integration role: Fast MC pixel kernels reused across MPEG/H.264 style paths.
- Risks/edge cases: Macro indirection can hide subtle rounding differences between `_no_rnd` and default; pointer arithmetic in unrolled loops must match height assumptions.
- Study notes: Read one generated family (`put_pixels16_xy2`) in expanded mental model, then map macro substitutions for other variants.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/huffyuvdsp_init_aarch64.c`
- Purpose: Minimal NEON dispatch init for HuffYUV DSP.
- Important symbols/configuration: `ff_huffyuvdsp_init_aarch64`, single assignment `c->add_int16 = ff_add_int16_neon`.
- Dependencies: CPU detection + `huffyuvdsp.h`; assembly symbol in companion file.
- Integration role: Hooks SIMD add-with-mask primitive into HuffYUV decode/processing path.
- Risks/edge cases: Pixel format argument currently unused; future format-specific behavior may need branching.
- Study notes: Very small integration point; correctness mostly lives in the assembly kernel.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/huffyuvdsp_neon.S`
- Purpose: NEON implementation of masked 16-bit add over arrays with scalar cleanup tail.
- Important symbols/configuration: `ff_add_int16_neon`; vector mask in `v31`; loops for 32-element chunk, 8-element chunk, then scalar.
- Dependencies: `asm.S`; called via HuffYUV DSP context.
- Integration role: Accelerates per-sample predictor/add stage with modulo-style mask (`and` after add).
- Risks/edge cases: Uses non-saturating add then mask (wrap semantics by design); behavior depends on caller mask choice.
- Study notes: Good candidate for unit tests around odd lengths and boundary masks (`0xFFFF`, smaller bit masks).

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/idct.h`
- Purpose: Header exposing AArch64 NEON “simple IDCT” entry points.
- Important symbols/configuration: `ff_simple_idct_neon`, `ff_simple_idct_put_neon`, `ff_simple_idct_add_neon`.
- Dependencies: Used by `idctdsp_init_aarch64.c`.
- Integration role: Compile-time contract between C initializer and assembly/C implementations elsewhere.
- Risks/edge cases: None in header itself; mismatch risk if symbol signatures drift.
- Study notes: Keep synchronized with implementation and IDCTDSP context expectations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/idctdsp_init_aarch64.c`
- Purpose: Initializes generic IDCTDSP AArch64 NEON functions.
- Important symbols/configuration: `ff_idctdsp_init_aarch64`; conditional assignment of simple IDCT based on `lowres`, `high_bit_depth`, and `idct_algo`; always sets clamped pixel ops when NEON exists.
- Dependencies: CPU detection, `idct.h`, `idctdsp.h`, codec context flags.
- Integration role: Bridges codec-level IDCT policy to architecture-specific kernels.
- Risks/edge cases: Algorithm selection depends on `idct_algo` enum; high-bit-depth bypasses simple NEON IDCT path.
- Study notes: Validate interactions with codec options (`-idct`) and lowres decode modes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/idctdsp_neon.S`
- Purpose: NEON pixel-domain post-IDCT helpers: clamp/convert and add-clamped operations for 8x8 blocks.
- Important symbols/configuration: `ff_put_pixels_clamped_neon`, `ff_put_signed_pixels_clamped_neon`, `ff_add_pixels_clamped_neon`.
- Dependencies: `asm.S`; function pointers set by `idctdsp_init_aarch64.c`.
- Integration role: Final stage writing reconstructed coefficients to pixel buffers.
- Risks/edge cases: Assumes fixed 8x8 block layout and stride stepping; saturation behavior (`sqxtn/sqxtun`) is intentional and must match scalar semantics.
- Study notes: Compare lane-level clamp behavior with C reference for negative/overflow values.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/me_cmp_init_aarch64.c`
- Purpose: Initializes motion-estimation comparison function tables for AArch64 NEON (and optional dotprod overrides).
- Important symbols/configuration: `ff_me_cmp_init_aarch64`; assigns SAD/SSE/VSAD/VSSE/NSSE/median functions and subpel variants; wrappers `nsse{16,8}_neon_wrapper` pull `nsse_weight`.
- Dependencies: `mpegvideoenc.h`, CPU flags, `HAVE_DOTPROD`.
- Integration role: Supplies core block cost metrics for motion search.
- Risks/edge cases: Wrapper permits null `MPVEncContext` with default weight 8; table indices must match ME framework conventions.
- Study notes: When tuning ME behavior, audit both base and dotprod override paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/me_cmp_neon.S`
- Purpose: Large NEON implementation set for motion-comparison metrics (SAD/SSE/VSAD/VSSE/NSSE/median), including subpel interpolated variants and optional dotprod accelerations.
- Important symbols/configuration: `ff_pix_abs*`, `sse*`, `vsad*`, `vsse*`, `nsse*`, `pix_median_abs*`, plus `*_dotprod` under `HAVE_DOTPROD`.
- Dependencies: `asm.S`, CPU feature gating in init file.
- Integration role: Hot-path metric engine for motion estimation in encoders.
- Risks/edge cases: Extremely complex unrolled/vectorized loops; correctness is sensitive to carryover state between rows and mixed scalar/vector cleanup; stack/LR signing path in `nsse*` must remain ABI-safe.
- Study notes: Start by validating one metric family end-to-end (e.g., `ff_pix_abs16_*`) before touching cross-coupled metrics like NSSE.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/mpegaudiodsp_init.c`
- Purpose: NEON dispatch initializer for MPEG audio synthesis window application.
- Important symbols/configuration: `ff_mpadsp_init_aarch64`; assigns `apply_window_fixed` and `apply_window_float`.
- Dependencies: `mpegaudiodsp.h`, CPU detection, external assembly functions.
- Integration role: Connects decoder synthesis stage to SIMD window kernels.
- Risks/edge cases: None notable in init logic; feature gating only on NEON.
- Study notes: Useful anchor when tracing MP3 synthesis pipeline from C into asm.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/mpegaudiodsp_neon.S`
- Purpose: NEON implementations of MPEG audio windowing for fixed-point and float pipelines.
- Important symbols/configuration: shared `apply_window` macro instantiations (`fixed`, `float`), `tbl_rev128_s`, fixed-point constants (`FRAC_BITS`, `WFRAC_BITS`, `OUT_SHIFT`), specialized macro sets for multiply/round behavior.
- Dependencies: `asm.S`; dispatch from `mpegaudiodsp_init.c`.
- Integration role: Computes synthesis output samples with architecture-optimized multiply-accumulate loops and dithering support (fixed path).
- Risks/edge cases: Fixed-point rounding/dither state handling is subtle; incorrect macro variant pairing could cause audible artifacts.
- Study notes: Study fixed and float instantiations side-by-side to understand what logic is shared vs replaced by macro redefinition.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/mpegvideoencdsp_init.c`
- Purpose: Initializes AArch64 NEON encoder DSP helpers for MPEG video.
- Important symbols/configuration: `ff_mpegvideoencdsp_init_aarch64`; assigns `pix_sum` and `pix_norm1`, with optional dotprod override for `pix_norm1`.
- Dependencies: `mpegvideoencdsp.h`, CPU detection, `HAVE_DOTPROD`.
- Integration role: Supplies fast block-statistics primitives used during encoding decisions.
- Risks/edge cases: Dotprod override changes numeric path; regression tests should compare against non-dotprod for determinism tolerance.
- Study notes: Check companion implementation files for `ff_pix_sum16_neon`/`ff_pix_norm1_neon` when analyzing encoder cost-model changes.

