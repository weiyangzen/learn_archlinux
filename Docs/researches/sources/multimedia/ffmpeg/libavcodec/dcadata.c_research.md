# Research: sources/multimedia/ffmpeg/libavcodec/dcadata.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/dcadata.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/dcadata.c/chunk-8b6abfb47738-00001-of-00002_research.md` |
| 2 | 262144-431833 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/dcadata.c/chunk-8b6abfb47738-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b6abfb47738-00001-of-00002`

## `sources/multimedia/ffmpeg/libavcodec/dcadata.c` (Chunk 1/2) — Research Notes

### Purpose
This file is a **static data bank** for FFmpeg’s DCA/DTS decoder path (`libavcodec`).  
In this chunk, there is effectively no logic, only decoder constants and large codebooks used by entropy decoding, ADPCM reconstruction, and quantization/dequantization.

### Important symbols/configuration in this chunk
- Core stream metadata tables:
  - `ff_dca_bit_rates[32]`
  - `ff_dca_channels[16]`
  - `ff_dca_dmix_primary_nch[8]`
  - `ff_dca_quant_index_sel_nbits[DCA_CODE_BOOKS]`
  - `ff_dca_quant_index_group_size[DCA_CODE_BOOKS]`
- ADPCM vector codebook:
  - `ff_dca_adpcm_vb[DCA_ADPCM_VQCODEBOOK_SZ][DCA_ADPCM_COEFFS]`  
  Large signed Q13 coefficient table.
- Quantization/dequantization helpers:
  - `ff_dca_scale_factor_quant6[64]`
  - `ff_dca_scale_factor_quant7[128]`
  - `ff_dca_joint_scale_factors[129]`
  - `ff_dca_scale_factor_adj[4]`
  - `ff_dca_quant_levels[32]`
  - `ff_dca_lossy_quant[32]`
  - `ff_dca_lossless_quant[32]`
- High-frequency VQ table:
  - `DECLARE_ALIGNED(8, const int8_t, ff_dca_high_freq_vq)[1024][32]`  
  Very large aligned codebook; this chunk shows only a partial span of it.

### Dependencies
- `#include <stdint.h>` for fixed-width integer types.
- `#include "libavutil/mem_internal.h"` for `DECLARE_ALIGNED`.
- `#include "dca.h"` and `#include "dcadata.h"` for DCA-specific constants/macros/extern declarations (e.g., `DCA_CODE_BOOKS`, `DCA_ADPCM_*`).

### Integration role
These arrays are consumed by decoder implementation files (outside this chunk) as canonical DTS decode tables.  
This file centralizes “spec constants” and codebooks so decode routines can index quickly without recomputation.

### Risks / maintenance concerns
- **High fragility:** one wrong literal can silently degrade output quality or break decoding.
- **Index safety dependence:** correctness relies on callers honoring table dimensions (many are macro-sized).
- **Performance/ABI assumptions:** alignment (`DECLARE_ALIGNED(8, ...)`) suggests vectorized/optimized access patterns.
- **Review difficulty:** gigantic table diffs are hard to audit; accidental edits are easy to miss.
- **Partial-view caveat:** this chunk ends mid-`ff_dca_high_freq_vq`; full table integrity cannot be validated from this chunk alone.

### Study notes
- Treat this file as a “data contract” with the DTS bitstream spec and decoder math.
- Best next read: DCA decoder code that indexes these tables to map each table to decode stages (bit allocation, ADPCM, high-frequency reconstruction, scale-factor application).

### Chunk 2: `chunk-8b6abfb47738-00002-of-00002`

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
