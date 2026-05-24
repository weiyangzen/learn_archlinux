# Research: sources/graphics/mesa/src/amd/registers/gfx11.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx11.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx11.json/chunk-ec4cd9314013-00001-of-00002_research.md` |
| 2 | 262144-372700 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx11.json/chunk-ec4cd9314013-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ec4cd9314013-00001-of-00002`

## Chunk Notes: `sources/graphics/mesa/src/amd/registers/gfx11.json` (bytes 0–262144)

### Purpose
Machine-readable GFX11 register specification for AMD in Mesa: enums, register address mappings, and bitfield layouts used to encode/decode GPU register state.

### Key Structures and Symbols
- `enums`: numeric domains for register fields (examples: `BlendOp`, `CombFunc`, `ColorFormat`, `SurfaceNumber`, `VGT_EVENT_TYPE`, `VRSrate`, `EXCP_EN`, `FLOAT_MODE`).
- `register_mappings`: binds symbolic register names to MMIO offsets (`map: {"at": ..., "to": "mm"}`), gated by `chips: ["gfx11"]`.
- `register_types`: bitfield schemas with `bits`, `name`, and optional `enum_ref`.
- Common reuse patterns:
  - Many registers share one `type_ref` (e.g., per-MRT/per-viewport/per-counter replicated registers).
  - Address high/low pairing is explicit (`*_LO`, `*_HI`).
- Major mapped blocks visible in this chunk:
  - Shader/wave/debug (`SQ_WAVE_*`, `SPI_SHADER_*`)
  - Compute dispatch/state (`COMPUTE_*`)
  - Graphics fixed-function state (`PA_*`, `VGT_*`, `DB_*`, `CB_*`, `SX_*`)
  - Thread trace/SPM/perfmon (`SQ_THREAD_TRACE_*`, `RLC_SPM_*`, many `*_PERFCOUNTER*`)
  - DMA/command processor control (`CP_*`, `SDMA*`)

### Dependencies
- Internal consistency dependencies:
  - `register_types.*.fields[].enum_ref` must match entries in `enums`.
  - `register_mappings[].type_ref` must match keys in `register_types`.
- External integration dependency:
  - Downstream Mesa AMD codegen/parsing/state-emission logic relies on these names, offsets, and bit ranges being exact.

### Integration Role
This file is the authoritative GFX11 register metadata layer used by driver-side register programming paths (graphics, compute, perf, tracing). It bridges symbolic state in code to concrete MMIO addresses and packed bitfields.

### Risks / Fragility
- Hardware correctness risk: wrong bit ranges/enum values/offsets can cause silent rendering errors, hangs, or perf issues.
- Reused `type_ref` across many registers improves deduplication but can mask per-register exceptions.
- Many `RESERVED` bits/values: accidental writes may be undefined.
- Large perf-counter matrix (select/config/result regs) is easy to miswire.
- This chunk ends mid-definition (`CP_APPEND_ADDR_HI` field text truncates at `"CAC...`), so schema completeness cannot be confirmed here.

### Study Notes
- In next chunk, verify:
  - Completion of truncated `register_types` entries.
  - No dangling `type_ref` / `enum_ref`.
  - Whether any mapped registers intentionally omit `type_ref` (raw writes) vs missing metadata.
- For practical understanding, trace one flow end-to-end:
  1. Pick a register (e.g., `CB_BLEND0_CONTROL`).
  2. Use `register_mappings` for MMIO offset.
  3. Use `register_types` + `enums` to pack fields.
  4. Compare with command emission path in AMD driver code.

### Chunk 2: `chunk-ec4cd9314013-00002-of-00002`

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
