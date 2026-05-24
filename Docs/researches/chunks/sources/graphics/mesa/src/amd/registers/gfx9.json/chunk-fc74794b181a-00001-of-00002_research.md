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
