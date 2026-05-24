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
