# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel_init_loongarch.c

Source group: `group-023431-11e765943896`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel.S`
- **Purpose:** LSX assembly implementation of H.264 luma quarter-pel motion compensation for 16x16 and 8x8 blocks, covering `put` and `avg` variants across many `mcXY` sub-pixel positions.
- **Important symbols/config:** Core filter macros (`QPEL8_H_LSX`, `QPEL8_V_LSX`, `QPEL8_HV_H_LSX`, `QPEL8_HV_V_LSX`) implement the 6-tap interpolation path with constants loaded as `0x414` (20), `0x405` (5), `0x410` (16), and for HV vertical stage `0x814`/`0x805` with rounding constant `512`.
- **Dependencies:** Uses `loongson_asm.S` macro framework (`function`, `endfunc`, transpose helpers, register conventions). Exported symbols are consumed by LoongArch qpel init/wrapper C code.
- **Integration role:** Provides the lowest-level hot-path kernels for LSX-capable systems; wrappers/init code map these into `H264QpelContext` dispatch tables.
- **Risks:** Very high maintenance complexity (large macro-expanded control flow, manual pointer math, repeated register reuse). Several routines manually save/restore `f24..f31`; ABI mistakes here would be hard to detect. Correctness depends on precise source offsets (`src-2`, `src-2*stride`, `+1`, `+stride`) per `mcXY`.
- **Study notes:** Trace one representative path (`mc11` or `mc33`) end-to-end first: horizontal filtered half-pel, vertical filtered half-pel, optional averaging with source/dst. Then map macro families to all `mcXY` variants.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel_init_loongarch.c`
- **Purpose:** Runtime function-pointer initialization for H.264 qpel on LoongArch based on CPU feature flags and bit depth.
- **Important symbols/config:** `ff_h264qpel_init_loongarch`, `av_get_cpu_flags()`, `have_lsx()`, `have_lasx()`, `HAVE_LASX`, `bit_depth == 8`. Fills `put_h264_qpel_pixels_tab` and `avg_h264_qpel_pixels_tab` for block sizes `[0]=16`, `[1]=8`.
- **Dependencies:** `h264qpel_loongarch.h` declarations, `libavutil/loongarch/cpu.h`, `libavcodec/h264qpel.h` context layout.
- **Integration role:** Central dispatch glue between generic H.264 decoder MC logic and LSX/LASX optimized implementations.
- **Risks:** LASX assignment runs after LSX assignment, so LASX overrides LSX when both are present (likely intended). Some 8x8 avg indices are not assigned here (`[1][4]`, `[1][12]`), so behavior depends on prior/default initialization.
- **Study notes:** Verify table completeness against generic initializer and check whether unassigned entries intentionally fall back.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel_lasx.c`
- **Purpose:** LASX/intrinsics implementation of H.264 qpel for 8x8/16x16 blocks (`put`/`avg`, all `mcXY` combinations).
- **Important symbols/config:** `luma_mask_arr` shuffle masks; reusable macros (`AVC_HORZ_FILTER_SH`, `QPEL8_H_LOWPASS`, `QPEL8_V_LOWPASS`, `QPEL8_HV_LOWPASS_*`); specialized fused kernels `avc_luma_hv_qrt_16x16_lasx` and `avc_luma_hv_qrt_and_aver_dst_16x16_lasx`.
- **Dependencies:** `h264qpel_loongarch.h` for helper calls (`put_pixels*_l2_8_lsx`, `avg_pixels*_l2_8_lsx`), LASX intrinsics header, and context init file for exposure.
- **Integration role:** High-performance path for LASX CPUs; many public entrypoints are thin combinators over reusable lowpass primitives.
- **Risks:** Large stack temporaries (`half[64/256]`, `temp[128/512]`) in many functions; heavy pointer-offset choreography can introduce subtle edge bugs. Casts from `const uint8_t *` to mutable pointers appear in helper calls; safe here but easy to misuse later.
- **Study notes:** Group functions by pattern instead of by name: direct copy (`mc00`), H/V only (`mc20`/`mc02`), H+V fusion (`mc22`/`mc11` variants), and average-over-dst forms.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel_loongarch.h`
- **Purpose:** Public/internal declaration hub for LoongArch H.264 qpel LSX/LASX entrypoints and helper kernels.
- **Important symbols/config:** Declares helper lowpass/mix primitives and full `ff_put_*` / `ff_avg_*` function families for 8x8 and 16x16. LASX declarations are behind `#if HAVE_LASX`.
- **Dependencies:** Includes `config.h` for feature guards and codec headers for shared types (`ptrdiff_t`, H.264 structures).
- **Integration role:** Contract layer between init code and architecture-specific implementation files (`.S`, `_lsx.c`, `_lasx.c`).
- **Risks:** Very large prototype surface increases drift risk (missing/extra declarations vs implementations). Mixed stride parameter naming (`dst_stride`, `stride`) can hide call-site mistakes.
- **Study notes:** Use this file as the canonical symbol inventory when validating table assignment completeness.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/h264qpel_lsx.c`
- **Purpose:** LSX C-layer composition wrappers for qpel variants that are built from shared LSX lowpass helper functions.
- **Important symbols/config:** Private block combinators (`put_h264_qpel16_*_lowpass_lsx`, `avg_h264_qpel16_*_lowpass_lsx`) and exported `ff_put_*` / `ff_avg_*` wrappers using temporary `half`/`temp` buffers.
- **Dependencies:** Relies on helper kernels exported by `h264qpel.S` (`put_h264_qpel8_*_lowpass_lsx`, `avg_*`, `put_pixels*_l2_8_lsx`, `avg_pixels*_l2_8_lsx`) and declarations from `h264qpel_loongarch.h`.
- **Integration role:** Bridges primitive LSX lowpass kernels into full `mcXY` API expected by qpel dispatch tables.
- **Risks:** Repeated manual composition logic across many `mcXY` wrappers can diverge from LASX behavior if future edits are uneven. Temp-buffer sizes are fixed and assume exact block shapes.
- **Study notes:** Compare this file and `h264qpel_lasx.c` side-by-side to confirm semantic parity per `mcXY`.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_add_res.S`
- **Purpose:** LSX assembly for HEVC residual add-back (`dst += residual`, saturated to 8-bit) for 4x4/8x8/16x16/32x32.
- **Important symbols/config:** Entry points `ff_hevc_add_residual{4,8,16,32}x{4,8,16,32}_8_lsx`; macros `ADD_RES_LSX_4x4_8` and `ADD_RES_LSX_8x8_8` reduce duplication.
- **Dependencies:** `loongson_asm.S` macro environment and LoongArch SIMD instructions (`vsllwil.hu.bu`, `vadd.h`, `vssrani.bu.h`).
- **Integration role:** Post-IDCT residual reconstruction step in HEVC decode path for 8-bit pixels.
- **Risks:** Assumes 8-bit destination path only; no high bit-depth variants in this file. Saturation behavior correctness is tied to packed narrowing sequence.
- **Study notes:** Validate dataflow: load packed pixel rows -> widen -> add signed residual -> saturating narrow -> store rowwise.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_idct.S`
- **Purpose:** LASX-heavy assembly implementation for HEVC 32x32 inverse transform pipeline and transpose helpers.
- **Important symbols/config:** Saves/restores `f24..f31` with `fr_store`/`fr_recover`; main macros `idct_16x32_*_lasx`; public functions include `ff_hevc_idct_32x32_lasx` plus transpose/column helper routines.
- **Dependencies:** External transform constant tables `gt32x32_cnst{0,1,2}` and `gt8x8_cnst` (declared `.extern`), plus transpose macro support from `loongson_asm.S`.
- **Integration role:** Provides a fully assembly-optimized LASX path for large HEVC IDCT, split into staged column transforms and transposes.
- **Risks:** Complex stack layout and temporary-buffer offsets (including nontrivial sizes like `1086`) are fragile. Multi-stage call choreography means any ABI/stride mismatch breaks output globally.
- **Study notes:** Read by stages: column step1 -> transpose -> column step2 -> transpose back, repeated for upper/lower halves.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_idct_lsx.c`
- **Purpose:** LSX intrinsics implementation of HEVC IDCT for 4x4, 8x8, 16x16, and 32x32 plus supporting transpose and column kernels.
- **Important symbols/config:** Constant tables `gt8x8_cnst`, `gt16x16_cnst`, `gt32x32_cnst0/1/2`; major macros `HEVC_IDCT4x4_COL`, `HEVC_IDCT8x8_COL`, `HEVC_IDCT16x16_COL`, `HEVC_EVEN16_CALC`. Public functions: `ff_hevc_idct_{4x4,8x8,16x16,32x32}_lsx`.
- **Dependencies:** LSX intrinsics header and `hevcdsp_lsx.h`; 32x32 path uses aligned temp buffers and helper transpose routines within this file.
- **Integration role:** Main LSX fallback/primary SIMD path for HEVC inverse transforms when LASX assembly path is not used.
- **Risks:** `col_limit` parameter is present but unused in exposed functions, so sparse-coefficient fast-path opportunities are not exploited here. Macro-heavy code is correct but difficult to audit.
- **Study notes:** For understanding 32x32, follow the 8x32 column kernel once, then observe how row transform reuses the same kernel via transpose-to-8x32 / transpose-back pattern.

