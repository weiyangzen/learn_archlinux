## `sources/graphics/mesa/src/amd/registers/gfx11.json` (chunk `ec4cd9314013-00002-of-00002`)

### Purpose
This chunk is the latter half of a GFX11 register metadata table: JSON objects mapping register names to bitfield layouts (`fields`, each with `bits`, `name`, optional `enum_ref`). It is declarative hardware-interface data, not executable logic.

### Important symbols/configuration
- **Schema pattern**:  
  - Register key (e.g. `CP_CPC_STATUS`, `DB_DEPTH_CONTROL`, `SPI_SHADER_PGM_RSRC1_PS`)  
  - `fields`: bit ranges + semantic field names  
  - `enum_ref` links symbolic values to enum tables defined elsewhere in the same JSON/document.
- **Major register families in this chunk**:
  - `CP_*`: command processor control/status, DMA, EOP signaling, IB/DB/ST buffers, perfmon controls.
  - `DB_*`: depth/stencil pipeline state (Z/stencil formats, render overrides, HTILE/compression behavior).
  - `GB_*`, `GCVM*`, `GDS_*`: address config, VM fault status, GDS atomics/resources.
  - `GE_*`, `GRBM_*`: geometry engine and global/broadcast/status/perf control.
  - `PA_*`: clip/raster/scissor/MSAA/binning/VRS/conservative rasterization/su setup.
  - `RLC_*`, `SDMA*`, `RMI_*`: runtime controller and perf/accumulation telemetry controls.
  - `SPI_*`, `SQ_*`, `SX_*`: shader interpolation/program resource registers, wave/thread-trace/debug, blend/export controls.
  - `TCP_*`, `UTCL1_*`, `VGT_*`: texture cache perf filters, UTCL perf counters, draw/index/tessellation pipeline controls.
- **High-value enum-linked fields**:
  - Depth/stencil compare and stencil ops (`CompareFrag`, `StencilOp`, `ZFormat`, etc.).
  - Raster/binning/layout maps (`RbMap`, `PkrMap`, `ScMap`, `SeMap`, etc.).
  - Shader/export formats (`SPI_SHADER_FORMAT`, `SPI_SHADER_EX_FORMAT`).
  - VGT stage/primitive/tessellation controls (`VGT_*` enum refs).

### Dependencies
- Depends on **enum definitions** referenced by `enum_ref` keys (not shown in this chunk but required for full semantic decoding).
- Consumed by Mesa AMD tooling/drivers that decode/pack registers or generate register access metadata.
- Implicit dependency on **GFX11 hardware spec correctness**: bit positions and naming must match ASIC docs.

### Integration role
This chunk provides the canonical per-register bitfield map used to:
- build/validate PM4 packet programming and register writes,
- drive debug/perf tooling (status, busy, perfcounter, thread trace),
- map high-level pipeline state (depth, raster, shader stages, tessellation) to exact register encodings.

### Risks
- **Partial-view risk**: chunk starts/ends mid-file; full context (top-level enums/other registers) is outside this view.
- **Name fidelity quirks**: apparent typos like `SRC_VOLATLE`, `DST_VOLATLE`, `Z_PASS_ACITVE` may be intentional legacy spellings; “fixing” names can break consumers relying on exact keys.
- **Reserved fields ambiguity**: many `RESERVED_FIELD_*`/`UNUSED` entries; writing nonzero values could be hazardous if caller code doesn’t mask properly.
- **Hardware coupling**: wrong bit ranges or enum mapping yields silent GPU misprogramming (hangs, rendering corruption, perf anomalies).

### Study notes
- Treat register groups as subsystem clusters (`CP`, `DB`, `PA`, `SPI`, `SQ`, `VGT`) for faster navigation.
- For reverse-tracing a rendering feature, follow this rough path:
  - front-end draw setup: `VGT_*`, `PA_*`
  - shader interpolation/resources: `SPI_*`
  - depth/stencil behavior: `DB_*`
  - execution/debug/perf: `GRBM_*`, `CP_*`, `SQ_*`, `RLC_*`
- When auditing tooling, verify that enum tables resolve every `enum_ref` used in this chunk and that bit packing honors sparse/non-contiguous ranges.
