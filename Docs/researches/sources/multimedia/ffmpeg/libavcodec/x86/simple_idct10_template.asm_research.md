# Research: sources/multimedia/ffmpeg/libavcodec/x86/simple_idct10_template.asm

Source group: `group-023478-b1c264972c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideo.c`
- **Purpose:** x86 inline-asm unquantization kernels for MPEG/H.263 decode paths, plus runtime function-pointer wiring.
- **Important symbols/config:** `dct_unquantize_*_{sse2,ssse3}`, `SPLATW`, `ff_mpeg2_non_linear_qscale`, `ff_mpv_unquantize_init_x86`, `bitexact` gate.
- **Dependencies:** `MPVContext` fields (`block_last_index`, scan tables, matrices, DC scales), x86 CPU flag helpers/macros, `mpegvideo_unquantize.h`.
- **Integration role:** fills `MPVUnquantDSPContext` callbacks used in MPEG video reconstruction.
- **Risks:** inline asm correctness/alignment assumptions (`movdqa`), signed rounding semantics, mismatch-control parity behavior, CPU feature mis-detection impact.
- **Study notes:** compare each SIMD formula with scalar reference for H.263/MPEG1/MPEG2 edge cases (`h263_aic`, `ac_pred`, intra DC handling).

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideoenc.c`
- **Purpose:** x86 entry point selecting DCT quantize implementation for MPEG encoder.
- **Important symbols/config:** `inv_zigzag_direct16`, dual include of `mpegvideoenc_template.c` via `RENAME` + `COMPILE_TEMPLATE_SSSE3`, `ff_dct_encode_init_x86`.
- **Dependencies:** `MPVEncContext`, CPU flags (`INLINE_SSE2`, `INLINE_SSSE3`), DCT algo setting.
- **Integration role:** binds `s->dct_quantize` to SSE2/SSSE3 implementation when encoder settings allow.
- **Risks:** template-generated symbol collisions if macros drift; runtime selection order (SSSE3 overriding SSE2) must remain intentional.
- **Study notes:** inspect generated `_sse2` and `_ssse3` objects to verify identical API/behavior except instruction set.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideoenc_template.c`
- **Purpose:** core SIMD DCT+quantize routine template for MPEG encoder blocks.
- **Important symbols/config:** `RENAME(dct_quantize)`, macros `SAVE_SIGN/RESTORE_SIGN`, branches for H.263 vs MPEG quantization, `last_non_zero_p1`, overflow check against `max_qcoeff`, large permutation tail by `idsp.perm_type`.
- **Dependencies:** `ff_fdct_sse2`, optional `ff_mpv_denoise_dct_sse2`, quant matrices/bias tables from `MPVEncContext`.
- **Integration role:** produces per-ISA quantizer used in motion-estimation/encoding pipeline.
- **Risks:** very high complexity in inline asm + permutation tables; easy regression in coefficient ordering or overflow signaling.
- **Study notes:** validate with bitexact tests across `FF_IDCT_PERM_*` modes and intra/inter blocks.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideoencdsp.asm`
- **Purpose:** external asm helpers for MPEG encoding DSP primitives.
- **Important symbols/config:** `ff_add_8x8basis_ssse3`, `ff_mpv_denoise_dct_sse2`, `ff_pix_sum16_{sse2,xop}`, `ff_pix_norm1_sse2`.
- **Dependencies:** x86util macro framework, caller-provided buffers/strides, optional XOP.
- **Integration role:** accelerates denoise, metric computations, and basis updates used by encoder RDO/motion stages.
- **Risks:** scale-path split (`huge_scale`) and signed arithmetic saturation can diverge from C if constants/rounding change.
- **Study notes:** benchmark and verify numeric equivalence for small/large scale, especially denoise accumulation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideoencdsp.h`
- **Purpose:** declaration bridge for x86 external MPEG encode DSP symbol(s).
- **Important symbols/config:** `ff_mpv_denoise_dct_sse2` prototype, `EXTERN` visibility macro.
- **Dependencies:** internal attribute header and fixed-size integer types.
- **Integration role:** lets C init code call asm function safely.
- **Risks:** signature drift between asm/C would silently corrupt stack/register usage.
- **Study notes:** keep this header authoritative for asm-exported calling convention.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/mpegvideoencdsp_init.c`
- **Purpose:** runtime CPU dispatch for MPEG encoder DSP context.
- **Important symbols/config:** sets `denoise_dct`, `pix_sum`, `pix_norm1`, `try_8x8basis`, `draw_edges`, `add_8x8basis`; inline SSSE3 helpers `try_8x8basis_ssse3`/`draw_edges_ssse3`.
- **Dependencies:** `MpegvideoEncDSPContext`, codec flags (`BITEXACT`), bit depth, CPU flags.
- **Integration role:** central policy deciding which optimized kernels are safe/allowed.
- **Risks:** inline `draw_edges` has width-specific control flow (4/8/16) and assumes valid borders; bitexact gating must match reference expectations.
- **Study notes:** test all width modes and >8-bit paths (where draw_edges is intentionally not used).

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/opusdsp.asm`
- **Purpose:** FMA3 asm kernels for Opus deemphasis and postfilter.
- **Important symbols/config:** `opus_deemphasis`, `opus_postfilter`, heavy `fmaddps` pipeline, ABI-specific arg handling.
- **Dependencies:** `x86util.asm`, FMA3-capable CPUs, float buffer layout assumptions.
- **Integration role:** fast post-processing in Opus decode DSP.
- **Risks:** strict dependence on alignment/length multiples in loop structure; state propagation in deemphasis must remain exact.
- **Study notes:** cross-check with scalar Opus DSP for short tails and state carry between calls.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/opusdsp_init.c`
- **Purpose:** binds Opus DSP callbacks to FMA3 implementations.
- **Important symbols/config:** `ff_opus_dsp_init_x86`, `EXTERNAL_FMA3`.
- **Dependencies:** `OpusDSP` context and x86 CPU detection.
- **Integration role:** toggles optimized `postfilter` and `deemphasis`.
- **Risks:** none complex; mostly dispatch correctness.
- **Study notes:** verify fallback remains active on non-FMA3 hardware.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/pixblockdsp.asm`
- **Purpose:** SIMD pixel block load/difference primitives.
- **Important symbols/config:** `get_pixels` (u8->s16 expansion), `diff_pixels` (s1-s2).
- **Dependencies:** SSE2, stride-based addressing.
- **Integration role:** feeds transform/quantization stages with signed block data.
- **Risks:** assumes 8x8 processing shape and unaligned-safe loads where used.
- **Study notes:** validate for odd strides and boundary-safe caller behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/pixblockdsp_init.c`
- **Purpose:** dispatch initialization for pixel block DSP.
- **Important symbols/config:** assigns `get_pixels{,_unaligned}` and `diff_pixels{,_unaligned}` under SSE2.
- **Dependencies:** `PixblockDSPContext`, `high_bit_depth` flag.
- **Integration role:** enables fast block extraction/diff in 8-bit workflows.
- **Risks:** `get_pixels` intentionally disabled for high bit depth; callers must honor that.
- **Study notes:** ensure high-bit-depth pipelines never hit 8-bit SSE2 loader.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/pngdsp.asm`
- **Purpose:** x86 kernels for PNG row operations.
- **Important symbols/config:** `add_bytes_l2_sse2`, `png_add_paeth_prediction_ssse3`.
- **Dependencies:** SSE2/SSSE3, `pw_255` mask, PNG filter semantics.
- **Integration role:** accelerates de-filtering stages in PNG decode.
- **Risks:** Paeth predictor vectorization is control-heavy; boundary conditions depend on `bpp` and width assumptions.
- **Study notes:** compare outputs with reference for `bpp` variants and narrow widths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/pngdsp_init.c`
- **Purpose:** CPU-based binding of PNG DSP function pointers.
- **Important symbols/config:** sets `add_bytes_l2` (SSE2) and `add_paeth_prediction` (SSSE3).
- **Dependencies:** `PNGDSPContext`, CPU flags.
- **Integration role:** injects optimized row filters.
- **Risks:** minimal; dispatch only.
- **Study notes:** test mixed CPU feature sets where only SSE2 is present.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/proresdsp.asm`
- **Purpose:** SIMD ProRes 10-bit IDCT put implementation (x86_64 only), using shared simple-idct10 template constants.
- **Important symbols/config:** `prores_idct_put_10_{sse2,avx}`, `IDCT_FN` macro instantiation, `_hi` constants.
- **Dependencies:** `simple_idct10_template.asm`, external coefficient tables, SSE2/AVX.
- **Integration role:** core inverse transform+store path in ProRes decode.
- **Risks:** template coupling: constant naming/layout mismatch would break numerics.
- **Study notes:** validate clip range and permutation assumptions for 10-bit output.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/proresdsp_init.c`
- **Purpose:** selects ProRes IDCT implementation by CPU and bit depth.
- **Important symbols/config:** sets `idct_permutation_type = FF_IDCT_PERM_TRANSPOSE`, chooses SSE2 then AVX.
- **Dependencies:** `ProresDSPContext`, `bits_per_raw_sample`, CPU flags.
- **Integration role:** wires decoding transform kernel for 10-bit streams.
- **Risks:** only active on x86_64 and 10-bit; unsupported cases rely on generic path.
- **Study notes:** confirm AVX override order is intentional and tested.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/qpel.asm`
- **Purpose:** simple L2 quarterpel blend helpers (`put`/`avg`) for 8x8 and 16x16.
- **Important symbols/config:** macro `PIXELS_L2`, emitted funcs like `ff_put_pixels16x16_l2_sse2`.
- **Dependencies:** MMXEXT/SSE2.
- **Integration role:** utility kernels consumed by higher-level qpel mc wrappers.
- **Risks:** none major; correctness tied to stride/loop count assumptions.
- **Study notes:** this file is foundational glue for `qpeldsp_init.c` generated wrappers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/qpel.h`
- **Purpose:** declarations for qpel L2 pixel helpers.
- **Important symbols/config:** prototypes for `put/avg` 8x8 MMXEXT and 16x16 SSE2 variants, hidden visibility guards.
- **Dependencies:** `attributes_internal.h`.
- **Integration role:** interface used by qpeldsp init/generator macros.
- **Risks:** prototype mismatch with asm exports.
- **Study notes:** keep visibility wrappers consistent with linkage model.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/qpeldsp.asm`
- **Purpose:** main MPEG4 qpel filter kernels (horizontal, vertical, combined, rnd/no_rnd/avg/put).
- **Important symbols/config:** many macros (`PUT_NO_RND_PIXELS_L2`, `MPEG4_QPEL*_LOWPASS`, `QPEL_V_LOW`), coefficient/shuffle tables.
- **Dependencies:** MMXEXT/SSE2/SSSE3, coefficient constants, x86util macros.
- **Integration role:** provides low-level interpolation math used by generated motion-comp wrappers.
- **Risks:** macro-heavy codegen can hide bugs; rounding mode differences (`pw_16` vs `pw_15`) are behavior-critical.
- **Study notes:** verify each qpel position against scalar reference; pay attention to l2 offset handling.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/qpeldsp_init.c`
- **Purpose:** constructs qpel function matrix (`put/avg/put_no_rnd`, size 8/16, subpel positions) and dispatches by CPU.
- **Important symbols/config:** large macro system `QPEL_H/V/HV`, `SET_*_QPEL_FUNCS`, tables `*_qpel_pixels_tab`.
- **Dependencies:** qpel/fpel helper symbols, CPU flags.
- **Integration role:** maps codec motion-comp requests to concrete SIMD functions.
- **Risks:** table-index mapping correctness is delicate; miswired indices produce visually subtle artifacts.
- **Study notes:** regression-test all 16 subpel positions for both block sizes and op types.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/rv34dsp.asm`
- **Purpose:** RV30/40 inverse transform and DC add optimized kernels.
- **Important symbols/config:** `rv34_idct_dc_noround_sse2`, `rv34_idct_add_ssse3`, `rv34_idct_dc_add_{sse2,sse4}`, transform constants/macros.
- **Dependencies:** SSE2/SSSE3/SSE4, small constant tables.
- **Integration role:** reconstruction stage for RV34 decoding.
- **Risks:** fixed-point transform constants/rounding must match bitstream spec precisely.
- **Study notes:** compare DC-only and full-IDCT paths separately; SSE4 version mainly optimizes stores (`pextrd`).

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/rv34dsp_init.c`
- **Purpose:** runtime assignment of RV34 transform callbacks.
- **Important symbols/config:** sets `rv34_inv_transform_dc`, `rv34_idct_dc_add`, `rv34_idct_add`.
- **Dependencies:** `RV34DSPContext`, SSE2/SSSE3/SSE4 flags.
- **Integration role:** chooses fastest valid RV34 transform path.
- **Risks:** staged override (`sse2` then `sse4`) must remain ordered.
- **Study notes:** test decode parity across all CPU tiers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/rv40dsp.asm`
- **Purpose:** RV40 qpel interpolation + weighted prediction kernels.
- **Important symbols/config:** `FILTER_H/V` (SSE2), `FILTER_SSSE3`, `RV40_WEIGHT` macro family (`rnd`/`nornd`, 8/16), sixtap filter tables.
- **Dependencies:** SSE2/SSSE3, PIC/non-PIC table addressing paths.
- **Integration role:** motion compensation hot path for RV40.
- **Risks:** coefficient table offsets and PIC handling are error-prone; weighted path has two arithmetic modes (5-bit/14-bit assumptions).
- **Study notes:** validate both interpolation and weight functions under PAL-like simplified weights and general weights.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/rv40dsp_init.c`
- **Purpose:** binds RV40 qpel/chroma/weight function tables.
- **Important symbols/config:** macro-generated declarations/assignments (`QPEL_MC_DECL/SET`), special `mc33` workaround mapping.
- **Dependencies:** RV34DSP context tables, hpel helpers, SSE2/SSSE3 symbols.
- **Integration role:** populates per-position MC tables used by decoder.
- **Risks:** very table-driven; wrong slot writes break only specific MV fractions, hard to spot quickly.
- **Study notes:** exhaustive table validation is key (all positions, both sizes, put/avg).

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/sbcdsp.asm`
- **Purpose:** SBC encoder SIMD primitives: analysis filterbanks and scalefactor extraction.
- **Important symbols/config:** `sbc_analyze_4_sse2`, `sbc_analyze_8_sse2`, `sbc_calc_scalefactors_sse4`, `ANALYZE_MAC`.
- **Dependencies:** SSE2/SSE4, fixed-point constants from caller.
- **Integration role:** accelerates SBC encode psychoacoustic front-end pieces.
- **Risks:** scalefactor path uses float exponent trick; relies on exact representability assumptions.
- **Study notes:** compare against scalar for all `subbands`/`blocks` combinations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/sbcdsp_init.c`
- **Purpose:** dispatches SBC DSP hooks to SSE implementations.
- **Important symbols/config:** `ff_sbcdsp_init_x86`, assigns analyze funcs (SSE2) and scalefactors (SSE4).
- **Dependencies:** `SBCDSPContext`, CPU flags.
- **Integration role:** enables optimized SBC encoding steps.
- **Risks:** low; dispatch only.
- **Study notes:** ensure fallback paths exist when SSE4 missing.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/sbrdsp.asm`
- **Purpose:** broad AAC SBR SIMD suite (energy sums, HF generation/noise, QMF shuffles/deinterleave, autocorrelation).
- **Important symbols/config:** `sbr_sum_square`, `sbr_hf_g_filt`, `sbr_hf_gen`, `sbr_hf_apply_noise_[0..3]`, `sbr_qmf_*`, `sbr_autocorrelate_{sse,sse3}`.
- **Dependencies:** SSE/SSE2/SSE3, external tables (`sbr_noise_table`, masks), PIC handling.
- **Integration role:** performance-critical SBR decode stage operations.
- **Risks:** many small kernels with tight numeric behavior; lane/shuffle sign masks can introduce subtle spectral artifacts if altered.
- **Study notes:** verify function-by-function against reference vectors; noise application and autocorrelation are especially sensitive.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/sbrdsp_init.c`
- **Purpose:** installs SBR SIMD callbacks by CPU tier.
- **Important symbols/config:** SSE block assigns many core ops; SSE2 adds noise/QMF helpers; SSE3 upgrades autocorrelation.
- **Dependencies:** `SBRDSPContext`, CPU flags.
- **Integration role:** orchestrates best available SBR implementation set.
- **Risks:** partial overrides require consistent ABI across variants.
- **Study notes:** test mixed feature machines (e.g., SSE2 without SSE3) for complete callback coverage.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/simple_idct.asm`
- **Purpose:** classic SSE2 simple IDCT (mainly x86_32 path here), with `idct`, `idct_put`, `idct_add`.
- **Important symbols/config:** huge macro graph (`DC_COND_IDCT`, `Z_COND_IDCT`, `IDCT*`), constants `C0..C7`, row/col shifts.
- **Dependencies:** x86util, constant tables, pixel output buffers.
- **Integration role:** generic inverse DCT fallback/implementation for multiple codecs.
- **Risks:** extremely macro-dense and architecture-conditional; easy to break corner-case fast paths.
- **Study notes:** prioritize understanding DC-only shortcuts and zero-coefficient conditional branches.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/simple_idct.h`
- **Purpose:** public prototypes for x86 simple IDCT family (8/10/12-bit, put/add variants, SSE2/AVX).
- **Important symbols/config:** function declarations for `ff_simple_idct*`.
- **Dependencies:** standard integer/ptr types.
- **Integration role:** shared interface for init code and codec-specific DSP modules.
- **Risks:** prototype drift with asm symbols.
- **Study notes:** useful map of available transform entry points by bit depth and ISA.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/simple_idct10.asm`
- **Purpose:** x86_64 SIMD IDCT implementations for 8/10/12-bit style outputs, including ProRes-oriented clipping behavior.
- **Important symbols/config:** constants (`w*`, `pd_round_*`), includes `simple_idct10_template.asm`, emits SSE2 and AVX variants.
- **Dependencies:** shared template and external clip constants (`pw_1023`, `pw_4095`, etc.).
- **Integration role:** main modern x86_64 simple-idct backend used by multiple codecs.
- **Risks:** dual constant sets (`_hi/_lo`) and template reuse require strict naming consistency.
- **Study notes:** map which entry point uses which shift/clip tuple (`IDCT_FN` args) to understand format differences.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/simple_idct10_template.asm`
- **Purpose:** reusable macro template implementing the 1D/2D IDCT core and output actions.
- **Important symbols/config:** `define_constants`, `IDCT_1D`, `IDCT_FN`, transpose and sum/sub pack helpers.
- **Dependencies:** included by concrete asm files with predeclared constants/sections.
- **Integration role:** code generation backbone for simple_idct10/prores idct flavors.
- **Risks:** template parameter misuse can silently alter rounding/clipping semantics.
- **Study notes:** understand `IDCT_FN` parameters first; they control most behavior variation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/snowdsp.asm`
- **Purpose:** SSSE3 kernel for Snow codec inner add-yblock operation.
- **Important symbols/config:** `ff_snow_inner_add_yblock_ssse3`, width-specialized loops (8/16), OBMC weighting constants (`FRAC_BITS`, `LOG2_OBMC_MAX`).
- **Dependencies:** x86util, caller-provided block pointers/lines.
- **Integration role:** optimized reconstruction blend in Snow decoder.
- **Risks:** strict constraints on block width/stride assumptions; falls back to C for unsupported cases.
- **Study notes:** trace prologue macros carefully to understand register/stack differences on x86_32 vs x86_64.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/snowdsp_init.c`
- **Purpose:** initializes Snow DWT/DSP x86 optimizations (inline MMXEXT + external SSSE3).
- **Important symbols/config:** inline `horizontal_compose97i` and optional `vertical_compose97i` (7-reg constraint), `inner_add_yblock` assignment.
- **Dependencies:** `SnowDWTContext`, CPU flags, inline asm availability.
- **Integration role:** installs wavelet compose and block-add accelerators.
- **Risks:** heavy inline MMX asm maintenance burden; architecture/ABI conditionals can bit-rot.
- **Study notes:** this file mixes algorithmic wavelet code and asm intrinsics; test coverage for MMXEXT paths is important.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/svq1enc.asm`
- **Purpose:** SSE2 SSD metric between signed int8 and int16 vectors for SVQ1 encoder.
- **Important symbols/config:** `ssd_int8_vs_int16`, loop subtracting 8 samples at a time, `pmaddwd` accumulation.
- **Dependencies:** SSE2, expected buffer sizing by caller.
- **Integration role:** distortion metric primitive in encode decision logic.
- **Risks:** size handling assumes multiples consistent with caller; signed expansion trick must stay correct.
- **Study notes:** simple, good candidate for scalar/SIMD equivalence spot-check.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/svq1enc_init.c`
- **Purpose:** binds SVQ1 encoder DSP metric to SSE2.
- **Important symbols/config:** sets `c->ssd_int8_vs_int16`.
- **Dependencies:** `SVQ1EncDSPContext`, CPU flags.
- **Integration role:** enables SIMD distortion scoring.
- **Risks:** minimal dispatch-only.
- **Study notes:** confirm fallback remains for non-SSE2 CPUs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/synth_filter.asm`
- **Purpose:** optimized inner synthesis filter for DCA decoder (SSE2/AVX/FMA3 variants).
- **Important symbols/config:** `synth_filter_inner_*`, macros `INNER_LOOP`, `SYNTH_FILTER`, dual-loop window accumulation with optional FMA.
- **Dependencies:** x86util, buffer/window layout contract from caller.
- **Integration role:** hot DSP kernel after IMDCT in synthesis stage.
- **Risks:** pointer arithmetic and offset wrapping are complex; wrong offset math causes hard-to-debug audio artifacts.
- **Study notes:** compare SSE2/AVX/FMA3 outputs bitwise or tolerance-based to detect ISA divergence.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/synth_filter_init.c`
- **Purpose:** wraps `ff_synth_filter_inner_*` into full synth-filter callback and dispatches by CPU.
- **Important symbols/config:** macro `SYNTH_FILTER_FUNC`, assignments preferring `fma3` over `avx` over `sse2`.
- **Dependencies:** `SynthFilterContext`, `AVTX` IMDCT callback.
- **Integration role:** codec-facing entry that runs IMDCT then optimized filter.
- **Risks:** offset update (`(*offset - 32) & 511`) must stay synchronized with asm expectations.
- **Study notes:** verify that all variants produce equivalent output for same IMDCT input.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/takdsp.asm`
- **Purpose:** SIMD decorrelation kernels for TAK audio decode.
- **Important symbols/config:** `tak_decorrelate_{ls,sr,sm}_{sse2,avx2}`, `tak_decorrelate_sf_{sse4,avx2}`, `pd_128` rounding constant.
- **Dependencies:** SSE2/SSE4/AVX2, integer sample buffers.
- **Integration role:** channel decorrelation stage in TAK pipeline.
- **Risks:** arithmetic order/rounding in `sf` path sensitive to shift/factor correctness.
- **Study notes:** confirm saturation/overflow expectations against scalar for high-amplitude samples.

## FILE: `sources/multimedia/ffmpeg/libavcodec/x86/takdsp_init.c`
- **Purpose:** runtime dispatch for TAK decorrelation kernels.
- **Important symbols/config:** progressive override from SSE2/SSE4 to AVX2 fast variants.
- **Dependencies:** `TAKDSPContext`, CPU feature flags.
- **Integration role:** chooses best implementation per operation.
- **Risks:** AVX2-fast gating assumes platform’s AVX2 is performant/stable; fallback behavior must remain intact.
- **Study notes:** test mixed ISA availability (SSE4 without AVX2, etc.) to ensure complete callback assignment.

