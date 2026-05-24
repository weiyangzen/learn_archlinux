# Research: sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_init_mips.c

Source group: `group-023439-e7a9a1002d64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264chroma_msa.c`

- **Purpose**
  - Implements MIPS MSA-optimized H.264 chroma motion compensation for `put` and `avg` paths.
  - Covers widths `2/4/8`, multiple heights (mostly `2/4/8`), and interpolation modes: horizontal (`hz`), vertical (`vt`), and combined (`hv`).

- **Important symbols / configuration**
  - `chroma_mask_arr[16 * 5]`: precomputed byte-shuffle masks; offsets (`0/32/48/64`) select different packing patterns.
  - Core families:
    - `avc_chroma_hz_*`, `avc_chroma_vt_*`, `avc_chroma_hv_*`
    - `*_and_aver_dst_*` variants for bidirectional averaging.
    - Width dispatchers: `*_2w_msa`, `*_4w_msa`, `*_8w_msa`.
  - Public entry points:
    - `ff_put_h264_chroma_mc{2,4,8}_msa`
    - `ff_avg_h264_chroma_mc{2,4,8}_msa`
  - Coefficients come from subpel offsets (`x`, `y`) and complements (`8-x`, `8-y`), matching bilinear chroma interpolation.

- **Dependencies**
  - `libavutil/mips/generic_macros_msa.h`: vector load/store/shuffle/dot-product helper macros.
  - `h264chroma_mips.h`: external declarations and integration with H.264 DSP wiring.
  - MSA intrinsics (`__msa_*`) and vector types (`v16u8`, `v8u16`, etc.).

- **Integration role**
  - This is the low-level compute backend for chroma MC on MIPS+MSA; wrappers choose interpolation path from `x/y`.
  - Works as a performance-critical leaf in H.264 inter prediction.

- **Risks / noteworthy issues**
  - Highly specialized shape handling; many functions assume constrained heights (`2/4/8`), with limited generic fallback (notably in some `8w` horizontal path).
  - Scalar fallback in `ff_put_h264_chroma_mc2_msa` uses `uint16_t*` casts, which can be sensitive to alignment/aliasing assumptions on strict toolchains.
  - Potential copy/paste bug candidates:
    - `avc_chroma_vt_8x8_msa`: second saturation call repeats `res0..res3` instead of likely `res4..res7`.
    - `avc_chroma_vt_and_aver_dst_8x8_msa`: same repeated saturation pattern.
  - Correctness depends on mask table consistency; mask regressions are hard to spot without bit-exact tests.

- **Study notes**
  - Useful trace path: `ff_put_h264_chroma_mc8_msa` -> `{hz|vt|hv}_8w` -> concrete `{8x4|8x8|nonmult}` kernel.
  - SIMD pipeline pattern repeats: shuffle -> dot product -> scaling/rounding (`<<3`, `srari 6`) -> saturate -> pack/store (optionally average with destination).

---

## `sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_init_mips.c`

- **Purpose**
  - Runtime initialization of `H264DSPContext` function pointers for MIPS targets based on CPU features and stream format constraints.

- **Important symbols / configuration**
  - `ff_h264dsp_init_mips(H264DSPContext *c, int bit_depth, int chroma_format_idc)`
  - CPU feature probes:
    - `have_mmi(cpu_flags)`
    - `have_msa(cpu_flags)`
  - Guard conditions:
    - Most assignments require `bit_depth == 8`.
    - Several chroma hooks are split by `chroma_format_idc <= 1` (4:2:0/4:0:0-like path) vs `>1` (4:2:2 behavior).

- **Dependencies**
  - `libavutil/mips/cpu.h` for feature detection.
  - `h264dsp_mips.h` for backend symbol declarations.
  - `H264DSPContext` definition via included codec headers.

- **Integration role**
  - Central dispatcher binding high-level H.264 decode operations (IDCT, deblock, weighted pred, loop filter strength) to optimized MMI/MSA implementations.

- **Risks**
  - Assignment order matters: MSA block runs after MMI and overwrites overlapping pointers when both are available (likely intentional preference for MSA).
  - Missing/incorrect `bit_depth`/`chroma_format_idc` gating would silently route to wrong kernels.
  - Function-pointer coverage is selective; unassigned ops rely on generic C fallback, which may affect performance consistency across formats.

- **Study notes**
  - Read as a capability matrix: `(ISA x bit depth x chroma format)` -> function table.
  - For debugging backend selection, this file is the first checkpoint before inspecting kernel code.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_mips.h`

- **Purpose**
  - Declaration hub for MIPS H.264 DSP symbols (MSA + MMI), including deblock, IDCT, weighted prediction, qpel put/avg, and intra predictors.

- **Important symbols / configuration**
  - Include guard: `AVCODEC_MIPS_H264DSP_MIPS_H`.
  - Declares:
    - MSA deblock/IDCT/weight/qpel/intra APIs.
    - MMI counterparts for many H.264 DSP primitives.
    - Init-relevant helpers like `ff_h264_loop_filter_strength_msa`.
  - Large grid-style declarations for qpel variants (`mc00..mc33`) across sizes `16/8/4` and both put/avg.

- **Dependencies**
  - `libavcodec/h264dec.h` and `constants.h` for shared H.264 types/constants.
  - Consumed by init and implementation `.c` files across MIPS backend.

- **Integration role**
  - Contract surface between init code and architecture-specific implementations.
  - Enables link-time binding of optimized kernels selected at runtime.

- **Risks**
  - Very large manual prototype set: high maintenance burden and drift risk (signature mismatch, missing declarations, stale symbols).
  - Mixed naming conventions (`h_lpf_*`, `h_loop_filter_*`, `pred*`, `qpel*`) increase chance of wiring mistakes in init code.
  - Header-level API sprawl can hide dead or weakly-tested variants.

- **Study notes**
  - Best read alongside `h264dsp_init_mips.c`: declarations explain what *can* be wired; init file shows what *is* wired under each runtime condition.
  - For auditing coverage, group prototypes by subsystem (deblock, IDCT, weighted MC, qpel, intra) rather than scanning linearly.

