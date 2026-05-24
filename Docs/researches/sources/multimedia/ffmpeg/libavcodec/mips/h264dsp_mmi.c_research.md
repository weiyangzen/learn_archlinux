# Research: sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_mmi.c

Source group: `group-023440-191cdeb0f5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_mmi.c`

### Purpose
Loongson MMI SIMD implementation of H.264 DSP hot paths for 8-bit decode: residual add, IDCT/IDCT8, weighted prediction, and in-loop deblocking (luma/chroma, vertical/horizontal, inter/intra). It replaces scalar C paths with packed-byte/packed-halfword inline assembly for MIPS/Loongson targets.

### Important symbols and configuration
- Core pixel/residual ops:
  - `ff_h264_add_pixels4_8_mmi`
  - `ff_h264_idct_add_8_mmi`, `ff_h264_idct8_add_8_mmi`
  - DC-only fast paths: `ff_h264_idct_dc_add_8_mmi`, `ff_h264_idct8_dc_add_8_mmi`
- Block dispatchers based on non-zero counts (`nnzc`) and `scan8`:
  - `ff_h264_idct_add16_8_mmi`, `ff_h264_idct_add16intra_8_mmi`
  - `ff_h264_idct8_add4_8_mmi`, `ff_h264_idct_add8_8_mmi`, `ff_h264_idct_add8_422_8_mmi`
- Dequant + luma DC IDCT:
  - `ff_h264_luma_dc_dequant_idct_8_mmi`
  - Contains `#if HAVE_LOONGSON3` branch (`clz`) for scaling path.
- Weighted prediction:
  - 16/8/4-wide mono+biweight variants (`ff_h264_weight_pixels*_8_mmi`, `ff_h264_biweight_pixels*_8_mmi`)
- Deblocking:
  - Vertical/horizontal, luma/chroma, intra/inter variants (`ff_deblock_*_8_mmi`)
  - Wrapper split for 16-wide luma edges (`ff_deblock_v_luma_8_mmi`, `ff_deblock_v_luma_intra_8_mmi`)
- Macro/constants usage:
  - MMI load/store/address macros (`MMI_LDC1`, `MMI_SDC1`, `PTR_ADDU`, etc.)
  - register constraint helpers (`DECLARE_VAR_LOW32`, `DECLARE_VAR_ALL64`, `DECLARE_VAR_ADDRT`)
  - vector constants (`ff_pw_1`, `ff_pw_32`, `ff_pb_1`, `ff_pb_3`, `ff_pb_A1`)

### Dependencies
- `libavcodec/bit_depth_template.c` (template-provided symbols like scan tables/constants in 8-bit build context).
- `h264dsp_mips.h` (MIPS H264 DSP declarations/init glue).
- `libavutil/mips/mmiutils.h` (MMI asm helper macros and register abstractions).
- `libavutil/mem_internal.h` (alignment helpers like `DECLARE_ALIGNED`).

### Integration role
This file is the architecture-specific backend used when FFmpeg selects MIPS/Loongson H.264 DSP hooks. Higher-level decoder code calls generic H.264 DSP callbacks; this file provides the optimized implementations plugged by MIPS init logic.

### Risks / maintenance concerns
- Heavy inline asm is hard to audit; correctness depends on exact MMI semantics and constraints.
- Manual stack pointer manipulation inside asm blocks (`$sp` adjustments) increases fragility.
- Portability is narrow: tied to Loongson MMI instruction set and FFmpeg’s MIPS macro layer.
- Many routines mutate input blocks (zeroing residuals) as part of contract; misuse could break caller expectations.
- Subtle behavior coupling with H.264 thresholds (`alpha/beta/tc0`) and saturating arithmetic; tiny changes can cause visible artifacts.
- 32-bit vs 64-bit register-path macros and `mips_reg` casting are sensitive to ABI/toolchain differences.

### Study notes
- Best reading order:
  1. `idct*_add` + DC fast paths
  2. `idct_add*` dispatchers using `nnzc/scan8`
  3. weighted prediction kernels
  4. deblock kernels + wrapper functions
- For understanding deblock code, track conceptual p2/p1/p0|q0/q1/q2 lanes and map them to packed-byte ops (`psubusb`, `pavgb`, mask gating with `tc0/alpha/beta`).
- Compare each asm kernel against FFmpeg generic C H.264 DSP equivalents to verify algorithmic parity before modifying.

