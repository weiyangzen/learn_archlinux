# Research: sources/multimedia/ffmpeg/libavcodec/mips/vp9_intra_msa.c

Source group: `group-023454-f74f4cc28ae6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp9_intra_msa.c`

- **Purpose**: MIPS MSA-optimized VP9 intra prediction kernels (vertical, horizontal, DC, and TM/TrueMotion) for block sizes `4x4`, `8x8`, `16x16`, `32x32`.
- **Important symbols/configuration**:
  - Entry points: `ff_vert_*_msa`, `ff_hor_*_msa`, `ff_dc_*_msa`, `ff_tm_*_msa`.
  - Macro generators reduce duplication: `INTRA_DC_TL_*`, `INTRA_PREDICT_VALDC_*`.
  - Uses saturating vector math heavily (`__msa_subs_*`, `SAT_*`, pack/unpack ops) to keep pixels in 8-bit range.
  - `IPRED_SUBS_UH2_UH` is a local helper macro used in TM mode (`left + top - top_left` pattern).
- **Dependencies**:
  - `libavcodec/vp9dsp.h` (VP9 DSP interface).
  - `libavutil/mips/generic_macros_msa.h` (MSA load/store/shuffle helpers like `LD_UB`, `ST_UB8`, etc.).
  - `vp9dsp_mips.h` (MIPS VP9 DSP declarations/wiring).
- **Integration role**:
  - Provides architecture-specific function bodies that backend VP9 intra prediction on MIPS+MSA.
  - Likely selected by runtime CPU feature init in VP9 DSP setup (outside this file).
- **Risks / caveats**:
  - Pointer preconditions are strict (e.g., TM reads `src_top_ptr[-1]`); border handling must be guaranteed by caller.
  - Macro-heavy vector code is hard to audit; subtle arithmetic/sign mistakes can cause visual artifacts.
  - Block-size-specific loops and pointer rewinds (`src += 28; src -= 4;`) are easy regression points during refactors.
- **Study notes**:
  - Read this as four families: `vert`, `hor`, `dc`, `tm`.
  - For DC functions, focus on shift constants (`>>2`, `>>3`, `>>4`, `>>5`, `>>6`) matching averaging divisor by number of reference samples.
  - TM flow is consistent across sizes: broadcast left rows, interleave with top row, subtract top-left, saturate, store.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/vp9_lpf_msa.c`

- **Purpose**: MIPS MSA implementation of VP9 loop filtering (deblocking), vertical and horizontal, across multiple widths (`4/8/16`) and lane packings (`*_8`, `*_16`, `*_44`, `*_84`, `*_48`, `*_88` variants).
- **Important symbols/configuration**:
  - Core macro kernels:
    - `LPF_MASK_HEV` computes edge mask + high-edge-variance gate.
    - `VP9_LPF_FILTER4_4W` applies base 4-tap filtering.
    - `VP9_FLAT4` / `VP9_FLAT5` detect flat regions for wider filtering.
    - `VP9_FILTER8` computes extended 8-tap outputs.
  - Two-stage wide filtering pattern:
    - Stage 1: t4/t8 filter + optional early exit.
    - Stage 2: t16 path (`vp9_*_t16_*`) only if flatness tests pass.
  - Uses explicit transpose helpers (`vp9_transpose_*`) to reuse vertical-style logic for horizontal passes.
- **Dependencies**:
  - Same VP9 DSP + MSA macro headers as intra file.
  - Heavily relies on macro abstractions from `generic_macros_msa.h` for load/store and transposes.
- **Integration role**:
  - Supplies VP9 deblocking primitives used post-prediction/reconstruction in decoder pipeline.
  - Function naming matches FFmpeg VP9 DSP dispatch expectations (`ff_loop_filter_*_msa`).
- **Risks / caveats**:
  - Extremely high macro density and repeated near-duplicate logic increase maintenance risk.
  - Early-exit behavior depends on correct flat-mask lane shaping (`__msa_ilvr_d`, `__msa_insve_d`); lane mistakes can silently change filtering strength.
  - Scratch buffers (`filter48`, `transposed_input`) require exact sizing/layout assumptions.
  - Border/pitch assumptions are strict (`src - 8`, `src - 4*pitch`, etc.); caller must provide valid padding.
- **Study notes**:
  - Build mental model around VP9 spec terms: `mask`, `hev`, `flat`, `flat2`.
  - Trace one pair of functions (`ff_loop_filter_v_16_16_msa` and `ff_loop_filter_h_16_16_msa`) to understand overall architecture.
  - Treat transpose helpers as key glue logic enabling shared filtering math.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/vp9_mc_mmi.c`

- **Purpose**: MIPS MMI (Loongson multimedia ISA) implementation of VP9 motion-compensation subpel interpolation and averaging paths.
- **Important symbols/configuration**:
  - Inline-asm helper macros:
    - `GET_DATA_H_MMI`, `GET_DATA_V_MMI` perform packed multiply-accumulate filter core.
  - Core workers:
    - `convolve_horiz_mmi`, `convolve_vert_mmi`.
    - `convolve_avg_horiz_mmi`, `convolve_avg_vert_mmi`, `convolve_avg_mmi`.
  - Filter table: `vp9_subpel_filters_mmi[3][15][8]` for `regular/sharp/smooth` 8-tap kernels.
  - Generator macro `VP9_8TAP_MIPS_MMI_FUNC` emits put/avg + h/v/hv entrypoints for sizes `64/32/16/8/4`.
- **Dependencies**:
  - `libavutil/mips/mmiutils.h` for asm utility macros (`MMI_ULDC1`, pointer ops, rounding helpers).
  - `vp9dsp.h`, `vp9dsp_mips.h` for API and integration.
- **Integration role**:
  - Implements VP9 subpixel MC for MMI targets, covering direct write (`put`) and blend (`avg`) variants.
  - Handles 2D filtering through temporary buffers in `hv` paths (`temp`, `temp1`, `temp2`).
- **Risks / caveats**:
  - Inline asm is architecture- and compiler-sensitive; register constraints/clobbers are critical.
  - Assumes `mx/my` in `1..15` (`[mx-1]` indexing); invalid motion fractions would read out of bounds.
  - Temporary stack buffers are large (`64*71`, `64*64`); stack pressure matters on constrained systems.
  - Width loop processes 4 bytes per step; correctness depends on VP9 block width contracts.
- **Study notes**:
  - Start from generated public APIs (`ff_put_8tap_*`, `ff_avg_8tap_*`) then drill into `convolve_*`.
  - Compare horizontal vs vertical asm loops; both are the same pipeline with different sample gathering.
  - Keep VP9 filter normalization in mind: fixed-point accumulate + round (`>>7`) + pack/saturate.

