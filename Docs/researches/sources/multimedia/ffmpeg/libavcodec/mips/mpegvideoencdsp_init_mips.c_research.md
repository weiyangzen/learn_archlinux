# Research: sources/multimedia/ffmpeg/libavcodec/mips/mpegvideoencdsp_init_mips.c

Source group: `group-023450-4076d6a2a6c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/lsp_mips.h`
- **Purpose:** MIPS inline-asm specialization of `lsp2polyf` for ACELP LSP-to-polynomial conversion.
- **Important symbols/config:** `lsp2polyf_mips`, macro alias `#define lsp2polyf lsp2polyf_mips`; gated by `HAVE_MIPSFPU && HAVE_INLINE_ASM` and excluded on `MIPS32R6/MIPS64R6`.
- **Dependencies:** `config.h`, `libavutil/attributes.h`, `libavutil/mips/asmdefs.h`.
- **Integration role:** Header-level override used instead of generic `libavcodec/lsp.c` path on supported MIPS targets.
- **Risks:** Tight pointer/index math (`lsp -= 2`, `lsp[2*i]`) and handcrafted FPU asm make correctness fragile across ABI/compiler differences.
- **Study notes:** Compare numerics/edge cases against scalar `lsp.c` when validating architecture-specific regressions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mathops.h`
- **Purpose:** MIPS math primitive overrides for Loongson3.
- **Important symbols/config:** `MULH(int,int)`, `mid_pred(int,int,int)`; enabled only with `HAVE_INLINE_ASM && HAVE_LOONGSON3`.
- **Dependencies:** `config.h`, `libavutil/common.h`.
- **Integration role:** Supplies optimized low-level helpers consumed by codec code that includes arch `mathops.h`.
- **Risks:** Uses hardcoded `$8` scratch register in asm; portability depends on exact calling/asm constraints.
- **Study notes:** Verify `MULH` semantics (high-half behavior) against generic fallback on signed/overflow-heavy inputs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/me_cmp_init_mips.c`
- **Purpose:** Runtime function-pointer init for motion-estimation comparison ops on MIPS.
- **Important symbols/config:** `ff_me_cmp_init_mips`; fills `MECmpContext` tables when `have_msa(cpu_flags)` and `BIT_DEPTH == 8`.
- **Dependencies:** `libavutil/mips/cpu.h`, `me_cmp_mips.h`.
- **Integration role:** Dispatch layer selecting MSA implementations for SAD/SSE/Hadamard ME kernels.
- **Risks:** No assignment for non-8-bit path here; behavior relies on generic initialization elsewhere.
- **Study notes:** Check call order vs generic init to confirm unassigned pointers are safely defaulted.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/me_cmp_mips.h`
- **Purpose:** Prototypes for MIPS MSA ME compare kernels.
- **Important symbols/config:** `ff_pix_abs*`, `ff_sse*`, `ff_hadamard8_*`, `ff_add_pixels8_msa`.
- **Dependencies:** `../mpegvideoenc.h`, `libavcodec/bit_depth_template.c`.
- **Integration role:** Shared declaration surface used by init and implementation files.
- **Risks:** Including `bit_depth_template.c` in a header is unusual and can complicate compile-context expectations.
- **Study notes:** Map each prototype to context slots in `MECmpContext` to confirm full coverage.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/me_cmp_msa.c`
- **Purpose:** Core MSA implementations for ME block metrics and interpolation-based SAD.
- **Important symbols/config:** Helpers `sad_*`, `sse_*`, `hadamard_*`; exports `ff_pix_abs*`, `ff_sse*`, `ff_hadamard8_*`; macro `WRAPPER8_16_SQ`.
- **Dependencies:** `libavutil/mips/generic_macros_msa.h`, `me_cmp_mips.h`.
- **Integration role:** Performance-critical backend used by `ff_me_cmp_init_mips`.
- **Risks:** Many width-specific/vector-tail paths; easy to introduce subtle mismatch in residual row handling.
- **Study notes:** Prioritize differential tests for odd heights and all interpolated variants (`x2/y2/xy2`).

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegaudiodsp_mips_fixed.c`
- **Purpose:** Fixed-point MIPS asm implementation of MPEG audio windowing and IMDCT36 block processing.
- **Important symbols/config:** `ff_mpadsp_apply_window_mips_fixed`, `imdct36_mips_fixed`, `ff_imdct36_blocks_mips_fixed`, init `ff_mpadsp_init_mipsdsp`.
- **Dependencies:** `mpegaudiodsp.h`, `asmdefs.h`, `ff_mdct_win_fixed` tables.
- **Integration role:** Assigns fixed-point MPADSP callbacks on supported MIPS (non-R6).
- **Risks:** Very large hand-scheduled asm with accumulator register usage and saturation logic; high maintenance/audit cost.
- **Study notes:** Validate bit-exactness and clipping behavior versus generic template on regression corpus.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegaudiodsp_mips_float.c`
- **Purpose:** Floating-point MIPS/FPU asm implementation for MPEG audio DSP (windowing, DCT32, IMDCT36 blocks).
- **Important symbols/config:** `ff_mpadsp_apply_window_mips_float`, `ff_dct32_mips_float`, `imdct36_mips_float`, `ff_imdct36_blocks_mips_float`, init `ff_mpadsp_init_mipsfpu`.
- **Dependencies:** `mpegaudiodsp.h`, `asmdefs.h`, `ff_mdct_win_float`.
- **Integration role:** Fills MPADSP float callbacks on `HAVE_INLINE_ASM && HAVE_MIPSFPU` non-R6 targets.
- **Risks:** Heavy constant folding/manual scheduling; numeric drift risk if compiler/ISA behavior changes.
- **Study notes:** Compare transform outputs and SNR against scalar paths; inspect denormal/rounding sensitivity.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideo_init_mips.c`
- **Purpose:** Runtime init of MPEG video unquantization DSP functions for MIPS.
- **Important symbols/config:** `ff_mpv_unquantize_init_mips`; conditionals on `have_mmi`, `have_msa`, `bitexact`, `q_scale_type`.
- **Dependencies:** `mpegvideo_unquantize.h`, `h263dsp_mips.h`, `mpegvideo_mips.h`.
- **Integration role:** Chooses arch-specific unquantize implementations per codec mode/flags.
- **Risks:** Later `have_msa` assignments override earlier MMI slots; mixed-feature CPUs need intentional precedence.
- **Study notes:** Confirm expected precedence matrix across MMI-only, MSA-only, and both-capable hardware.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideo_mips.h`
- **Purpose:** Declarations for Loongson MMI MPEG video helpers.
- **Important symbols/config:** Unquantize funcs (`h263`, `mpeg1`, `mpeg2 intra`) and `ff_denoise_dct_mmi`.
- **Dependencies:** `libavcodec/mpegvideo.h`.
- **Integration role:** Common prototype header for init + MMI implementation units.
- **Risks:** Header only advertises MMI subset; MSA declarations are elsewhere (`h263dsp_mips.h`).
- **Study notes:** Keep cross-header symbol ownership clear to avoid duplicate/implicit declarations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideo_mmi.c`
- **Purpose:** MMI SIMD implementations of MPEG/H.263 unquantization routines.
- **Important symbols/config:** `ff_dct_unquantize_h263_{intra,inter}_mmi`, `ff_dct_unquantize_mpeg1_{intra,inter}_mmi`, `ff_dct_unquantize_mpeg2_intra_mmi`.
- **Dependencies:** `mpegvideo_mips.h`, `libavutil/mips/mmiutils.h`, codec scan tables/matrices from `MPVContext`.
- **Integration role:** Backend selected by `ff_mpv_unquantize_init_mips` on MMI CPUs.
- **Risks:** Complex packed-sign/zero handling in asm; off-by-one in coefficient ranges would corrupt blocks silently.
- **Study notes:** Trace `nCoeffs` derivation (`raster_end` and start offsets) per codec mode to verify bounds.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideo_msa.c`
- **Purpose:** MSA implementations of H.263 and MPEG-2 inter unquantization.
- **Important symbols/config:** `h263_dct_unquantize_msa`, `mpeg2_dct_unquantize_inter_msa`, exported `ff_dct_unquantize_*_msa`.
- **Dependencies:** `generic_macros_msa.h`, `h263dsp_mips.h`, `MPVContext` quant/scan fields.
- **Integration role:** Preferred SIMD path for compatible MIPS SIMD Architecture CPUs.
- **Risks:** Mix of vector and scalar tail loops; parity fix `block[63] ^= sum & 1` is correctness-critical.
- **Study notes:** Test mismatch-control parity and sign restoration thoroughly against reference C path.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideoencdsp_init_mips.c`
- **Purpose:** Initializes encoder-side DSP hooks for MIPS.
- **Important symbols/config:** `ff_mpegvideoencdsp_init_mips`; sets `denoise_dct` (MMI) and `pix_sum` (MSA, 8-bit only).
- **Dependencies:** `mpegvideoencdsp.h`, `h263dsp_mips.h`, `mpegvideo_mips.h`, CPU flags.
- **Integration role:** Runtime dispatch for encoder utility kernels.
- **Risks:** BIT_DEPTH gating means non-8-bit builds rely on fallback behavior.
- **Study notes:** Verify that generic init always provides a safe `pix_sum` when MSA path is skipped.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideoencdsp_mmi.c`
- **Purpose:** MMI SIMD denoise operation on DCT blocks with running sums.
- **Important symbols/config:** `ff_denoise_dct_mmi`.
- **Dependencies:** `mpegvideo_mips.h`, `mmiutils.h`.
- **Integration role:** Encoder denoise primitive installed by `ff_mpegvideoencdsp_init_mips`.
- **Risks:** In-place coefficient modification plus sum accumulation can desync if offset/sum array assumptions change.
- **Study notes:** Confirm signed/unsigned saturating subtract behavior (`psubush`) matches scalar denoise semantics.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/mpegvideoencdsp_msa.c`
- **Purpose:** MSA implementation of pixel-sum helper.
- **Important symbols/config:** `sum_u8src_16width_msa`, exported `ff_pix_sum_msa`.
- **Dependencies:** `h263dsp_mips.h`, `generic_macros_msa.h`.
- **Integration role:** Fast 16-width block sum used by encoder DSP context on MSA.
- **Risks:** Function is width-specialized; misuse with unexpected geometry would be incorrect.
- **Study notes:** Check caller contracts for fixed 16x16 assumptions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/pixblockdsp_init_mips.c`
- **Purpose:** Runtime init for pixel-block DSP extraction/diff helpers.
- **Important symbols/config:** `ff_pixblockdsp_init_mips`; assigns `get_pixels`/`diff_pixels` by `have_mmi`/`have_msa` and `high_bit_depth`.
- **Dependencies:** `pixblockdsp.h`, `pixblockdsp_mips.h`, CPU flags.
- **Integration role:** Dispatch layer for block preparation in transform/motion stages.
- **Risks:** MSA assignments override MMI when both available; must match intended priority.
- **Study notes:** Validate high-bit-depth route chooses `ff_get_pixels_16_msa` only when source format warrants it.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/pixblockdsp_mips.h`
- **Purpose:** Prototypes for MIPS pixblock DSP implementations.
- **Important symbols/config:** `ff_diff_pixels_{msa,mmi}`, `ff_get_pixels_{8,16}_msa`, `ff_get_pixels_8_mmi`.
- **Dependencies:** `<stdint.h>`, `<stddef.h>`.
- **Integration role:** Interface contract between init code and ISA-specific source files.
- **Risks:** No inline guards for CPU capability here; correctness depends on init-time dispatch.
- **Study notes:** Keep signature parity with `PixblockDSPContext` typedefs to avoid ABI mismatch.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/pixblockdsp_mmi.c`
- **Purpose:** MMI SIMD implementations for loading 8x8 pixels to 16-bit and computing pixel diffs.
- **Important symbols/config:** `ff_get_pixels_8_mmi`, `ff_diff_pixels_mmi`.
- **Dependencies:** `pixblockdsp_mips.h`, `asmdefs.h`, `mmiutils.h`.
- **Integration role:** Used on Loongson/MMI targets when selected by init.
- **Risks:** Assumes fixed 8x8 geometry and stride correctness; asm loops are not self-documenting.
- **Study notes:** Verify alignment/unaligned load behavior on target CPUs and endian assumptions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/pixblockdsp_msa.c`
- **Purpose:** MSA implementations for `diff_pixels` and 8/16-bit `get_pixels`.
- **Important symbols/config:** Helpers `diff_pixels_msa`, `copy_8bit_to_16bit_width8_msa`, `copy_width16_msa`; exports `ff_get_pixels_16_msa`, `ff_get_pixels_8_msa`, `ff_diff_pixels_msa`.
- **Dependencies:** `generic_macros_msa.h`, `pixblockdsp_mips.h`.
- **Integration role:** Preferred SIMD path on MSA-capable CPUs.
- **Risks:** Copy helpers branch on height divisibility (`%12/%8/%4`); caller must satisfy expected dimensions.
- **Study notes:** Trace data layout expectations (`dst_stride` units, byte vs int16 addressing) when auditing bugs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_init_mips.c`
- **Purpose:** Initializes full QPel function tables with MSA implementations.
- **Important symbols/config:** `ff_qpeldsp_init_mips`; fills `put_qpel_pixels_tab`, `put_no_rnd_qpel_pixels_tab`, `avg_qpel_pixels_tab` for 16x16 and 8x8 variants.
- **Dependencies:** `libavutil/mips/cpu.h`, `qpeldsp_mips.h`.
- **Integration role:** Motion-compensation dispatch table wiring for quarter-pel interpolation/averaging.
- **Risks:** Large manual table mapping is error-prone (index/function mismatches are hard to detect).
- **Study notes:** Build a table-driven verification script against expected (x,y,avg,no_rnd,size) mapping conventions.

