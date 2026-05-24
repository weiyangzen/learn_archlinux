# Research: sources/multimedia/ffmpeg/libavcodec/mips/vp9_idct_msa.c

Source group: `group-023453-8382f98a2e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp8dsp_mmi.c`

- **Purpose**: Loongson MMI-optimized VP8 DSP backend for decode-time pixel-domain work: inverse transforms, loop filtering, and motion-compensation pixel interpolation/copy for 16/8/4 block widths.
- **Important symbols/configuration**:
  - `MMI_VP8_LOOP_FILTER`, `MMI_PCMPGTUB`, `MMI_BTOH`: core SIMD loop-filter math/packing logic.
  - `PUT_VP8_EPEL*` and `PUT_VP8_BILINEAR*` macro families: horizontal/vertical/hv subpel interpolation kernels (4-tap and 6-tap forms).
  - `fourtap_subpel_filters[7][6]`: packed coefficient table used by epel paths (`mx/my` select phase).
  - Scalar correctness helpers used by “inner/simple” filters: `vp8_simple_limit`, `vp8_normal_limit`, `hev`, `vp8_filter_common_is4tap`, `vp8_filter_common_isnot4tap`.
  - Exported entrypoints `ff_vp8_*_mmi` cover IDCT/DC add, loop filters, and put/epel/bilinear operations across luma/chroma block shapes.
- **Dependencies**:
  - MIPS/MMI utility and constant layers: `vp8dsp_mips.h`, `constants.h`, `libavutil/mips/mmiutils.h`.
  - FFmpeg clipping constants/tables (`ff_crop_tab`, `MAX_NEG_CROP`) and packed constants like `ff_pw_4`, `ff_pw_64`.
- **Integration role**:
  - Architecture-specific implementation of VP8DSP ops; these functions are intended to be wired by MIPS init code (not shown in this snippet) into VP8 decode dispatch.
  - Uses two-pass composition for combined filters (`h4v4`, `h4v6`, `h6v4`, `h6v6`) via temporary aligned buffers.
- **Risks / maintenance concerns**:
  - Heavy inline asm and macro expansion make correctness fragile under refactor; register constraints/clobbers are easy to break.
  - Many kernels read `src` with negative offsets (`-1`, `-2`, `-2*stride`), so callers must guarantee border padding.
  - Bitexact behavior intentionally follows libvpx quirks in comments; changing clamp/round paths can cause subtle mismatch.
  - Stack temp buffers are sized for expected VP8 block heights; misuse with unexpected `h` could overrun.
- **Study notes**:
  - Start from exported `ff_vp8_*` wrappers, then expand one macro family (`PUT_VP8_EPEL8_H6_MMI` etc.) to see dataflow.
  - Track scalar fallback blocks under `#else` as readable reference equations for SIMD asm paths.
  - For loop filtering, compare `vp8_*_inner_mmi` scalar-gated logic versus full `MMI_VP8_LOOP_FILTER` vector path.

## `sources/multimedia/ffmpeg/libavcodec/mips/vp9_idct_msa.c`

- **Purpose**: MIPS MSA-optimized VP9 inverse transform backend implementing IDCT/IADST combinations for 4x4, 8x8, 16x16, and 32x32 blocks, including sparse-coefficient fast paths.
- **Important symbols/configuration**:
  - Transform constants: `cospi_*_64`, `sinpi_*_9`, `VP9_DCT_CONST_BITS=14`, `ROUND_POWER_OF_TWO`.
  - Core macro building blocks: `VP9_DOTP_CONST_PAIR`, `VP9_MADD*`, `VP9_IDCT4x4`, `VP9_IADST4x4`, `VP9_IDCT8x8_1D`, `VP9_IADST8x8_1D`, `VP9_IADST8x16_1D`.
  - Add/store helpers (`VP9_ADDBLK_ST8x4_UB`, etc.) perform clip-to-uint8 and in-place reconstruction add.
  - Public dispatch functions `ff_idct_idct_*`, `ff_iadst_iadst_*`, `ff_idct_iadst_*`, `ff_iadst_idct_*` choose paths by block size and `eob`.
  - EOB specialization thresholds: 8x8 uses `eob==1` / `<=12`; 16x16 uses `==1` / `<=10`; 32x32 uses `==1` / `<=34`.
- **Dependencies**:
  - `libavcodec/vp9dsp.h`, `vp9dsp_mips.h`, and MSA macro layer `libavutil/mips/generic_macros_msa.h`.
  - Relies on MSA vector types/intrinsics and alignment macros (`ALLOC_ALIGNED`, `ALIGNMENT`).
- **Integration role**:
  - Implements VP9DSP inverse-transform function set for MIPS+MSA; intended to be installed in VP9 DSP context init (not shown here).
  - Consumes coefficient blocks, zeroes them post-use, and adds reconstructed residuals directly into destination pixels.
- **Risks / maintenance concerns**:
  - Very macro-dense staged math; small edits can silently alter rounding/sign behavior and break bitexact decode.
  - Architecture lock-in to MSA intrinsics and ordering assumptions from helper macros.
  - Manual fast-path zeroing and staged temporary buffers add readability and audit cost.
  - Sparse-path thresholds are codec-tuned; wrong threshold routing can regress either quality or speed.
- **Study notes**:
  - Read per-size path top-down: exported wrapper -> `*_1_add` / sparse path / full path.
  - Use stage comments (`stage 1/2/3/4`) in 16x16 and 32x32 kernels to map butterfly flow.
  - Verify understanding by matching one macro pipeline against VP9 spec/libvpx reference equations (especially rounding points).

