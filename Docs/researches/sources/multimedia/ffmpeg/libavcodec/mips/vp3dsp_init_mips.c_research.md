# Research: sources/multimedia/ffmpeg/libavcodec/mips/vp3dsp_init_mips.c

Source group: `group-023452-9cc4ee0f427f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp3dsp_idct_mmi.c`
- **Purpose**: MMI (Loongson SIMD) VP3 inverse transform and pixel ops: IDCT `put/add/dc_add` plus non-rounded average (`put_no_rnd_pixels_l2`).
- **Important symbols/config**:
  - `LOAD_CONST` macro injects scalar constants into packed FP/SIMD regs.
  - `idct_row_mmi()` does first 1D 8x8 transform in-place on `int16_t[64]`.
  - `idct_column_true_mmi()` = “put” path (write reconstructed pixels).
  - `idct_column_false_mmi()` = “add” path (add residual to existing `dst`).
  - `idct_mmi(..., type)` dispatches between the two column paths.
  - `ff_vp3_idct_*_mmi` wrappers clear block after use (`memset`), except DC path only clears `block[0]`.
- **Dependencies**: `vp3dsp_mips.h`, `libavutil/mips/mmiutils.h`, `libavutil/intreadwrite.h`, `libavcodec/rnd_avg.h`, `av_clip_uint8`.
- **Integration role**: Backend implementation selected by `ff_vp3dsp_init_mips()` when `have_mmi(cpu_flags)` is true.
- **Risks**:
  - Heavy inline asm is hard to verify; small reorder/constraint mistakes can silently corrupt output.
  - Pointer/stride arithmetic assumes correct 8x8 layout and valid padding.
  - Mixed signed/unsigned packed math and manual clipping are easy regression points.
- **Study notes**: Compare constant pipeline (`64277/12785/54491/...`) with scalar VP3 IDCT reference to validate transform equivalence and rounding behavior.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp3dsp_idct_msa.c`
- **Purpose**: MSA (MIPS SIMD Architecture) VP3 DSP path: full IDCT put/add, DC add, loop filters, and no-round average.
- **Important symbols/config**:
  - `idct_msa(..., type)` handles both put/add (`type==1` put, else add).
  - Uses packed 16-bit/32-bit vector flow with transpose stages and fixed-point constants.
  - Contains explicit `// HACK` branch (`type==1`) adding 2048 bias for put path.
  - Zero-coefficient shortcut logic via `sign_t` masking and DC-only blend.
  - `ff_vp3_v_loop_filter_msa` / `ff_vp3_h_loop_filter_msa` use `bounding_values` LUT.
- **Dependencies**: `generic_macros_msa.h`, `vp3dsp_mips.h`, `rnd_avg.h`, MSA intrinsics.
- **Integration role**: Preferred VP3 MIPS backend when `have_msa(cpu_flags)`; also provides loop filter funcs absent in MMI file.
- **Risks**:
  - Type-dependent biasing and masking paths are non-obvious; easy to break parity with C reference.
  - LUT indexing in loop filter depends on computed signed ranges being valid.
  - Intrinsics/macros hide lane ordering details; transpose/shuffle mistakes are hard to detect visually.
- **Study notes**: Validate against conformance clips across put/add/DC-only and filter-heavy scenes; inspect zero-AC fast path carefully.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp3dsp_init_mips.c`
- **Purpose**: Runtime wiring of VP3DSPContext function pointers for MIPS CPUs.
- **Important symbols/config**:
  - `ff_vp3dsp_init_mips(VP3DSPContext *c)`.
  - First assigns MMI handlers if available, then overrides with MSA handlers if available.
- **Dependencies**: `av_get_cpu_flags()`, `have_mmi()`, `have_msa()`, declarations from `vp3dsp_mips.h`.
- **Integration role**: Central dispatch point connecting codec-generic VP3 DSP calls to ISA-specific implementations.
- **Risks**:
  - Ordering implies MSA wins over MMI when both exist; intentional but easy to miss.
  - Missing pointer assignment leads to fallback behavior differences.
- **Study notes**: Confirm parity of assigned function sets across MMI/MSA (MSA includes loop filters; MMI section does not set them).

## `sources/multimedia/ffmpeg/libavcodec/mips/vp3dsp_mips.h`
- **Purpose**: Prototype surface for VP3 MIPS-optimized routines (MSA/MMI).
- **Important symbols/config**:
  - Declares `idct_add/put/dc_add` for both MSA and MMI.
  - Declares MSA VP3 loop filters and `put_no_rnd_pixels_l2`.
- **Dependencies**: `vp3dsp.h`, `<string.h>`.
- **Integration role**: Shared contract between init file and ISA implementations.
- **Risks**:
  - Prototype drift vs implementation can break linkage or call ABI assumptions.
- **Study notes**: Keep declarations synchronized with init assignments and compiled source set.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8_idct_msa.c`
- **Purpose**: VP8 MSA inverse transforms: 4x4 IDCT add, DC add, luma DC WHT, and 4-block DC helpers.
- **Important symbols/config**:
  - `VP8_IDCT_1D_W` macro encodes 1D fixed-point IDCT stage using `cospi8sqrt2minus1`/`sinpi8sqrt2`.
  - `ff_vp8_idct_add_msa` performs 2-pass transform + add-to-prediction + clip.
  - `ff_vp8_luma_dc_wht_msa` computes WHT for luma DC coefficients and scatters into `[4][4][16]` layout.
  - Functions clear consumed coeffs (`memset` or `in_dc[0]=0`).
- **Dependencies**: `vp8dsp.h`, `generic_macros_msa.h`, `vp8dsp_mips.h`.
- **Integration role**: Core VP8 reconstruction backend used by `VP8DSPContext` when MSA selected.
- **Risks**:
  - Scatter indexing in `ff_vp8_luma_dc_wht_msa` is layout-sensitive.
  - Saturation/rounding differences can cause subtle decoder mismatches.
- **Study notes**: Cross-check IDCT scaling/rounding against scalar VP8 reference and golden bitstreams.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8_lpf_msa.c`
- **Purpose**: VP8 deblocking loop filters (macroblock edges, inner edges, and simple variants) using MSA.
- **Important symbols/config**:
  - Macro pipeline: `LPF_MASK_HEV`, `VP8_MBFILTER`, `VP8_LPF_FILTER4_4W`, `VP8_SIMPLE_MASK`, `VP8_SIMPLE_FILT`.
  - Exposed APIs cover luma16, chroma8uv, horizontal/vertical, and “inner” variants.
  - Uses `b_limit/limit/thresh` runtime thresholds from VP8 decoder state.
- **Dependencies**: `vp8dsp.h`, `generic_macros_msa.h`, `vp8dsp_mips.h`.
- **Integration role**: Artifact-suppression stage after prediction/reconstruction in VP8 decode pipeline.
- **Risks**:
  - Threshold/mask logic is branchless and dense; one lane bug causes visible blocking/ringing.
  - Horizontal paths transpose/pack aggressively; store order bugs are easy.
- **Study notes**: Focus on macro semantics first, then validate each public function’s neighborhood load/store pattern.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8_mc_msa.c`
- **Purpose**: VP8 motion compensation (subpel interpolation + copy) for block widths 4/8/16 in MSA.
- **Important symbols/config**:
  - Filter tables: `subpel_filters_msa` (6-tap/4-tap coefficients), `bilinear_filters_msa`, `mc_filt_mask_arr`.
  - Large helper macro set for horizontal/vertical/hv filter kernels (`HORIZ_*`, `FILT_*` etc.).
  - Public entrypoints include:
    - EPEL families (`ff_put_vp8_epel{4,8,16}_{h4,h6,v4,v6,h4v4,h6v4,h4v6,h6v6}_msa`)
    - Bilinear families (`ff_put_vp8_bilinear{4,8,16}_{h,v,hv}_msa`)
    - Pure copy (`ff_put_vp8_pixels{8,16}_msa`; header also lists 4-wide).
- **Dependencies**: `vp8dsp.h`, `generic_macros_msa.h`, `vp8dsp_mips.h`.
- **Integration role**: High-frequency hot path for inter prediction in VP8 decoder.
- **Risks**:
  - Extremely macro-heavy; readability and debugability are low.
  - Correctness depends on exact source border availability and pointer pre-offsets (e.g., `src -= 2`, `src -= src_stride`).
  - Many specialized variants increase maintenance burden and chance of divergence.
- **Study notes**: Map functions by filter type and block size first; then inspect one representative from each family (h, v, hv) before the rest.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8dsp_init_mips.c`
- **Purpose**: Runtime initialization of `VP8DSPContext` with MMI/MSA optimized kernels.
- **Important symbols/config**:
  - Uses helper macros:
    - `VP8_MC_MIPS_FUNC` for epel table assignments.
    - `VP8_BILINEAR_MC_MIPS_FUNC` for bilinear table assignments.
    - `VP8_MC_MIPS_COPY` for integer-pel copy slots.
  - MMI block assigns explicit function-by-function tables.
  - MSA block assigns via macros and sets loop filters + IDCT.
  - If both features exist, later MSA assignments override earlier MMI ones.
- **Dependencies**: `av_get_cpu_flags`, `have_mmi/have_msa`, `vp8dsp_mips.h`, `VP8DSPContext` layout.
- **Integration role**: Single switchboard connecting decoder core to optimized MIPS backends.
- **Risks**:
  - Table index mistakes (`[size][my][mx]`) can swap interpolation modes.
  - Asymmetric assignment (MMI explicit, MSA macro) can hide missing entries.
- **Study notes**: Verify coverage matrix: sizes {16,8,4} × frac offsets {0,1,2}² for both epel and bilinear tables.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8dsp_mips.h`
- **Purpose**: Declarations for VP8 MIPS DSP functions (MSA + MMI), including MC, IDCT/WHT, and loop filters.
- **Important symbols/config**:
  - Comprehensive prototype list mirrors `VP8DSPContext` function-pointer needs.
  - Includes both macroblock-edge and inner-edge loop filters.
  - Includes copy, epel, bilinear, and transform paths for multiple block sizes.
- **Dependencies**: `vp8dsp.h`, `mathops.h`, `constants.h`, `mem.h`.
- **Integration role**: ABI contract across init files and ISA-specific implementation units.
- **Risks**:
  - Large declaration surface is prone to drift (missing/new symbol mismatches).
  - Inconsistent naming/param style between MSA and MMI declarations can hinder maintenance.
- **Study notes**: Treat this header as the canonical checklist when auditing init assignments and object-file symbol coverage.

