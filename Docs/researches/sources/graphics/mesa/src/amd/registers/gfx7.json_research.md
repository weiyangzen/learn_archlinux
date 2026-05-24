# Research: sources/graphics/mesa/src/amd/registers/gfx7.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx7.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx7.json/chunk-246e76462d06-00001-of-00002_research.md` |
| 2 | 262144-309435 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx7.json/chunk-246e76462d06-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-246e76462d06-00001-of-00002`

## `sources/graphics/mesa/src/amd/registers/gfx7.json` (chunk `00001/00002`)

### Purpose
This chunk defines the **GFX7 register schema** in data form:
- `enums`: numeric domains for hardware bitfields (formats, tiling, blend/depth/stencil ops, primitive/event types, perf states, etc.).
- `register_mappings`: mapping of symbolic register names to MMIO (`"to": "mm"`) offsets for `chips: ["gfx7"]`.
- `register_types`: bitfield layouts for typed registers, with field names, bit ranges, and enum bindings.

### Important symbols/configuration
- **Memory/surface layout enums**: `ArrayMode`, `PipeConfig`, `TileSplit`, `MicroTileMode`, `BankWidth/Height`, `NumBanks`, `MacroTileAspect`.
- **Format enums**: `ColorFormat`, `ZFormat`, `StencilFormat`, `BUF_*`, `IMG_*`, `SurfaceNumber/Swap/Endian`.
- **Pipeline control enums**: `BlendOp`, `CombFunc`, `CompareFrag`, `StencilOp`, `CBMode`, `ZOrder`, `ConservativeZExport`, `ForceControl`.
- **Draw/geometry enums**: `VGT_DI_PRIM_TYPE`, `VGT_EVENT_TYPE`, tessellation enums, shader stage enable enums.
- **Resource/sampler enums**: `SQ_RSRC_IMG_TYPE`, `SQ_TEX_*`, `SQ_SEL_XYZW01`.
- **Typed register examples**:
  - Color/depth state: `CB_COLOR0_INFO`, `CB_BLEND0_CONTROL`, `DB_DEPTH_CONTROL`, `DB_Z_INFO`, `DB_RENDER_OVERRIDE`.
  - Compute shader launch: `COMPUTE_DISPATCH_INITIATOR`, `COMPUTE_PGM_RSRC1/2`, `COMPUTE_RESOURCE_LIMITS`.
  - Command processor: `CP_*` (DMA, coherency, IB bases, perf control, semaphores).
  - Perf counters: `*_PERFCOUNTER*_SELECT` + LO/HI counter registers across many blocks.

### Dependencies and coupling
- Strong **internal references**:
  - `register_types.fields[].enum_ref -> enums`.
  - `register_mappings[].type_ref -> register_types`.
- Reuse pattern is heavy (`type_ref` reused for similar register families, e.g., `CB_COLOR{0..7}_*`, many `*_PERFCOUNTER*` selectors).
- Some mapped registers are untyped in this chunk (no `type_ref`), implying raw access or type defined elsewhere/later.

### Integration role
- This file is a **single source of truth** for GFX7 register metadata used by parser/consumer code to:
  - decode/encode bitfields,
  - map symbolic register names to MMIO addresses,
  - apply per-chip register semantics consistently.
- It spans major GPU blocks: SQ/SPI/CP/GRBM/VGT/DB/CB/PA/TA/GDS/perfmon.

### Risks / footguns
- **Schema drift risk**: incorrect enum values/bit ranges would silently corrupt command packets or state programming.
- **Reserved entries** are present throughout; accidental use is hazardous.
- **Type reuse risk**: shared `type_ref` across many registers is compact but can hide subtle per-register differences.
- **Addressing assumptions**: offsets are absolute MMIO indices; misuse of units/alignment is easy.
- **Partial-view risk**: this chunk ends mid-`register_types` (`PA_CL_VS_OUT_CNTL`), so full validation requires chunk 2.

### Study notes
- Read by block, not linearly:
  1. `enums` for allowed values,
  2. `register_types` for bit layout,
  3. `register_mappings` for where each typed register lives.
- For debugging state programming, start from mapped register name -> `type_ref` -> field enum domain.
- In follow-up chunk, confirm remaining `register_types` completeness and any late-added mappings/types.

### Chunk 2: `chunk-246e76462d06-00002-of-00002`

## CHUNK Notes — `sources/graphics/mesa/src/amd/registers/gfx7.json` (bytes `262144-309435`)

- **Purpose**
  - This chunk is a hardware register schema slice for AMD GFX7: register names mapped to bit ranges, field names, and `enum_ref` links.
  - It is declarative metadata (not logic), likely used to generate/register-pack decode helpers in Mesa’s AMD stack.

- **Important symbols/configuration in this slice**
  - `PA_*` (`PA_CL_VTE_CNTL`, `PA_SC_*`, `PA_SU_*`): clip/viewport transform, scissor/AA/sample locations, raster mode, line/point/polygon setup, cull/fill behavior.
  - `SPI_*`: PS interpolation (`SPI_PS_INPUT_*`, `SPI_PS_IN_CONTROL`), sprite/flat-shade controls, shader export formats, per-stage program resource registers (`SPI_SHADER_PGM_RSRC1_*`, `RSRC2_*`, `RSRC3_*`).
  - `SQ_*`: buffer/image/sampler resource words (`SQ_BUF_RSRC_*`, `SQ_IMG_RSRC_*`, `SQ_IMG_SAMP_*`), cache invalidation, perf counters, thread trace controls/status, wave debug/status registers.
  - `VGT_*`: index/draw initiator, primitive type/order, GS/HS/tessellation/streamout/ring sizing/stage-enable controls.
  - Perf/monitoring spread across blocks: `RLC_*`, `SX_*`, `TCC_*`, `TD_*`, `SQ_*`, `VGT_*`.

- **Dependencies**
  - Strong dependency on enum tables via `enum_ref` (for example `VGT_DI_PRIM_TYPE`, `SPI_SHADER_EX_FORMAT`, `EXCP_EN`, `SQ_TEX_*`); these must exist elsewhere in the same JSON or companion metadata.
  - Depends on consumers that interpret `[lo, hi]` bit ranges consistently and handle stage-specific register variants (`*_VS`, `*_PS`, `*_HS`, etc.).

- **Integration role**
  - Forms a canonical contract between driver codegen/packing utilities and GFX7 hardware packet/register programming.
  - Enables consistent encoding/decoding for pipeline state setup, shader resource programming, and debugging/perf tooling.

- **Risks / quality flags visible in chunk**
  - Potential metadata defects: duplicated field entry in `SQ_THREAD_TRACE_MASK` (`RANDOM_SEED` appears twice on `[16,31]`), and typo-like field `UNUNSED` in `SQ_IMG_RSRC_WORD6`.
  - Many `RESERVED` bits: accidental writes by generic packers can cause undefined behavior if not masked.
  - Same-named fields across different registers/stages can be misapplied if tooling does not scope by register key.

- **Study notes**
  - Best read by block prefix (`PA`, `SPI`, `SQ`, `VGT`) to map directly to fixed-function vs shader-core pipeline stages.
  - Verify all `enum_ref` targets and audit duplicate/typo fields before relying on auto-generated code.
  - Cross-check stage resource regs (`RSRC1/2/3`) together; they jointly define occupancy, scratch/LDS, exceptions, and debug behavior.
