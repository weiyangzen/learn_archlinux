## `sources/multimedia/ffmpeg/libavcodec/dcadata.c` (chunk `8b6abfb47738-00002-of-00002`)

### Purpose
This chunk is the data-heavy tail of FFmpeg’s DTS/DCA codec table file: mostly static lookup tables for filtering, quantization, scale-factor mapping, downmix gain mapping, and residual-symbol decoding. It contains no control flow, only constants used by decode/synthesis paths.

### Important symbols/configuration
- FIR/filter banks (float + fixed-point mirrors):
  - `ff_dca_fir_32bands_perfect`, `ff_dca_fir_32bands_nonperfect`
  - `ff_dca_fir_64bands`
  - Fixed-point counterparts: `*_fixed` arrays (`int32_t`)
- LFE filters:
  - `ff_dca_lfe_fir_64`, `ff_dca_lfe_fir_128`
  - `ff_dca_lfe_fir_64_fixed`
  - Comments document spec-table permutation/reflection and `SCALE(c)` preprocessing.
- Downmix tables:
  - `ff_dca_dmixtable`, `ff_dca_inv_dmixtable`
  - Piecewise dB-grid encoding noted in comments.
- XLL/extended tools:
  - `ff_dca_xll_refl_coeff`, `ff_dca_xll_band_coeff`
- Scalefactor/grid mappings:
  - `ff_dca_grid_*`, `ff_dca_scf_*`, `ff_dca_grid_1_weights`
- Residual-symbol packing/levels:
  - `ff_dca_rsd_pack_5_in_8`, `ff_dca_rsd_pack_3_in_7`
  - `ff_dca_rsd_level_*`
- Windows/quant/step sizes:
  - `ff_dca_long_window`, `ff_dca_quant_amp`, `ff_dca_st_coeff`
  - `ff_dca_lfe_step_size_16`, `ff_dca_lfe_step_size_24`
- Alignment/ABI detail:
  - pervasive `DECLARE_ALIGNED(16, ...)` for SIMD-friendly memory layout.

### Dependencies
- Depends on FFmpeg codec headers/macros (e.g., `DECLARE_ALIGNED`, constants like `FF_DCA_DMIXTABLE_SIZE`).
- Consumed by DTS decoder/synthesis modules in `libavcodec` (table-driven math, band transforms, downmix, LFE handling).

### Integration role
- Centralizes spec-derived constants to keep runtime decode code branch-light and bit-exact.
- Provides both float and fixed-point coefficient families for different decode paths/platforms.
- Encodes nontrivial spec index permutations directly in table layout to simplify inner loops.

### Risks / maintenance concerns
- High risk of silent decode regressions from any single-value edit.
- Float/fixed table drift risk if one is regenerated without the other.
- Spec-permutation comments are critical; misreading them can break LFE reconstruction.
- One in-file note flags a spec anomaly (“duplicated row”)—easy area for accidental “cleanup” bugs.
- Several tables are symmetric/reflected; accidental reordering can defeat expected phase/window behavior.

### Study notes
- Treat this file as immutable reference data unless regenerating from authoritative scripts/spec.
- Validate edits with bit-exact decode vectors and cross-check float vs fixed outputs.
- When auditing decode behavior, start from symbol-name clusters:
  - `fir_*` (subband synthesis),
  - `lfe_*` (LFE path),
  - `dmix*` (downmix gains),
  - `grid/scf*` (scalefactor interpolation/mapping),
  - `rsd_*` (residual coding levels/packing).
