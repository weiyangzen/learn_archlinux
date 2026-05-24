# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/epel_neon.S

Source group: `group-023415-25460e02e920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/dsp.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/dsp.h)

- **Purpose**: AArch64 H.26x DSP interface header declaring NEON (and optional `_i8mm`) entry points for HEVC/VVC SAO and motion-compensation paths at 8-bit depth.
- **Important symbols/configuration**:
  - SAO APIs: `ff_h26x_sao_band_filter_*`, `ff_hevc_sao_edge_filter_*`, `ff_vvc_sao_edge_filter_*`.
  - Prototype generators: `NEON8_FNPROTO`, `NEON8_FNPROTO_PARTIAL_4/_5/_6` reduce repetitive declarations across widths.
  - Codec-specific naming split: HEVC functions use `ff_hevc_put_hevc_*`; VVC uses `ff_vvc_put_*`.
  - `_i8mm` suffixed variants expose Arm i8mm-optimized implementations where available.
- **Dependencies**: only C types (`<stddef.h>`, `<stdint.h>`), but semantically tied to assembly/C implementations in the same `h26x` AArch64 backend.
- **Integration role**: Acts as the contract used by init/dispatch code to bind width-specific SIMD kernels for interpolation, uni/bi prediction, weighted prediction, and SAO.
- **Risks**:
  - Large macro-generated surface is easy to desynchronize from actual implementations.
  - Similar names across HEVC/VVC and `hN` vs non-`hN` suffixes increase mis-binding risk in init tables.
- **Study notes**:
  - Read this as an API matrix: operation family × width × codec × variant (`neon`/`_i8mm`).
  - Track parameter differences carefully: HEVC often uses `mx/my`, VVC uses explicit filter pointers (`hf`, `vf`) in many prototypes.

### [sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/epel_neon.S](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavcodec/aarch64/h26x/epel_neon.S)

- **Purpose**: Handwritten AArch64 NEON assembly implementing HEVC/VVC EPEL/pel interpolation and prediction kernels (uni/bi/weighted, h/v/hv), including width-specialized routines and optional i8mm fast paths.
- **Important symbols/configuration**:
  - Constants: `HEVC_MAX_PB_SIZE=64`, `VVC_MAX_PB_SIZE=128`.
  - Filter tables: `epel_filters`, `epel_filters_abs` (signed and abs-encoded taps).
  - Core compute macros: `calc_epelb`, `calc_epelb2`, `calc_epelh`, `calc_epelh2`; loop unrollers `calc_all4/8/12/16`.
  - Headers for setup: `EPEL_*_HEADER` families, stack/call wrappers (`epel_hv`, `epel_uni_hv`, `epel_bi_hv`, `epel_uni_w_hv`).
  - Feature gating: `#if HAVE_I8MM`, `ENABLE_I8MM`/`DISABLE_I8MM`.
  - ABI handling: `load_bi_w_pixels_param` has Apple vs non-Apple stack argument offsets.
- **Dependencies**:
  - `libavutil/aarch64/asm.S` macro framework (`function/endfunc`, `movrel`, LR signing/validation helpers).
  - Runtime dispatch must select these symbols based on CPU features and codec path.
- **Integration role**:
  - Provides the hot-path SIMD primitives called by HEVC/VVC motion-compensation stages.
  - Many “composed” widths (e.g., 48/64/128 variants) are built by chaining smaller kernels, reducing code duplication.
- **Risks**:
  - High maintenance complexity: many near-duplicate width variants and macro layers.
  - Stack-temporary pipelines in hv paths are sensitive to stride/height assumptions and register-save correctness.
  - Cross-platform ABI fragility from explicit stack-arg offsets and manual prologue/epilogue logic.
  - Optional i8mm path doubles surface area; parity bugs between baseline NEON and i8mm are plausible.
- **Study notes**:
  - Understand flow in three layers: horizontal intermediate generation -> vertical finalize -> pack/round for uni/bi/weighted outputs.
  - Start from small-width kernels (`4/8`) before composite wrappers (`32/48/64/128`).
  - Validate rounding/shift constants (`#6`, `#7`, weighted shifts) since they encode codec math details.


