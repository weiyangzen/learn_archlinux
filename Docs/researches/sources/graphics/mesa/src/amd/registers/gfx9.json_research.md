# Research: sources/graphics/mesa/src/amd/registers/gfx9.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx9.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx9.json/chunk-fc74794b181a-00001-of-00002_research.md` |
| 2 | 262144-361872 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx9.json/chunk-fc74794b181a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fc74794b181a-00001-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/amd/registers/gfx9.json` (bytes `0-262144` of `00002`)

### Purpose
This chunk is a machine-readable register database for AMD `gfx9` in Mesa.  
It defines:
- Symbolic enums for hardware encodings.
- Register address mappings (`name` + MMIO offset + optional `type_ref`).
- Bitfield schemas for register types (`register_types`) with optional enum bindings.

### Important symbols/configuration in this chunk
- Top-level schema: `enums`, `register_mappings`, `register_types`.
- Chip scoping is explicit: mappings shown are for `chips: ["gfx9"]`.
- Address space mapping uses `{ "to": "mm", "at": <offset> }`.
- Enum-heavy domains covered here include:
  - Surface/layout: `ArrayMode`, `PipeConfig`, `MicroTileMode`, `TileSplit`, `ColorFormat`, `IMG_DATA_FORMAT`, `ZFormat`.
  - Shader/resource formats: `BUF_*`, `IMG_*`, `SPI_SHADER_*`, `SQ_TEX_*`.
  - Raster/depth/blend: `BlendOp`, `CombFunc`, `CBMode`, `ZOrder`, `StencilOp`.
  - Draw/dispatch/events: `VGT_*`, `VGT_EVENT_TYPE`, `COMPUTE_*`.
  - Perf/trace/control: `CP_PERFMON_*`, `SPM_PERFMON_STATE`, thread trace and many perf-counter selects.
- Register-type examples with rich bitfields:
  - `CB_BLEND0_CONTROL`, `CB_COLOR0_INFO`, `CB_COLOR0_DCC_CONTROL`.
  - `COMPUTE_DISPATCH_INITIATOR`, `COMPUTE_PGM_RSRC1/2`, `COMPUTE_RESOURCE_LIMITS`.
  - `ATC_L2_PERFCOUNTER*`, `CP_*` ring/IB/coherency controls.
- Strong reuse pattern via `type_ref` for register families (`CB_COLOR0..7`, many `*_PERFCOUNTER*` registers).

### Dependencies and coupling
- Internal dependency graph:
  - `register_mappings[*].type_ref` -> `register_types`.
  - `register_types[*].fields[*].enum_ref` -> `enums`.
- Naming and enum values must stay synchronized with hardware packet/register programming and any codegen/parsing consumers.
- This chunk is incomplete (`00001/00002`), and `register_types` is cut mid-definition (`CP_COHER_CNTL`), so full validation requires chunk 2.

### Integration role
This file acts as a canonical metadata source for:
- Encoding/decoding register values.
- Building command streams with symbolic constants.
- Debug/trace/perf tooling (status registers, event IDs, perfcounter selects).
- Avoiding hardcoded magic numbers in gfx9 driver paths.

### Risks
- Using reserved enum values (`RESERVED_*`, `Available_*`) can cause undefined behavior.
- Bitfield mistakes are high-impact: wrong offsets or widths can corrupt pipeline state.
- Reused `type_ref` across similar registers is convenient but risky if one register variant diverges.
- Large repetitive mapping blocks are prone to copy/paste drift.
- Partial-file analysis risk: missing later type definitions or overrides may change interpretation.

### Study notes
- Read in order: `register_mappings` entry -> its `type_ref` -> each field’s `enum_ref`.
- Track repeated register families (`CB_COLORn_*`, `SPI_SHADER_USER_DATA_*`, `PA_SC_VPORT_*`) as templates.
- Focus first on key subsystems: shader program setup, color/depth target config, VGT draw controls, compute dispatch, perf/trace controls.
- Finish with chunk `00002` before drawing conclusions about completeness or schema consistency.

### Chunk 2: `chunk-fc74794b181a-00002-of-00002`

### CHUNK: `sources/graphics/mesa/src/amd/registers/gfx9.json` (bytes `262144-361872`)

**Purpose**
- This chunk is a large register-field schema for AMD GFX9, describing bit layouts of hardware registers as JSON metadata (`fields`, `bits`, `name`, optional `enum_ref`).
- It mainly covers command processor, depth/raster, shader interface, texture/resource descriptors, perf counters, and geometry/tessellation control blocks.

**Important symbols/configuration in this chunk**
- `CP_*`: command processor control/status, DMA, coherency, IB/preamble, semaphore/event signaling.
- `DB_*`: depth/stencil pipeline behavior (`DB_DEPTH_CONTROL`, `DB_RENDER_OVERRIDE*`, `DB_Z_INFO`, `DB_STENCIL_*`, `DB_EQAA`).
- `GB_*`: global tiling/address config (`GB_ADDR_CONFIG`, `GB_TILE_MODE0`, `GB_MACROTILE_MODE0`).
- `GRBM_*`: global busy/perf/engine selection (`GRBM_STATUS*`, `GRBM_GFX_INDEX`).
- `PA_*`: clip/raster/scissor/MSAA/binning/conservative raster and setup controls.
- `SPI_*`: interpolation, PS input wiring, shader export formats, shader program resource registers (`SPI_SHADER_PGM_RSRC*`).
- `SQ_*`: buffer/image/sampler resource descriptor words and thread-trace/debug/wave-state registers.
- `SX_*`: blend optimization/downconvert controls.
- `VGT_*`: primitive type/draw initiator, GS/HS/tessellation/streamout and stage enable controls.
- Extensive `enum_ref` usage indicates semantic decoding depends on enum tables elsewhere in the same source.

**Dependencies**
- Depends on enum definitions referenced by `enum_ref` (for example `CompareFrag`, `VGT_DI_PRIM_TYPE`, `EXCP_EN`, `SQ_TEX_*`, `SPI_SHADER_EX_FORMAT`), likely defined in other parts of this JSON.
- Depends on downstream parsers/codegen in Mesa AMD tooling that consume this schema to build register pack/unpack or decoding logic.

**Integration role**
- Acts as hardware-contract data for the GFX9 driver stack: command submission, pipeline state emission, debugging/perf tooling, and descriptor programming all rely on these exact bit definitions.
- Bridges low-level HW docs and higher-level driver code by making register semantics machine-readable.

**Risks**
- Bitfield correctness is critical; a single wrong bit range or enum mapping can silently corrupt rendering or hangs.
- Context-dependent overlapping field definitions exist (for example same bits with alternate enum names in image resource words), which can be misused if consumer logic ignores context.
- Presence of typo-like names (`SEMAPOHRE`, `Z_PASS_ACITVE`) and many `RESERVED/OBSOLETE` fields suggests careful validation is needed when generating strict APIs.
- Many performance/debug knobs are dangerous to expose broadly without guardrails (`TRAP_PRESENT`, thread trace, perf counter modes, cache/coherency controls).

**Study notes**
- Best read by subsystem: `CP/GRBM` (scheduling/status) -> `DB/PA/SX` (raster+depth+blend) -> `SPI/SQ` (shader IO/resources) -> `VGT` (geometry/tessellation/streamout).
- Track recurring patterns: address split (`*_ADDR_HI/LO`), stage resource tuples (`RSRC1/2/3/4`), enable masks, and `enum_ref`-driven decode points.
- For auditing, prioritize registers that directly affect memory access, cache coherency, stage enables, and descriptor formats.
