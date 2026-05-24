# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/h264chroma_init_aarch64.c

Source group: `group-023410-ea78d37556eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/Makefile`
- **Purpose:** Build map for AArch64 codec/DSP objects; wires generic init objects, ARMv8 objects, and NEON assembly objects into `libavcodec`.
- **Important symbols/config:** `OBJS-$(CONFIG_...)`, `ARMV8-OBJS-$(CONFIG_...)`, `NEON-OBJS-$(CONFIG_...)`; feature-gated by codec/subsystem config flags.
- **Dependencies:** FFmpeg configure-time `CONFIG_*` flags; corresponding `.c/.S` files in `aarch64/`.
- **Integration role:** Central switchboard deciding which optimized implementations are compiled/linked.
- **Risks/study notes:** Missing/incorrect config flag mapping silently drops optimizations; duplicate registration (same function in multiple groups) can cause confusing override behavior.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/aacencdsp_init.c`
- **Purpose:** Runtime dispatch for AAC encoder DSP on AArch64.
- **Important symbols/config:** `ff_aacenc_dsp_init_aarch64`, function pointers `abs_pow34`, `quant_bands`; `have_neon(av_get_cpu_flags())`.
- **Dependencies:** `libavutil/arm/cpu.h`, `libavcodec/aacencdsp.h`, NEON symbols from `aacencdsp_neon.S`.
- **Integration role:** Enables NEON paths only when CPU supports it.
- **Risks/study notes:** No scalar fallback here (expects preinitialized generic context); correctness depends on ABI/signature match with assembly.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/aacencdsp_neon.S`
- **Purpose:** NEON kernels for AAC encode primitives.
- **Important symbols/config:** `ff_abs_pow34_neon`, `ff_aac_quant_bands_neon`; uses `fabs/fsqrt/fmul`, `fcvtzs`, sign-bit masking path via `.irp signed,1,0`.
- **Dependencies:** `libavutil/aarch64/asm.S` macros/calling convention.
- **Integration role:** Hot inner-loop math used via init-time function pointer assignment.
- **Risks/study notes:** Loops decrement by 4 (`subs ... #4`), so caller must provide compatible lengths; quant path has branch on `w4` (signed vs unsigned handling), worth targeted tests.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/aacpsdsp_init_aarch64.c`
- **Purpose:** Runtime NEON binding for AAC Parametric Stereo DSP.
- **Important symbols/config:** `ff_psdsp_init_aarch64`; sets `add_squares`, `mul_pair_single`, `hybrid_analysis`, `stereo_interpolate[0/1]`.
- **Dependencies:** `libavutil/aarch64/cpu.h`, `aacpsdsp.h`, NEON functions from assembly.
- **Integration role:** Activates accelerated PS decode operations in AAC decoder path.
- **Risks/study notes:** All hooks gated by one `have_neon` check; partial feature fallback not handled here.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/aacpsdsp_neon.S`
- **Purpose:** NEON implementations for PS analysis/interpolation math.
- **Important symbols/config:** `ff_ps_add_squares_neon`, `ff_ps_mul_pair_single_neon`, `ff_ps_stereo_interpolate*_neon`, `ff_ps_hybrid_analysis_neon`.
- **Dependencies:** AArch64 asm macro layer; complex/vector layout assumptions of PS buffers.
- **Integration role:** Performance-critical per-frame stereo reconstruction/filtering.
- **Risks/study notes:** Heavy lane shuffles (`zip/ext/rev64/trn`) make data-layout assumptions fragile; loop counters use packed-step semantics (`n` in chunks), so off-by-one/stride bugs are a key audit point.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/ac3dsp_init_aarch64.c`
- **Purpose:** AC-3 DSP NEON dispatch.
- **Important symbols/config:** `ff_ac3dsp_init_aarch64`; hooks exponent min/extract, float->fixed24, and butterfly energy sums.
- **Dependencies:** `libavutil/arm/cpu.h`, `ac3dsp.h`, NEON assembly exports.
- **Integration role:** Supplies AC-3 decode/analysis primitives for faster block processing.
- **Risks/study notes:** Early-return on no NEON; relies on generic context defaults.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/ac3dsp_neon.S`
- **Purpose:** NEON kernels for AC-3 exponent and energy operations.
- **Important symbols/config:** `ff_ac3_exponent_min_neon`, `ff_ac3_extract_exponents_neon`, `ff_float_to_fixed24_neon`, butterfly int32/float sum-square routines.
- **Dependencies:** AArch64 asm support macros; AC-3 block sizing conventions.
- **Integration role:** Vectorized math in decode analysis paths.
- **Risks/study notes:** Several loops assume even/multiple lengths (`#16`, `#4`, `#2` decrements); saturation/rounding behavior (`fcvtzs`, `sqdmlal`) is critical for bit-exactness testing.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/cabac.h`
- **Purpose:** Inline AArch64 CABAC bit decode primitive.
- **Important symbols/config:** `get_cabac_inline_aarch64`, macro alias `#define get_cabac_inline ...`; uses `ff_h264_cabac_tables` and CABACContext offsets.
- **Dependencies:** `HAVE_INLINE_ASM`, `libavcodec/cabac.h`, `libavutil/internal.h`, table offsets (`H264_*_OFFSET`).
- **Integration role:** Extremely hot entropy-decoding path for H.264.
- **Risks/study notes:** Highly stateful inline asm mutates `low/range/bytestream/state`; small logic errors cause hard-to-debug decode corruption.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/dcadsp_init_aarch64.c`
- **Purpose:** DCA (DTS) DSP NEON dispatch for LFE FIR filtering.
- **Important symbols/config:** `ff_dcadsp_init_aarch64`; assigns `lfe_fir_float[0/1]`.
- **Dependencies:** `libavutil/cpu.h`, `libavutil/aarch64/cpu.h`, `dcadsp.h`, NEON assembly functions.
- **Integration role:** Accelerates DTS low-frequency effects reconstruction.
- **Risks/study notes:** Newer copyright year indicates recent addition; merits extra regression coverage.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/dcadsp_neon.S`
- **Purpose:** Two NEON LFE FIR kernels for DCA.
- **Important symbols/config:** `ff_lfe_fir0_float_neon`, `ff_lfe_fir1_float_neon`; outer loops on block groups, inner loops fixed at 32/64 iterations.
- **Dependencies:** Fixed filter layout/length assumptions (`248*4`, `252*4` addressing).
- **Integration role:** Compute-intensive FIR stage for DTS LFE channel.
- **Risks/study notes:** Pointer arithmetic is dense; strong dependence on exact buffer geometry and block divisibility.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/fdct.h`
- **Purpose:** Local declaration of NEON FDCT entrypoint.
- **Important symbols/config:** `void ff_fdct_neon(int16_t *block);`
- **Dependencies:** Included by fdct init C file and matched by assembly symbol.
- **Integration role:** Connects init dispatch to assembly implementation.
- **Risks/study notes:** Minimal header; ABI mismatch would surface at link/runtime.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/fdctdsp_init_aarch64.c`
- **Purpose:** Runtime selection of NEON forward DCT.
- **Important symbols/config:** `ff_fdctdsp_init_aarch64`; conditions on `have_neon`, `!high_bit_depth`, and `avctx->dct_algo` (`AUTO` or `NEON`).
- **Dependencies:** `FDCTDSPContext`, `AVCodecContext`, `ff_fdct_neon`.
- **Integration role:** Opt-in/auto path for 8-bit FDCT acceleration.
- **Risks/study notes:** Explicitly avoids high-bit-depth; behavior varies with user-selected DCT algorithm.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/fdctdsp_neon.S`
- **Purpose:** Full 8x8 integer FDCT NEON implementation (derived from libjpeg-turbo).
- **Important symbols/config:** `ff_fdct_neon`; constant table `jsimd_fdct_islow_neon_consts`; two-pass transpose + 1D FDCT stages.
- **Dependencies:** `neon.S` transpose macros; fixed-point constants/scaling macros (`CONST_BITS`, `PASS1_BITS`).
- **Integration role:** Core transform for encoder-side block processing.
- **Risks/study notes:** Large fixed-point pipeline; precision/overflow and descale constants must remain consistent with C reference.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/fmtconvert_init.c`
- **Purpose:** Dispatch for int32->float conversion helpers.
- **Important symbols/config:** `ff_fmt_convert_init_aarch64`; hooks `int32_to_float_fmul_array8` and `_scalar`.
- **Dependencies:** `fmtconvert.h`, AArch64 CPU detection, NEON assembly exports.
- **Integration role:** Shared utility used by audio codec paths needing scaled float conversion.
- **Risks/study notes:** NEON-only override; correctness sensitive to length assumptions in assembly.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/fmtconvert_neon.S`
- **Purpose:** NEON conversion/multiply kernels.
- **Important symbols/config:** `ff_int32_to_float_fmul_scalar_neon`, `ff_int32_to_float_fmul_array8_neon`; uses `scvtf` + `fmul`.
- **Dependencies:** Calling convention for argument registers (`x0..x3`, `w*`), config include.
- **Integration role:** Hot conversion path for SIMDized audio processing.
- **Risks/study notes:** Blocked processing by 8 elements; tail handling exists but assumes expected alignment/length contracts from caller.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264chroma_init_aarch64.c`
- **Purpose:** H.264 chroma MC function-table initialization.
- **Important symbols/config:** `ff_h264chroma_init_aarch64`; sets put/avg tables for widths 8/4/2 if NEON and `bit_depth <= 8`.
- **Dependencies:** `h264chroma.h`, NEON mc symbols in `h264cmc_neon.S`.
- **Integration role:** Motion-compensation chroma interpolation acceleration.
- **Risks/study notes:** High-bit-depth excluded here; relies on alternative paths elsewhere.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264cmc_neon.S`
- **Purpose:** NEON chroma motion compensation kernels for H.264 plus RV40/VC1 variants.
- **Important symbols/config:** Macros `h264_chroma_mc8/mc4/mc2`; emits `put` and `avg` functions; optional codec-specific bias constants (`rv40bias`, VC1 bias 28).
- **Dependencies:** `config_components.h` feature flags for RV40/VC1 symbol emission.
- **Integration role:** Supplies interpolation primitives consumed by H.264 and reused codec paths.
- **Risks/study notes:** Many control-flow special cases (fast paths for x/y combinations); high branch complexity increases maintenance/test burden.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264dsp_init_aarch64.c`
- **Purpose:** Major H.264 DSP dispatch for loop filters, weighting, and IDCT.
- **Important symbols/config:** `ff_h264dsp_init_aarch64`; split behavior for `bit_depth==8` and `bit_depth==10`; `chroma_format_idc` selects 4:2:0/4:2:2 horizontal filter variants.
- **Dependencies:** `h264dsp.h`, many NEON symbols from `h264dsp_neon.S`/`h264idct_neon.S`.
- **Integration role:** Central runtime binding for H.264 decode hotpaths.
- **Risks/study notes:** Large matrix of function pointers; incorrect `chroma_format_idc` branch assignment would cause subtle artifacting.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264dsp_neon.S`
- **Purpose:** NEON implementations for H.264 deblocking (8-bit/10-bit) and weighted prediction.
- **Important symbols/config:** Macro families for loop-filter start/logic, intra/non-intra, chroma/luma, 4:2:0/4:2:2, and `weight`/`biweight` functions for block widths 16/8/4.
- **Dependencies:** `neon.S` transpose helpers; tc0/alpha/beta semantics from H.264 standard.
- **Integration role:** Dominant performance contributor in H.264 post-processing and prediction.
- **Risks/study notes:** Extensive saturation/clipping and conditional masking; correctness requires bit-exact tests across edge conditions (tc0 zero, mbaff, 10-bit clip to 1023).

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264idct_neon.S`
- **Purpose:** NEON H.264 inverse transform + add routines for 4x4 and 8x8 blocks.
- **Important symbols/config:** `ff_h264_idct_add*`, `ff_h264_idct_dc_add*`, `ff_h264_idct8_add*`; uses `scan8` table and nnzc checks to choose DC-only fast path.
- **Dependencies:** `neon.S` transpose macros; caller-provided `block_offset`, `nnzc`.
- **Integration role:** Core reconstruction stage after entropy decode.
- **Risks/study notes:** Function-pointer style local labels (`.L_ff_*`) and manual call/return plumbing (`x12/x30`) are delicate; stack-save correctness in `idct_add8` should be preserved during edits.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264pred_init.c`
- **Purpose:** H.264 intra prediction dispatch for AArch64 NEON.
- **Important symbols/config:** `ENABLE_INEFFICIENT_ASM 0` disables several asm routines by default; selective assignment by `bit_depth`, `codec_id`, `chroma_format_idc`.
- **Dependencies:** `h264pred.h`, `avcodec.h` codec IDs, NEON symbols.
- **Integration role:** Chooses prediction kernels while avoiding known regression-prone asm paths.
- **Risks/study notes:** Intentional partial usage of asm can confuse expectations; comments indicate benchmark-driven policy and a target area for future re-optimization.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264pred_neon.S`
- **Purpose:** NEON intra prediction kernels for 8-bit and 10-bit modes.
- **Important symbols/config:** `ff_pred16x16_*`, `ff_pred8x8_*` including DC/plane/edge variants (`ALZHEIMER_DC_*`-related functions); helper macros `ldcol.8`/`ldcol.16`.
- **Dependencies:** AArch64 asm helpers and predictor table assignments from init file.
- **Integration role:** Used by selected prediction modes where asm is enabled/kept.
- **Risks/study notes:** File includes routines marked “slower than C” in comments (some disabled in init); maintainers should preserve for compatibility but benchmark before enabling more.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264qpel_init_aarch64.c`
- **Purpose:** Function-table initialization for H.264 quarter-pel interpolation (put/avg, 16x16 and 8x8).
- **Important symbols/config:** `ff_h264qpel_init_aarch64`; full table population for `bit_depth<=8`, partial table population for `bit_depth==10`.
- **Dependencies:** `h264qpel.h`, huge symbol set from `h264qpel_neon.S`.
- **Integration role:** Dispatch layer for motion compensation fractional-pixel filters.
- **Risks/study notes:** 10-bit branch leaves many entries unassigned intentionally (only implemented modes); callers must rely on existing generic defaults for missing indices.

## `sources/multimedia/ffmpeg/libavcodec/aarch64/h264qpel_neon.S`
- **Purpose:** Comprehensive NEON qpel implementation set (8-bit and 10-bit) with horizontal/vertical/hv lowpass variants and put/avg composition.
- **Important symbols/config:** Macro-generated families `h264_qpel8`, `h264_qpel16`, `_10` versions; lowpass helpers (`lowpass_*`), temporary stack buffers for intermediate filtered blocks.
- **Dependencies:** `neon.S` helpers, strict calling/stride conventions, substantial register choreography.
- **Integration role:** Supplies most H.264 subpel MC operations used through qpel function tables.
- **Risks/study notes:** Extremely high complexity and macro indirection; stack usage and pointer rewinds are frequent, so mode-by-mode validation is essential after any change.

