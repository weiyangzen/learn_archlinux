# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/vp8dsp_init_loongarch.c

Source group: `group-023436-646fbb89796e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vc1dsp_lasx.c`
- **Purpose:** LASX-optimized VC-1 DSP kernels: inverse transforms (8x8/8x4/4x8/4x4, plus DC-only fast paths) and motion-compensation interpolation (mspel + chroma).
- **Important symbols/configuration:** `ff_vc1_inv_trans_*_lasx`, `ff_put_no_rnd_vc1_chroma_mc8_lasx`, internal `put_vc1_mspel_mc_*` helpers, macro-generated entrypoints via `PUT_VC1_MSPEL_MC_*`.
- **Dependencies:** `vc1dsp_loongarch.h`, `libavutil/loongarch/loongson_intrinsics.h`, LASX transpose/packing helper macros (`LASX_TRANSPOSE*`, `DUP*` macros).
- **Integration role:** Provides concrete LoongArch SIMD implementations that VC-1 init code can wire into `VC1DSPContext`.
- **Risks:** Heavy pointer offsetting (`src -= 1`, `src -= stride`) requires valid border padding; many hardcoded constants make maintenance/error auditing difficult; static local mutable arrays in some helpers (`add_value`) are non-ideal for thread-safety analysis.
- **Study notes:** Read by family: (1) inverse transforms, (2) DC-only add-back, (3) mspel H/V/HV filters, (4) chroma MC. Track rounding constants (`+4`, `+64`, shifts) against VC-1 spec equations.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vc1dsp_loongarch.h`
- **Purpose:** Public prototype header for LoongArch VC-1 DSP functions.
- **Important symbols/configuration:** Declarations for all transform/mc entrypoints; macro families `FF_PUT_VC1_MSPEL_MC_LASX`, `FF_PUT_VC1_MSPEL_MC_V_LASX`, `FF_PUT_VC1_MSPEL_MC_H_LASX`.
- **Dependencies:** `libavcodec/vc1dsp.h`, `libavutil/avassert.h`.
- **Integration role:** Contract surface between VC-1 init code and LASX implementation objects.
- **Risks:** Macro-generated declarations can hide signature mismatches during refactors if not kept synchronized with C definitions.
- **Study notes:** Use this file as the function inventory before diving into `vc1dsp_lasx.c`.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/videodsp_init.c`
- **Purpose:** Initializes generic video DSP prefetch hook for LoongArch.
- **Important symbols/configuration:** `prefetch_loongarch` inline asm loop using `preld`; `ff_videodsp_init_loongarch` assigns `ctx->prefetch`.
- **Dependencies:** `libavcodec/videodsp.h`, `libavutil/attributes.h`.
- **Integration role:** Enables architecture-specific prefetch behavior through `VideoDSPContext`.
- **Risks:** Inline asm is ISA-specific and hard to validate across toolchains; no `bpc` branching, so behavior is uniform regardless of bit depth.
- **Study notes:** This is small but performance-sensitive plumbing; correctness mainly depends on iteration/stride semantics.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp8_lpf_lsx.c`
- **Purpose:** LSX VP8 loop filters for luma/chroma, vertical/horizontal, and “inner” variants.
- **Important symbols/configuration:** Core macros `VP8_LPF_FILTER4_4W`, `VP8_MBFILTER`, `LPF_MASK_HEV`; store helpers `VP8_ST6x1_UB`, `ST_W4`; exported `ff_vp8_*loop_filter*_lsx`.
- **Dependencies:** `vp8dsp.h`, `vp8dsp_loongarch.h`, LoongArch intrinsics.
- **Integration role:** Supplies deblocking primitives later registered by `vp8dsp_init_loongarch.c`.
- **Risks:** Macro-heavy code obscures dataflow; boundary addressing (`dst - stride*4`, `src -= 4`) assumes caller-provided margins; sign-domain transforms (`xor 0x80`) are easy to break in edits.
- **Study notes:** Map each function to VP8 spec filter stage: mask/hev derivation, filter core, then transposed store path for horizontal cases.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp8_mc_lsx.c`
- **Purpose:** LSX VP8 motion compensation (copy + subpel interpolation) for 8- and 16-wide blocks.
- **Important symbols/configuration:** `subpel_filters_lsx` coefficient table, `mc_filt_mask_arr` shuffle masks, filter macros (`HORIZ_6TAP_FILT`, `HORIZ_4TAP_FILT`, `DPADD_SH3_SH`), exported `ff_put_vp8_*`.
- **Dependencies:** `vp8dsp.h`, `vp8dsp_loongarch.h`, LoongArch intrinsics.
- **Integration role:** Fills VP8 DSP function tables for epel/bilinear paths.
- **Risks:** `mx/my` are used as filter-table indices with implicit valid range assumptions; many kernels read beyond current pixel (`src -= 1/2`, extra rows) and depend on reference-frame padding; copy-path stride increments should be audited carefully because small arithmetic mistakes create silent corruption.
- **Study notes:** Treat as a matrix of filter modes (h6/v6/v4/h6v6/h6v4/h4v6) × widths (8/16); compare shared helper patterns before per-function details.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp8dsp_init_loongarch.c`
- **Purpose:** Runtime wiring of VP8 DSP function pointers for LoongArch LSX.
- **Important symbols/configuration:** `VP8_MC_LOONGARCH_FUNC`, `VP8_MC_LOONGARCH_COPY`; `ff_vp8dsp_init_loongarch` with `have_lsx(av_get_cpu_flags())`.
- **Dependencies:** `libavutil/loongarch/cpu.h`, `vp8dsp.h`, `vp8dsp_loongarch.h`.
- **Integration role:** Central dispatcher that connects decode pipeline calls to LSX MC and loop-filter implementations.
- **Risks:** Only LSX path is installed here; missing/partial table assignments rely on generic fallbacks being correct.
- **Study notes:** Best entry point for understanding which optimized routines are actually active at runtime.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp8dsp_loongarch.h`
- **Purpose:** Declarations for LoongArch VP8 MC and loop-filter functions.
- **Important symbols/configuration:** Prototypes grouped by copy/epel and loop-filter families, including `_inner` variants.
- **Dependencies:** `libavcodec/vp8dsp.h`.
- **Integration role:** Interface boundary between implementation files and VP8 DSP init.
- **Risks:** Large prototype surface means signature drift is a common regression vector.
- **Study notes:** Use as a checklist to verify init-time coverage in `vp8dsp_init_loongarch.c`.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9_idct_lsx.c`
- **Purpose:** LSX VP9 inverse transforms (IDCT) for 8x8, 16x16, 32x32 with add-to-destination paths and EOB-specialized shortcuts.
- **Important symbols/configuration:** transform constants (`cospi_*`, `sinpi_*`), `VP9_DCT_CONST_BITS`, core macros (`VP9_DOTP_CONST_PAIR`, `VP9_IDCT8x8_1D`, transpose/butterfly helpers), public entrypoints `ff_idct_idct_{8,16,32}x{8,16,32}_add_lsx`.
- **Dependencies:** `vp9dsp.h`, `vp9dsp_loongarch.h`, LoongArch intrinsics, helper macros like `LSX_BUTTERFLY_*`, `LSX_TRANSPOSE*`.
- **Integration role:** Performance-critical reconstruction stage in VP9 decoding; chooses algorithm branch by `eob` threshold.
- **Risks:** Extremely dense macro/stage code is hard to review; multiple sizable stack buffers in 16x16/32x32 paths; file-scope transform constants are non-`static` (symbol-scope hygiene concern).
- **Study notes:** Follow one block size end-to-end first (8x8), then map the same structure to 16x16/32x32; track EOB thresholds (`1`, `<=12`, `<=10`, `<=34`) as key optimization pivots.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9_intra_lsx.c`
- **Purpose:** LSX VP9 intra prediction kernels (vertical, horizontal, DC variants, TrueMotion) for 4/8/16/32 block sizes.
- **Important symbols/configuration:** store macros `LSX_ST_8`, `LSX_ST_8X16`; generator macros for DC variants (`INTRA_DC_TL_*`, `INTRA_PREDICT_VALDC_*`); predictors `ff_vert_*`, `ff_hor_*`, `ff_dc_*`, `ff_tm_*`.
- **Dependencies:** `vp9dsp.h`, `vp9dsp_loongarch.h`, LoongArch intrinsics.
- **Integration role:** Supplies intra prediction primitives consumed by VP9 reconstruction.
- **Risks:** TM paths read `src_top_ptr[-1]` (requires safe top-left availability); many functions ignore one of `left/top` by design, so caller contract must guarantee valid inputs for selected mode.
- **Study notes:** Organize by prediction family rather than block size; DC and TM are easiest to validate numerically against scalar references.

