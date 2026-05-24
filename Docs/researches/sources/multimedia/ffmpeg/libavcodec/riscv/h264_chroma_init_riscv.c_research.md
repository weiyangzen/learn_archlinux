# Research: sources/multimedia/ffmpeg/libavcodec/riscv/h264_chroma_init_riscv.c

Source group: `group-023460-5a6a228a52c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/riscv/Makefile`
- **Purpose:** Build manifest for RISC-V `libavcodec` DSP/codec optimizations.
- **Key symbols/config:** `OBJS-*` for init C shims, `RV-OBJS-*` for scalar RV extensions (e.g., Zbb), `RVV-OBJS-*` for vector code, `RVVB-OBJS-*` for RVV+bitmanip variants, `SHLIBOBJS += riscv/cpu_common.o`.
- **Dependencies/integration:** Tied to FFmpeg `CONFIG_*` feature toggles and per-CPU dispatch in corresponding `*_init.c`.
- **Risks/study notes:** Feature matrix is large; object selection mistakes can silently disable optimized paths or create unresolved symbols.

### `sources/multimedia/ffmpeg/libavcodec/riscv/aacencdsp_init.c`
- **Purpose:** Runtime dispatch for AAC encoder DSP on RISC-V.
- **Key symbols/config:** `ff_aacenc_dsp_init_riscv`; sets `AACEncDSPContext.abs_pow34` and `quant_bands`.
- **Dependencies/integration:** Depends on `av_get_cpu_flags()`, `AV_CPU_FLAG_RVV_F32`, `AV_CPU_FLAG_RVB`, and RVV asm symbols.
- **Risks/study notes:** Strict gating (requires both RVV F32 and RVB) may skip usable implementations on partial-feature CPUs.

### `sources/multimedia/ffmpeg/libavcodec/riscv/aacencdsp_rvv.S`
- **Purpose:** RVV implementations of AAC encoder primitives.
- **Key symbols/config:** `ff_abs_pow34_rvv`, `ff_aac_quant_bands_rvv`; uses `zve32f` + `zba`; quant path has signed/unsigned loop variants.
- **Dependencies/integration:** Called via `aacencdsp_init.c` function pointers.
- **Risks/study notes:** Assumes float/rounding behavior (`rtz` conversion); signedness branch logic is performance-critical and easy to break.

### `sources/multimedia/ffmpeg/libavcodec/riscv/aacpsdsp_init.c`
- **Purpose:** Runtime setup for AAC Parametric Stereo DSP functions.
- **Key symbols/config:** `ff_psdsp_init_riscv`; selectively assigns `add_squares`, `mul_pair_single`, hybrid analysis/synthesis, interpolate callbacks.
- **Dependencies/integration:** Multi-flag checks (`RVV_I32/F32/I64`, `RVB`) map to different kernels.
- **Risks/study notes:** Non-uniform feature gates can create mixed scalar/vector execution paths; test per-flag combination.

### `sources/multimedia/ffmpeg/libavcodec/riscv/aacpsdsp_rvv.S`
- **Purpose:** RVV kernels for PS math (analysis/synthesis/interleave/interpolate).
- **Key symbols/config:** `ff_ps_add_squares_rvv`, `ff_ps_mul_pair_single_rvv`, `ff_ps_hybrid_*`, `ff_ps_stereo_interpolate_rvv`; heavy use of segmented loads/stores and macro-unrolled filter ops.
- **Dependencies/integration:** Requires exact data layout assumptions from AAC PS code (`[2]` complex pairs, filter strides).
- **Risks/study notes:** Complex register pressure and mixed scalar FP spill logic; high regression risk from ABI or layout changes.

### `sources/multimedia/ffmpeg/libavcodec/riscv/ac3dsp_init.c`
- **Purpose:** Dispatch AC-3 DSP primitives across RVB/RVV/RVV+ZVBB.
- **Key symbols/config:** `ff_ac3dsp_init_riscv`; assigns exponent min, exponent extraction, float/int butterfly sums, float->fixed24.
- **Dependencies/integration:** Compile-time guards (`HAVE_RV_ZVBB`, `__riscv_xlen >= 64`) plus runtime flags.
- **Risks/study notes:** Layered fallback/override ordering matters; easy to accidentally override a better kernel.

### `sources/multimedia/ffmpeg/libavcodec/riscv/ac3dsp_rvb.S`
- **Purpose:** Scalar RVB (Zbb) AC-3 helpers.
- **Key symbols/config:** `ff_ac3_exponent_min_rvb`, `ff_extract_exponents_rvb`.
- **Dependencies/integration:** Used as baseline optimized path before RVV overrides.
- **Risks/study notes:** `extract_exponents` depends on `clz` math with `__riscv_xlen` adjustment; verify on 32/64-bit builds.

### `sources/multimedia/ffmpeg/libavcodec/riscv/ac3dsp_rvv.S`
- **Purpose:** RVV implementations for AC-3 exponent, conversion, and butterfly power sums.
- **Key symbols/config:** `ff_ac3_exponent_min_rvv`, `ff_float_to_fixed24_rvv`, `ff_sum_square_butterfly_{int32,float}_rvv`.
- **Dependencies/integration:** Int32 butterfly available only on RV64 (`__riscv_xlen >= 64`).
- **Risks/study notes:** Reduction correctness and overflow behavior are critical; confirm numerical parity with C reference.

### `sources/multimedia/ffmpeg/libavcodec/riscv/ac3dsp_rvvb.S`
- **Purpose:** RVV+ZVBB accelerated exponent extraction.
- **Key symbols/config:** `ff_extract_exponents_rvvb`; uses vector `vclz` + narrowing pipeline.
- **Dependencies/integration:** Enabled only when `AV_CPU_FLAG_RV_ZVBB` is present.
- **Risks/study notes:** Narrowing and constant offset (`24-32`) are architecture-sensitive assumptions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/alacdsp_init.c`
- **Purpose:** Dispatch ALAC decoder DSP routines.
- **Key symbols/config:** `ff_alacdsp_init_riscv`; sets stereo decorrelation and extra-bit append functions.
- **Dependencies/integration:** Requires RVV I32 + RVB and RV64 compile-time (`__riscv_xlen == 64`).
- **Risks/study notes:** Entire optimization path is RV64-only; RV32 falls back fully.

### `sources/multimedia/ffmpeg/libavcodec/riscv/alacdsp_rvv.S`
- **Purpose:** RVV ALAC kernels for stereo decorrelation and extra bits merge.
- **Key symbols/config:** `ff_alac_decorrelate_stereo_rvv`, `ff_alac_append_extra_bits_{mono,stereo}_rvv`.
- **Dependencies/integration:** Expects pointer arrays `buffer[2]`, `extra_bits_buf[2]` ABI/layout.
- **Risks/study notes:** Shift/or logic modifies samples in place; check sign/overflow expectations against ALAC spec.

### `sources/multimedia/ffmpeg/libavcodec/riscv/audiodsp_init.c`
- **Purpose:** Runtime setup for generic audio vector ops.
- **Key symbols/config:** assigns `scalarproduct_int16`, `vector_clip_int32`, optional `vector_clipf`.
- **Dependencies/integration:** RVV I32 + RVB required; float clip requires RVV F32.
- **Risks/study notes:** Different flag requirements for int vs float clips can cause mixed behavior across hosts.

### `sources/multimedia/ffmpeg/libavcodec/riscv/audiodsp_rvv.S`
- **Purpose:** RVV kernels for scalar product and clipping.
- **Key symbols/config:** `ff_scalarproduct_int16_rvv`, `ff_vector_clip_int32_rvv`, `ff_vector_clipf_rvv`.
- **Dependencies/integration:** Called from `AudioDSPContext`.
- **Risks/study notes:** Accumulator width/reduction behavior in scalar product should be verified for long vectors.

### `sources/multimedia/ffmpeg/libavcodec/riscv/blockdsp_init.c`
- **Purpose:** Dispatch block clear/fill routines.
- **Key symbols/config:** assigns `clear_block`, `clear_blocks`, `fill_block_tab[16/8]`.
- **Dependencies/integration:** Requires RVV I64 and `ff_rv_vlen_least(128)`.
- **Risks/study notes:** VLEN constraint is strict; low-VLEN hardware uses generic C path.

### `sources/multimedia/ffmpeg/libavcodec/riscv/blockdsp_rvv.S`
- **Purpose:** RVV clear/fill operations for block buffers.
- **Key symbols/config:** `ff_clear_block_rvv`, `ff_clear_blocks_rvv`, `ff_fill_block16_rvv`, `ff_fill_block8_rvv`.
- **Dependencies/integration:** Assumes specific block sizes/strides from `BlockDSPContext`.
- **Risks/study notes:** `fill_block8` uses strided 64-bit stores; verify behavior for odd line strides.

### `sources/multimedia/ffmpeg/libavcodec/riscv/bswapdsp_init.c`
- **Purpose:** Dispatch byte-swap buffer functions.
- **Key symbols/config:** `bswap_buf` (32-bit), `bswap16_buf`; RVB baseline and RVV/ZVBB upgrades.
- **Dependencies/integration:** Conditional on `HAVE_RV`, RV64 for scalar 32-bit path.
- **Risks/study notes:** Override precedence (`rvvb` replacing both 16/32) is intentional; keep when refactoring.

### `sources/multimedia/ffmpeg/libavcodec/riscv/bswapdsp_rvb.S`
- **Purpose:** Scalar RVB 32-bit byteswap loop wrapper.
- **Key symbols/config:** `ff_bswap32_buf_rvb`; delegates to `bswap32_rvb` macro.
- **Dependencies/integration:** Pulls helper from `libavutil/riscv/bswap_rvb.S`.
- **Risks/study notes:** Only built for RV64; RV32 relies on other implementations.

### `sources/multimedia/ffmpeg/libavcodec/riscv/bswapdsp_rvv.S`
- **Purpose:** RVV 16-bit byteswap implementation.
- **Key symbols/config:** `ff_bswap16_buf_rvv` via shifts/or.
- **Dependencies/integration:** Used when RVV I32 + RVB present and no ZVBB override.
- **Risks/study notes:** Manual swap is slower than `vrev8`; superseded by RVVB when available.

### `sources/multimedia/ffmpeg/libavcodec/riscv/bswapdsp_rvvb.S`
- **Purpose:** RVV+ZVBB byteswap via vector byte-reverse instruction.
- **Key symbols/config:** `ff_bswap32_buf_rvvb`, `ff_bswap16_buf_rvvb`; `vrev8.v`.
- **Dependencies/integration:** Top-performance path from init dispatch.
- **Risks/study notes:** Requires ZVBB runtime flag and compile support alignment.

### `sources/multimedia/ffmpeg/libavcodec/riscv/cpu_common.c`
- **Purpose:** Re-export/include common RISC-V CPU helper implementation into `libavcodec`.
- **Key symbols/config:** single include of `libavutil/riscv/cpu_common.c`.
- **Dependencies/integration:** Provides shared CPU feature probing symbols used by init files.
- **Risks/study notes:** Inclusion model can hide symbol ownership; keep link-order considerations in mind.

### `sources/multimedia/ffmpeg/libavcodec/riscv/exrdsp_init.c`
- **Purpose:** Dispatch EXR pixel reordering routine.
- **Key symbols/config:** sets `ExrDSPContext.reorder_pixels`.
- **Dependencies/integration:** Requires RVV I32 + RVB.
- **Risks/study notes:** No fallback logic here beyond leaving default C callback untouched.

### `sources/multimedia/ffmpeg/libavcodec/riscv/exrdsp_rvv.S`
- **Purpose:** Reorders planar/packed EXR byte pairs using RVV.
- **Key symbols/config:** `ff_reorder_pixels_rvv`; splits source in half and interleaves with `vsseg2e8`.
- **Dependencies/integration:** Called in EXR decode pipeline.
- **Risks/study notes:** Assumes `size` is even (halved up front); odd-length behavior should be validated upstream.

### `sources/multimedia/ffmpeg/libavcodec/riscv/flacdsp_init.c`
- **Purpose:** Dispatch many FLAC decode kernels (LPC, wasted bits, decorrelation).
- **Key symbols/config:** VLEN-sensitive choices (`ff_get_rv_vlenb()`), format/channel-specific `decorrelate[]` assignments.
- **Dependencies/integration:** Requires RVV I32 + RVB; several paths need RVV I64 and RV64 compile target.
- **Risks/study notes:** Large decision tree; coverage tests should span sample fmt, channel count, RVV width.

### `sources/multimedia/ffmpeg/libavcodec/riscv/flacdsp_rvv.S`
- **Purpose:** Implements FLAC LPC predictors, wasted-bit shifts, and channel decorrelation variants.
- **Key symbols/config:** `ff_flac_lpc{16,32,33}_rvv`, `wasted32/33`, multiple `decorrelate_*_{16,32}` for channel layouts.
- **Dependencies/integration:** Tightly coupled to `FLACDSPContext` function table.
- **Risks/study notes:** Extensive width/lmul changes and segmented stores; easy source of subtle lane/stride bugs.

### `sources/multimedia/ffmpeg/libavcodec/riscv/fmtconvert_init.c`
- **Purpose:** Dispatch int32->float conversion/multiply kernels.
- **Key symbols/config:** `int32_to_float_fmul_scalar`, `int32_to_float_fmul_array8`.
- **Dependencies/integration:** Requires RVV F32 + RVB.
- **Risks/study notes:** Array8 kernel expects interleaved/blocked layout; misuse can corrupt channels.

### `sources/multimedia/ffmpeg/libavcodec/riscv/fmtconvert_rvv.S`
- **Purpose:** RVV conversion kernels for scalar and per-band multipliers.
- **Key symbols/config:** `ff_int32_to_float_fmul_scalar_rvv`, `..._array8_rvv`.
- **Dependencies/integration:** Used by audio decode/transform stages via `FmtConvertContext`.
- **Risks/study notes:** `array8` adjusts length with `>>3`; caller must pass multiple-of-8 sample count semantics.

### `sources/multimedia/ffmpeg/libavcodec/riscv/g722dsp_init.c`
- **Purpose:** Dispatch G.722 QMF application kernel.
- **Key symbols/config:** assigns `G722DSPContext.apply_qmf`.
- **Dependencies/integration:** Requires RVV I32 and `ff_rv_vlen_least(128)`.
- **Risks/study notes:** Single-function module; easy to validate with bitexact regression vectors.

### `sources/multimedia/ffmpeg/libavcodec/riscv/g722dsp_rvv.S`
- **Purpose:** RVV QMF convolution for G.722.
- **Key symbols/config:** `ff_g722_apply_qmf_rvv` plus static `qmf_coeffs` table.
- **Dependencies/integration:** Reads 12-tap even/odd lanes and reduces to two outputs.
- **Risks/study notes:** Coefficient ordering/sign is critical; any table edit changes codec output.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h263dsp_init.c`
- **Purpose:** Dispatch H.263 loop filters.
- **Key symbols/config:** sets horizontal/vertical loop filter callbacks.
- **Dependencies/integration:** RVV I32 + VLEN>=128.
- **Risks/study notes:** No RVB requirement here; portability broader than many other modules.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h263dsp_rvv.S`
- **Purpose:** RVV implementation of H.263 horizontal/vertical deblocking.
- **Key symbols/config:** shared core via local label `1:` and strength table `ff_h263_loop_filter_strength`.
- **Dependencies/integration:** Works on 8-pixel vectors and writes filtered neighborhood.
- **Risks/study notes:** Nontrivial signed/unsigned widening/narrowing; correctness depends on clipping math sequence.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264_chroma_init_riscv.c`
- **Purpose:** Dispatch H.264 chroma MC put/avg functions for 8-bit.
- **Key symbols/config:** fills `put_h264_chroma_pixels_tab[]` / `avg_*` for 8/4/2 widths.
- **Dependencies/integration:** Requires RVV I32 + RVB + VLEN>=128 and `bit_depth==8`.
- **Risks/study notes:** High-bit-depth chroma MC remains elsewhere; this path is strictly 8-bit.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264_mc_chroma.S`
- **Purpose:** Core RVV H.264 chroma interpolation kernels (put/avg, widths 8/4/2).
- **Key symbols/config:** giant macro `do_chroma_mc` handles xy cases and vertical unroll variants.
- **Dependencies/integration:** Exported entry points: `h264_put_chroma_mc{8,4,2}_rvv`, `h264_avg_*`.
- **Risks/study notes:** Branch-heavy macro logic is hard to audit; strong candidate for targeted randomized MC tests.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264addpx_rvv.S`
- **Purpose:** Adds transform block residuals to destination pixels and clears block.
- **Key symbols/config:** `ff_h264_add_pixels{4,8}_{8,16}_rvv`; helper macro `sx` zeroes block memory.
- **Dependencies/integration:** Used by H.264 DSP init as `add_pixels*_clear`.
- **Risks/study notes:** In-place block zeroing side effect is required behavior; easy to break when optimizing.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264dsp_init.c`
- **Purpose:** Main H.264 DSP dispatch for filtering, IDCT, weighting, add-pixels, startcode.
- **Key symbols/config:** extensive `bit_depth`, `chroma_format_idc`, RV flags, VLEN checks; `IDCT_DEPTH` macro for 9/10/12/14-bit.
- **Dependencies/integration:** Central integration point connecting many asm objects and `ff_h264_weight_funcs_8_rvv`.
- **Risks/study notes:** Complex override order; notable suspicious line in `IDCT_DEPTH` sets `luma_dc_dequant_idct` to `_9_` symbol for all depths.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264dsp_rvv.S`
- **Purpose:** RVV kernels for H.264 weighting and deblocking (luma/chroma, normal/intra, vertical/horizontal, MBAFF variants).
- **Key symbols/config:** weight/biweight function generators, exported table `ff_h264_weight_funcs_8_rvv`, loop-filter macros.
- **Dependencies/integration:** Function table consumed by `h264dsp_init.c`.
- **Risks/study notes:** Massive macro metaprogramming; ABI/calling convention changes can have widespread breakage.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264idct_dequant_rvv.S`
- **Purpose:** Luma DC dequant+IDCT kernels for 8-bit and 9-bit+ internal paths.
- **Key symbols/config:** `ff_h264_luma_dc_dequant_idct_{8,9}_rvv`, constant offset tables.
- **Dependencies/integration:** Hooked via `dsp->luma_dc_dequant_idct`.
- **Risks/study notes:** Stack scratch usage and vector scatter indices are delicate; verify alignment and endian assumptions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264idct_rvv.S`
- **Purpose:** Full H.264 IDCT/add family, DC-only add paths, and block-level add16/add8 helpers for multiple bit depths.
- **Key symbols/config:** `ff_h264_idct{4,8}_rvv`, `idct_add`, `idct*_dc_add`, `idct_add16*`, `idct4_add8*`, `idct8_add4*`; uses `ff_h264_scan8`.
- **Dependencies/integration:** Major backend for `H264DSPContext` transform callbacks.
- **Risks/study notes:** Very large and stateful (stack, saved regs, clearing coeff buffers); regression risk is high without exhaustive conformance vectors.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264qpel_init.c`
- **Purpose:** Dispatch H.264 qpel interpolation tables by bit depth and vector length.
- **Key symbols/config:** `DECL_QPEL_OPS`, `SET_QPEL_FNS`; chooses `rvv256` vs `rvv` symbols using `ff_get_rv_vlenb()`.
- **Dependencies/integration:** Populates `H264QpelContext` `put/avg` 16-mode tables.
- **Risks/study notes:** Width-4 `rvv256` variants intentionally absent; mixed table (4-pixel from `rvv`) is by design.

### `sources/multimedia/ffmpeg/libavcodec/riscv/h264qpel_rvv.S`
- **Purpose:** RVV qpel interpolation implementation set (put/avg, all subpel positions, multiple block widths, 1-pass/2-pass).
- **Key symbols/config:** reusable lowpass macros (`lowpass_h/v/hv`), generated entrypoints via `ff_h264_qpel_fns`.
- **Dependencies/integration:** Bound by `h264qpel_init.c` table selection.
- **Risks/study notes:** Stack temp handling in 2-pass paths and signed filtering math are key audit points.

### `sources/multimedia/ffmpeg/libavcodec/riscv/hevcdsp_init.c`
- **Purpose:** HEVC DSP dispatch (currently qpel/epel put paths for bit-depth 8).
- **Key symbols/config:** `RVV_FNASSIGN` macro assigns multiple fractional positions to shared `ff_h2656_put_pixels_8_*`.
- **Dependencies/integration:** Depends on shared H26x symbols in `libavcodec/riscv/h26x/h2656dsp.h`.
- **Risks/study notes:** Only `(v,h)=(0,0)` assignment shown through macro usage; confirm intended coverage in surrounding HEVC code.

### `sources/multimedia/ffmpeg/libavcodec/riscv/huffyuvdsp_init.c`
- **Purpose:** Dispatch HuffYUV add/predict helpers.
- **Key symbols/config:** assigns `add_int16`, `add_hfyu_left_pred_bgr32`.
- **Dependencies/integration:** RVV I32 + RVB.
- **Risks/study notes:** `pix_fmt` parameter unused in this file; format-specific safety handled elsewhere.

### `sources/multimedia/ffmpeg/libavcodec/riscv/huffyuvdsp_rvv.S`
- **Purpose:** RVV kernels for HuffYUV per-sample accumulation and left predictor.
- **Key symbols/config:** `ff_add_int16_rvv`, `ff_add_hfyu_left_pred_bgr32_rvv`.
- **Dependencies/integration:** Called through `HuffYUVDSPContext`.
- **Risks/study notes:** Predictor updates `left` state in place; frame-boundary correctness depends on caller contract.

### `sources/multimedia/ffmpeg/libavcodec/riscv/idctdsp_init.c`
- **Purpose:** Dispatch generic IDCT pixel clamp/add routines.
- **Key symbols/config:** sets `put_pixels_clamped`, `put_signed_pixels_clamped`, `add_pixels_clamped`.
- **Dependencies/integration:** Requires RVV I64 + VLEN>=128.
- **Risks/study notes:** No high-bit-depth specialization here despite `high_bit_depth` arg; likely intentional for 8-bit routines.

### `sources/multimedia/ffmpeg/libavcodec/riscv/idctdsp_rvv.S`
- **Purpose:** RVV implementations for clamp/add of 8x8 IDCT blocks.
- **Key symbols/config:** three functions with signed/unsigned clipping behavior.
- **Dependencies/integration:** Used across codecs through `IDCTDSPContext`.
- **Risks/study notes:** Two-stage signed-to-unsigned clamp is explicit; avoid replacing with unsupported single op.

### `sources/multimedia/ffmpeg/libavcodec/riscv/jpeg2000dsp_init.c`
- **Purpose:** Dispatch JPEG2000 color transform decode functions.
- **Key symbols/config:** assigns `mct_decode[FF_DWT97]` (float ICT) and `[FF_DWT53]` (int RCT).
- **Dependencies/integration:** RVV I32 + RVB; ICT additionally needs RVV F32.
- **Risks/study notes:** Mixed float/int assignment by flags means output equivalence tests should cover both transform types.

### `sources/multimedia/ffmpeg/libavcodec/riscv/jpeg2000dsp_rvv.S`
- **Purpose:** RVV kernels for ICT float and RCT integer transforms.
- **Key symbols/config:** `ff_ict_float_rvv`, `ff_rct_int_rvv`; ICT constants loaded from `ff_jpeg2000_f_ict_params`.
- **Dependencies/integration:** Called by JPEG2000 decoder color conversion stage.
- **Risks/study notes:** Float FMA ordering affects bitexactness; verify against allowed tolerance.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llauddsp_init.c`
- **Purpose:** Dispatch lossless-audio scalarproduct+madd routines.
- **Key symbols/config:** assigns int16 and int32 variants.
- **Dependencies/integration:** RVV I32 + RVB.
- **Risks/study notes:** Functions both mutate `v1` and return scalar product; caller expectations should be explicit.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llauddsp_rvv.S`
- **Purpose:** RVV implementations for combined scalarproduct and in-place madd.
- **Key symbols/config:** `ff_scalarproduct_and_madd_int16_rvv`, `...int32_rvv`.
- **Dependencies/integration:** Bound to `LLAudDSPContext`.
- **Risks/study notes:** Mixed element widths and repeated `vsetvli` shifts can hide performance cliffs.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llviddsp_init.c`
- **Purpose:** Dispatch lossless video decoder byte-add kernel.
- **Key symbols/config:** sets `LLVidDSPContext.add_bytes`.
- **Dependencies/integration:** Requires RVV I32 only.
- **Risks/study notes:** Minimal gating may run on very small VLEN where speedup is limited.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llviddsp_rvv.S`
- **Purpose:** RVV in-place byte addition.
- **Key symbols/config:** `ff_llvid_add_bytes_rvv`.
- **Dependencies/integration:** Used in lossless video decode reconstruction.
- **Risks/study notes:** Pure modulo-256 addition semantics rely on unsigned byte wrap behavior.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llvidencdsp_init.c`
- **Purpose:** Dispatch lossless video encoder predictors/differs.
- **Key symbols/config:** RVB baseline `sub_median_pred`; RVV overrides with diff and vector predictors.
- **Dependencies/integration:** Includes local `mathops.h` for median helper naming consistency.
- **Risks/study notes:** RVV path fully replaces RVB median implementation when RVV I32 exists.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llvidencdsp_rvb.S`
- **Purpose:** Scalar RVB median predictor subtraction.
- **Key symbols/config:** `ff_llvidenc_sub_median_pred_rvb` with `mid_pred` logic inline using min/max.
- **Dependencies/integration:** Fallback path when RVV unavailable.
- **Risks/study notes:** Keeps and updates `left`/`left_top` state words; state type width mismatch can cause bugs.

### `sources/multimedia/ffmpeg/libavcodec/riscv/llvidencdsp_rvv.S`
- **Purpose:** RVV lossless-video encoder kernels (`diff`, median pred, left pred).
- **Key symbols/config:** `ff_llvidenc_diff_bytes_rvv`, `...sub_median_pred_rvv`, `...sub_left_predict_rvv`.
- **Dependencies/integration:** Called by `LLVidEncDSPContext`.
- **Risks/study notes:** Median predictor uses lane slide for prior elements; correctness depends on per-row initialization.

### `sources/multimedia/ffmpeg/libavcodec/riscv/lpc_init.c`
- **Purpose:** Dispatch LPC window/autocorrelation for codecs using LPC analysis.
- **Key symbols/config:** assigns `lpc_apply_welch_window`; optional `lpc_compute_autocorr` if VLEN bytes exceed `max_order`.
- **Dependencies/integration:** RV64 + RVV F64 + RVB.
- **Risks/study notes:** VLEN-vs-order check is runtime performance/correctness gate; large orders may force scalar fallback.

### `sources/multimedia/ffmpeg/libavcodec/riscv/lpc_rvv.S`
- **Purpose:** RVV F64 kernels for Welch windowing and autocorrelation.
- **Key symbols/config:** `ff_lpc_apply_welch_window_rvv`, `ff_lpc_compute_autocorr_rvv`.
- **Dependencies/integration:** Relies on double-precision vector extension (`zve64d`), RV64-only.
- **Risks/study notes:** Autocorr uses sliding vector recurrence; off-by-one lag/len errors are main audit target.

### `sources/multimedia/ffmpeg/libavcodec/riscv/mathops.h`
- **Purpose:** RISC-V override for `mid_pred`/median3 using Zbb instructions when dynamically supported.
- **Key symbols/config:** `median3_rv()`, runtime `ff_rv_zbb_support()` check, fallback `median3_c`.
- **Dependencies/integration:** Included by llvid encoder DSP init paths.
- **Risks/study notes:** Header guard end comment says `HAVE_RVV` while macro is `AVCODEC_RISCV_MATHOPS_H`; minor maintainability smell.

### `sources/multimedia/ffmpeg/libavcodec/riscv/me_cmp_init.c`
- **Purpose:** Dispatch motion-estimation comparison metrics.
- **Key symbols/config:** assigns SAD/SSE/VSAD/VSSE/NSSE and half-pel variants; wrapper functions inject `nsse_weight`.
- **Dependencies/integration:** Requires RVV I32 and VLEN>=128; plugs into `MECmpContext`.
- **Risks/study notes:** Large callback matrix; incorrect index assignment can silently degrade encoder decisions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/me_cmp_rvv.S`
- **Purpose:** RVV implementations of ME cost metrics (abs diff, SSE, vectorized temporal metrics, NSSE).
- **Key symbols/config:** many entrypoints `ff_pix_abs*`, `ff_sse*`, `ff_vsse*`, `ff_vsad*`, `ff_nsse*`; macroized kernels.
- **Dependencies/integration:** Heavily used by MPEG-family encoders during search.
- **Risks/study notes:** Rounding mode (`vxrm`) changes and gradient-based NSSE math are sensitive to bitexact encoder reproducibility.

### `sources/multimedia/ffmpeg/libavcodec/riscv/mpegvideo_init.c`
- **Purpose:** Dispatch H.263 unquantization hooks for MPEG video framework.
- **Key symbols/config:** local wrappers compute `n`/DC handling then call `ff_h263_dct_unquantize_{intra,inter}_rvv`.
- **Dependencies/integration:** Sets `MPVUnquantDSPContext` callbacks.
- **Risks/study notes:** Wrapper logic depends on scan tables and `block_last_index`; upstream structure changes can break assumptions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/mpegvideo_rvv.S`
- **Purpose:** RVV H.263 DCT unquantization kernels.
- **Key symbols/config:** `ff_h263_dct_unquantize_intra_rvv` (entry branches into shared body), `...inter_rvv`.
- **Dependencies/integration:** Called only through wrappers in `mpegvideo_init.c`.
- **Risks/study notes:** Shared label flow between intra/inter is compact but hard to read; easy to introduce branch regressions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/mpegvideoencdsp_init.c`
- **Purpose:** Dispatch MPEG video encoder DSP helpers (basis try/add, pix_sum, pix_norm1).
- **Key symbols/config:** flag- and VLEN-gated assignments; `pix_sum` needs RVV I64 + RVB + VLEN>=128.
- **Dependencies/integration:** Populates `MpegvideoEncDSPContext`.
- **Risks/study notes:** Mixed capability requirements can produce asymmetrical performance profiles.

### `sources/multimedia/ffmpeg/libavcodec/riscv/mpegvideoencdsp_rvv.S`
- **Purpose:** RVV kernels for basis error scoring/addition and pixel sum/norm metrics.
- **Key symbols/config:** `ff_try_8x8basis_rvv`, `ff_add_8x8basis_rvv`, `ff_pix_sum_rvv`, `ff_pix_norm1_rvv`.
- **Dependencies/integration:** Used in rate-distortion and intra/inter decision code.
- **Risks/study notes:** `pix_sum` has explicit fast-path for VLEN>=256; ensure low-VLEN fallback remains correct.

### `sources/multimedia/ffmpeg/libavcodec/riscv/opusdsp_init.c`
- **Purpose:** Dispatch Opus postfilter.
- **Key symbols/config:** sets `OpusDSP.postfilter`.
- **Dependencies/integration:** Requires RVV F32 + RVB.
- **Risks/study notes:** Single hot function; easy target for A/B performance and artifact testing.

### `sources/multimedia/ffmpeg/libavcodec/riscv/opusdsp_rvv.S`
- **Purpose:** RVV implementation of Opus comb postfilter update.
- **Key symbols/config:** `ff_opus_postfilter_rvv`; uses sliding vectors and three gains `g0..g2`.
- **Dependencies/integration:** Invoked in Opus decode post-processing.
- **Risks/study notes:** Tail handling (`min`, dynamic `vsetvli`) is subtle; verify with short frame lengths and small periods.

### `sources/multimedia/ffmpeg/libavcodec/riscv/pixblockdsp_init.c`
- **Purpose:** Dispatch pixel block load/diff functions for 8x8 blocks.
- **Key symbols/config:** combines RVI scalar and RVV vector variants; handles aligned/unaligned and high-bit-depth cases.
- **Dependencies/integration:** Uses `AV_CPU_FLAG_RV_MISALIGNED`, RVV I32/I64, VLEN>=128.
- **Risks/study notes:** Function pointer precedence is layered; later assignments intentionally override earlier scalar defaults.

### `sources/multimedia/ffmpeg/libavcodec/riscv/pixblockdsp_rvi.S`
- **Purpose:** Scalar RV64 helpers to fetch 8-bit or 16-bit pixel blocks into int16 buffers.
- **Key symbols/config:** `ff_get_pixels_8_rvi`, `ff_get_pixels_16_rvi`.
- **Dependencies/integration:** Used as fallback and unaligned-safe option when misaligned loads are supported.
- **Risks/study notes:** Byte unpack sequence in 8-bit path is manual and verbose; correctness depends on byte order assumptions.

### `sources/multimedia/ffmpeg/libavcodec/riscv/pixblockdsp_rvv.S`
- **Purpose:** RVV pixel load/diff kernels for aligned and unaligned paths.
- **Key symbols/config:** `ff_get_pixels_8_rvv`, `ff_get_pixels_unaligned_8_rvv`, `ff_diff_pixels_rvv`, `...unaligned_rvv`.
- **Dependencies/integration:** Selected by `pixblockdsp_init.c` based on flags and bit depth.
- **Risks/study notes:** Aligned kernels assume strided 64-bit-friendly layout; unaligned variants are slower but safer.

### `sources/multimedia/ffmpeg/libavcodec/riscv/rv34dsp_init.c`
- **Purpose:** Dispatch RV34 inverse-transform DC and IDCT-DC-add routines.
- **Key symbols/config:** sets `rv34_inv_transform_dc`, `rv34_idct_dc_add`.
- **Dependencies/integration:** RVV I32 + VLEN>=128.
- **Risks/study notes:** Small, deterministic kernels; good candidates for exact unit tests.

### `sources/multimedia/ffmpeg/libavcodec/riscv/rv34dsp_rvv.S`
- **Purpose:** RVV implementations for RV34 DC transform and pixel DC add.
- **Key symbols/config:** `ff_rv34_inv_transform_dc_rvv`, `ff_rv34_idct_dc_add_rvv`.
- **Dependencies/integration:** Called by RV34 decode pipeline via context pointers.
- **Risks/study notes:** Saturating add/sub branch on sign of DC contribution should be checked for boundary values.

### `sources/multimedia/ffmpeg/libavcodec/riscv/rv40dsp_init.c`
- **Purpose:** Dispatch RV40 chroma MC put/avg kernels.
- **Key symbols/config:** assigns `put_chroma_pixels_tab[8/4]` and `avg_chroma_pixels_tab[8/4]`.
- **Dependencies/integration:** Requires RVV I32 + RVB + VLEN>=128.
- **Risks/study notes:** This file is only dispatch; implementation details live in separate asm file(s), so integration testing must include those symbols.

