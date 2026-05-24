# Research: sources/multimedia/ffmpeg/libavcodec/mips/hevc_lpf_sao_msa.c

Source group: `group-023444-62e5428ef687`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_idct_msa.c`

**Purpose**
- MIPS MSA-optimized HEVC inverse transform and reconstruction helpers:
  - IDCT for `4x4`, `8x8`, `16x16`, `32x32`
  - DC-only fast paths for same block sizes
  - Residual add-back (`addblk`) to 8-bit destination
  - Special luma 4x4 transform variant
- Exposes FFmpeg entrypoints (`ff_hevc_*_msa`) that dispatch to static SIMD kernels.

**Important symbols/config**
- Constant transform tables: `gt8x8_cnst`, `gt16x16_cnst`, `gt32x32_cnst0/1/2` (64-byte aligned).
- Core macro kernels:
  - `HEVC_IDCT4x4_COL`, `HEVC_IDCT8x8_COL`, `HEVC_IDCT16x16_COL`
  - `HEVC_EVEN16_CALC`
  - `HEVC_IDCT_LUMA4x4_COL`
- Two-pass transform pattern (column pass with shift `7`, row pass with shift `12`) is consistent across sizes.
- 32x32 path decomposes into repeated `8x32` column transforms plus transpose helpers.

**Dependencies**
- `libavutil/mips/generic_macros_msa.h` for MSA vector load/store/pack/transposition/macros.
- `libavcodec/mips/hevcdsp_mips.h` for HEVC DSP interface declarations.
- Requires MSA-capable MIPS target and correct compile-time CPU feature selection.

**Integration role**
- Performance-critical backend for HEVC decode reconstruction on MIPS.
- Called through HEVC DSP function pointers; this file provides concrete implementations selected by arch init code elsewhere.
- Works directly on transform coefficient buffers and pixel planes, so it sits between entropy/recon logic and final filtered frame output.

**Risks**
- Heavy macro/intrinsic usage makes logic hard to audit; small ordering/sign mistakes can cause visible artifacts.
- Alignment and transpose assumptions are strict; misuse can corrupt output silently.
- Saturation/rounding behavior is tightly codec-sensitive; changing shifts or clamp points risks bitstream mismatch.
- `col_limit` parameters in wrappers are ignored here, so any expectation of partial-column optimization is not implemented in this backend.

**Study notes**
- Trace one size end-to-end (`hevc_idct_8x8_msa`) to internalize pass ordering and transpose cadence.
- Compare DC-only functions vs full IDCT to understand fast-path gating in higher layers.
- Pay close attention to buffer layout transforms in `hevc_idct_16x16_msa`/`hevc_idct_32x32_msa`; that is where most maintainability complexity lives.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_lpf_sao_msa.c`

**Purpose**
- MIPS MSA implementations of HEVC in-loop postprocessing:
  - Deblocking loop filter (luma/chroma, horizontal/vertical)
  - SAO band filter
  - SAO edge filter for EO directions `0/90/45/135`
- Provides public wrappers (`ff_hevc_loop_filter_*_msa`, `ff_hevc_sao_*_msa`) used by decoder pipeline.

**Important symbols/config**
- Loop filter cores:
  - `hevc_loopfilter_luma_hor_msa`, `hevc_loopfilter_luma_ver_msa`
  - `hevc_loopfilter_chroma_hor_msa`, `hevc_loopfilter_chroma_ver_msa`
- SAO kernels are width-specialized:
  - `*_4width_msa`, `*_8width_msa`, `*_16multiple_msa`
- Runtime partitioning:
  - Wrapper functions split work by width chunks (`16`, then `8`, then tail `4`).
  - Edge-filter wrapper switches by `eo` mode (`0..3`).
- Deblocking decisions implement strong/weak filtering selection using `beta`, `tc`, local gradients, and PCM/no-filter flags (`p_is_pcm`, `q_is_pcm`).

**Dependencies**
- `generic_macros_msa.h` for vector primitives/transposes.
- `hevcdsp_mips.h` and HEVC constants/macros (`MAX_PB_SIZE`, `AV_INPUT_BUFFER_PADDING_SIZE`) for stride and interface coupling.
- Depends on HEVC decoder-provided boundary flags and threshold arrays being valid.

**Integration role**
- Runs after inverse transform/recon on block edges as part of HEVC normative in-loop filtering.
- Modifies reconstructed pixels in-place (or writes to destination for SAO), directly impacting final visual quality and reference frames.

**Risks**
- Extremely branchy SIMD control flow (strong/weak/mixed paths) is fragile; regressions can be subtle and content-dependent.
- Many pointer offset patterns (`src ± stride*k`, neighbor taps) are easy to break during refactors.
- Width-tail logic relies on exact chunk progression; boundary bugs likely appear first on non-multiple widths.
- Uses signed saturating arithmetic tricks (`xori 128` before/after add); easy to misuse if ported/edited.

**Study notes**
- Start with one filter family at a time:
  1. Luma deblock decision tree (`flag0/flag1`, `cmp2/cmp3` masks).
  2. SAO band filter (class lookup via `vshf`).
  3. One SAO edge direction, then compare others for neighbor pattern differences.
- Verify understanding by mapping each EO mode to neighbor geometry and corresponding source shifts.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hevc_macros_msa.h`

**Purpose**
- Small macro utility header for reusable HEVC MSA filter dot-product kernels (4-tap and 8-tap variants).

**Important symbols/config**
- Macros:
  - `HEVC_FILT_8TAP_SH`, `HEVC_FILT_8TAP`
  - `HEVC_FILT_4TAP_SH`, `HEVC_FILT_4TAP_SW`, `HEVC_FILT_4TAP`
- Encapsulate `dotp + dpadd` sequences for either 16-bit (`_SH`) or 32-bit accumulation (`_SW`/default).

**Dependencies**
- Requires vector typedefs/macros/intrinsics from surrounding MSA include stack.
- Header guard: `AVCODEC_MIPS_HEVC_MACROS_MSA_H`.

**Integration role**
- Shared low-level building blocks used by MIPS HEVC DSP implementation files to reduce repeated intrinsic boilerplate.

**Risks**
- Macro side effects and type expectations are strict; unsafe arguments can expand unpredictably.
- Mixed signedness/cast behavior (`v16i8`, `v8i16`, `v4i32`) can introduce subtle bugs if reused outside expected patterns.

**Study notes**
- Treat these as primitive operators; understanding their accumulator width differences is key before modifying any higher-level HEVC MSA kernels.

