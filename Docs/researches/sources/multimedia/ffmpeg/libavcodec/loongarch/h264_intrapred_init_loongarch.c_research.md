# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/h264_intrapred_init_loongarch.c

Source group: `group-023430-462bf038ecc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/Makefile`
- **Purpose:** Build wiring for LoongArch-specific `libavcodec` objects, with per-feature selection for generic LoongArch init files plus LSX/LASX optimized kernels.
- **Important symbols/config:** `OBJS-$(CONFIG_...)`, `LSX-OBJS-$(CONFIG_...)`, `LASX-OBJS-$(CONFIG_...)`; key feature gates include `CONFIG_H264DSP`, `CONFIG_H264QPEL`, `CONFIG_H264CHROMA`, `CONFIG_H264PRED`, `CONFIG_HEVC_DECODER`, `CONFIG_VP8/9_DECODER`.
- **Dependencies:** FFmpeg configure-time feature flags and arch capability macros; object lists map to C/ASM files in `loongarch/`.
- **Integration role:** Central manifest that determines whether runtime init code can actually link to LSX/LASX symbols.
- **Risks:** Mismatch between init code assignments and object inclusion can cause unresolved symbols or silently disable acceleration.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/cabac.h`
- **Purpose:** LoongArch inline-asm CABAC primitives used by H.264 CABAC decoding hot paths.
- **Important symbols/config:** `GET_CABAC_LOONGARCH_UNCBSR`, `GET_CABAC_LOONGARCH`, `get_cabac_inline_loongarch`, `get_cabac_bypass_loongarch`, `get_cabac_bypass_sign_loongarch`; controlled by `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** `CABACContext` fields (`range`, `low`, `bytestream`, `bytestream_end`), `ff_h264_cabac_tables`, offsets (`H264_LPS_RANGE_OFFSET`, etc.), `CABAC_MASK`.
- **Integration role:** Overrides generic CABAC helpers via macro renaming (`#define get_cabac_inline ...`) for LoongArch translation units.
- **Risks:** Inline asm correctness is fragile (bitstream bounds, register constraints, signed/unsigned behavior); unchecked mode assumes safe caller-provided padding.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264_cabac.c`
- **Purpose:** LoongArch-optimized CABAC coefficient significance decoding helpers.
- **Important symbols/config:** `decode_significance_loongarch`, `decode_significance_8x8_loongarch`; both embed `GET_CABAC_LOONGARCH*` macro blocks.
- **Dependencies:** `CABACContext`, `ff_h264_cabac_tables`, significance/last-coeff context arrays, `sig_off`, and unchecked reader mode.
- **Integration role:** Replaces generic significance scanning in H.264 CABAC decode for better decode throughput.
- **Risks:** Pointer/index arithmetic inside asm (`minusstart`, `minusindex`, `last_off`) is difficult to audit; subtle off-by-one or context-table misuse can corrupt coefficient parsing.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264_deblock_lasx.c`
- **Purpose:** LASX implementation of H.264 deblock boundary-strength (`bS`) computation.
- **Important symbols/config:** Macro `H264_LOOP_FILTER_STRENGTH_ITERATION_LASX`; exported `ff_h264_loop_filter_strength_lasx`.
- **Dependencies:** LASX intrinsics (`loongson_intrinsics.h`), FFmpeg bit-depth template include, H.264 ref/mv/nnz buffers and field/frame constants.
- **Integration role:** Assigned by DSP init for `loop_filter_strength` when LASX is available and chroma format permits.
- **Risks:** Macro-heavy SIMD logic obscures control flow; assumptions on data layout/stride and packed mv/ref formats are strict.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264_intrapred_init_loongarch.c`
- **Purpose:** Runtime function-pointer init for H.264 16x16 plane intra prediction on LoongArch.
- **Important symbols/config:** `ff_h264_pred_init_loongarch`; checks `bit_depth == 8`, `have_lsx`, `have_lasx`, `codec_id` (`SVQ3`, `RV40`, default H.264 plane).
- **Dependencies:** `H264PredContext`, CPU flag helpers, symbols from `h264_intrapred_loongarch.h`.
- **Integration role:** Chooses LSX/LASX optimized predictor variants at codec init.
- **Risks:** Many empty conditional blocks suggest intentionally unimplemented modes or placeholders; only `pred16x16[PLANE_PRED8x8]` is set here.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264_intrapred_loongarch.h`
- **Purpose:** Prototypes for LoongArch LSX/LASX 16x16 plane intra prediction functions.
- **Important symbols/config:** `ff_h264_pred16x16_plane_{h264,rv40,svq3}_8_{lsx,lasx}`.
- **Dependencies:** `libavcodec/avcodec.h` for shared types.
- **Integration role:** Interface contract between ASM implementations and init glue.
- **Risks:** Header only exposes a narrow subset (16x16 plane); other prediction modes rely elsewhere.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264chroma.S`
- **Purpose:** LSX/LASX assembly kernels for H.264 chroma motion compensation (put/avg, 8x and 4x).
- **Important symbols/config:** Functions like `ff_put_h264_chroma_mc8_lsx`, `ff_avg_h264_chroma_mc8_lsx`, `ff_put_h264_chroma_mc4_lsx`, and LASX counterparts.
- **Dependencies:** `loongson_asm.S` macros, LoongArch vector ISA, H.264 chroma interpolation weights from `(x,y)` subpel offsets.
- **Integration role:** Back-end compute kernels used through `H264ChromaContext` function tables.
- **Risks:** Complex branchy assembly for D/E/general paths; correctness depends on exact rounding and stride math; no explicit avg-4 LASX/LSX symbol in shown part.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264chroma_init_loongarch.c`
- **Purpose:** Runtime binding of chroma MC function pointers for LoongArch.
- **Important symbols/config:** `ff_h264chroma_init_loongarch`; selects LSX first, LASX override later; `bit_depth <= 8`.
- **Dependencies:** `H264ChromaContext`, `av_get_cpu_flags`, `have_lsx/have_lasx`, symbols from `h264chroma_loongarch.h`.
- **Integration role:** Connects decoder chroma MC calls to optimized assembly.
- **Risks:** LASX branch overwrites LSX assignments; only some table slots assigned (not full matrix of put/avg modes).

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264chroma_loongarch.h`
- **Purpose:** Declarations for LoongArch chroma MC kernels.
- **Important symbols/config:** LSX and LASX `put/avg` prototypes for mc8/mc4 variants.
- **Dependencies:** Includes `libavcodec/h264.h`; uses C ABI types (`unsigned char*`, `long int stride`).
- **Integration role:** Shared declaration layer between init C code and ASM implementations.
- **Risks:** Mixed type style (`long int` vs `ptrdiff_t`) may rely on ABI assumptions but is usually equivalent on target.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264dsp.S`
- **Purpose:** Large LSX-focused assembly implementation of H.264 DSP primitives (loop filters, weighted/biweighted MC, add-pixels, strength calc, intra variants, plus some LASX weight paths).
- **Important symbols/config:** Many macros (`AVC_LPF_*`, `biweight_*`, `weight_*`), exported functions for luma/chroma loop filters, weighted prediction, add-pixels, and `ff_h264_loop_filter_strength_lsx`.
- **Dependencies:** `loongson_asm.S` macro library, LoongArch LSX/LASX ISA, H.264 DSP calling contracts.
- **Integration role:** Core performance-critical implementation used by `H264DSPContext` assignments.
- **Risks:** Very high maintenance complexity; macro expansion and register lifetime are hard to reason about; architecture-specific calling/stack-save correctness is critical.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264dsp_init_loongarch.c`
- **Purpose:** Assigns LoongArch H.264 DSP function pointers at runtime by CPU features/bit depth/chroma format.
- **Important symbols/config:** `ff_h264dsp_init_loongarch`; LSX baseline assignments and LASX overrides under `#if HAVE_LASX`.
- **Dependencies:** `H264DSPContext`, CPU detection helpers, symbols from `h264dsp_loongarch.h`.
- **Integration role:** Central dispatch layer from generic decoder logic to arch-optimized kernels.
- **Risks:** Partial LASX coverage means mixed LSX/LASX runtime set; duplicate assignments (`idct8_add`, `idct8_dc_add` set twice in LSX block) can hide intent.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264dsp_lasx.c`
- **Purpose:** C+intrinsics LASX implementations for key H.264 DSP operations (notably luma loop filters, intra loop filters, add_pixels).
- **Important symbols/config:** Macros `AVC_LPF_P1_OR_Q1`, `AVC_LPF_P0Q0`, `AVC_LPF_P0P1P2_OR_Q0Q1Q2`, `AVC_LPF_P0_OR_Q0`; functions `ff_h264_{h,v}_lpf_*_lasx`, `ff_h264_add_pixels{4,8}_8_lasx`.
- **Dependencies:** `loongson_intrinsics.h`, data layout assumptions identical to generic H.264 DSP semantics.
- **Integration role:** Higher-level, compiler-checked SIMD alternative/complement to handwritten ASM for LASX-capable CPUs.
- **Risks:** Intrinsics code still highly nontrivial; frequent pack/unpack/permutation steps are error-prone and sensitive to endian/lane ordering.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264dsp_loongarch.h`
- **Purpose:** Public prototype surface for LoongArch H.264 DSP functions (LSX and optional LASX).
- **Important symbols/config:** Declares IDCT, loop filters, weighted MC, add-pixels, loop-filter-strength; LASX section guarded by `#if HAVE_LASX`.
- **Dependencies:** `h264dec.h`, `config.h`; used by init and implementation units.
- **Integration role:** ABI contract ensuring init code can bind all optimized symbols.
- **Risks:** Large header must stay synchronized with multiple ASM/C files and Makefile gates.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264idct.S`
- **Purpose:** LSX/LASX assembly implementations of H.264 IDCT and DC-IDCT/add kernels.
- **Important symbols/config:** `ff_h264_idct_add_8_lsx`, `ff_h264_idct8_add_8_{lsx,lasx}`, `ff_h264_idct_dc_add_8_lsx`, `ff_h264_idct8_dc_add_8_{lsx,lasx}`, `ff_h264_luma_dc_dequant_idct_8_lsx`.
- **Dependencies:** `loongson_asm.S` helpers/macros (`LSX_BUTTERFLY_*`, transpose macros), block/dst memory layout conventions.
- **Integration role:** Compute kernels used by higher-level block iterators in C (`h264idct_loongarch.c`) and DSP init wiring.
- **Risks:** Tight coupling to exact transform/rounding constants and storage order; difficult to validate without bitexact tests.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264idct_loongarch.c`
- **Purpose:** Control-layer wrappers selecting per-block IDCT/DC paths based on nonzero-coefficient maps.
- **Important symbols/config:** `ff_h264_idct_add16_8_lsx`, `ff_h264_idct8_add4_8_lsx`, `ff_h264_idct_add8_8_lsx`, `ff_h264_idct_add8_422_8_lsx`, `ff_h264_idct_add16_intra_8_lsx`, LASX `ff_h264_idct8_add4_8_lasx`.
- **Dependencies:** `scan8`, `dctcoef`, `pixel` from `bit_depth_template.c`; low-level IDCT symbols from `h264dsp_loongarch.h`.
- **Integration role:** Bridges entropy/coeff metadata (`nzc`) to transform kernels, avoiding full IDCT for DC-only blocks.
- **Risks:** Pointer arithmetic uses `i * 16 * sizeof(pixel)` on `int16_t *block`; correct in FFmpeg’s template context but easy to misread and fragile for refactors.

## FILE: `sources/multimedia/ffmpeg/libavcodec/loongarch/h264intrapred.S`
- **Purpose:** LSX/LASX assembly for 16x16 plane intra prediction variants (H.264, RV40, SVQ3).
- **Important symbols/config:** Shared macros `PRED16X16_PLANE`, `PRED16X16_PLANE_END`, `PRED16X16_PLANE_END_LASX`; exported `ff_h264_pred16x16_plane_*_{lsx,lasx}`.
- **Dependencies:** `loongson_asm.S`; constants `shufa`, `mulk`, `mulh`; stride and neighbor-pixel access assumptions.
- **Integration role:** Called via `H264PredContext` entries set in `h264_intrapred_init_loongarch.c`.
- **Risks:** Algorithm variants differ by post-scaling math; wrong constants or division behavior would produce visible prediction drift/artifacts.

**Study notes across this group**
- LoongArch H.264 acceleration follows FFmpeg’s standard pattern: **prototype header -> ISA-specific kernels (ASM/intrinsics) -> runtime init by CPU flags -> Makefile feature gating**.
- LSX is the broad baseline; LASX often overrides selected hotspots, not always full coverage.
- CABAC and loop-filter code are the highest-risk areas for subtle correctness issues due to packed state, boundary checks, and heavy SIMD/asm branching.

