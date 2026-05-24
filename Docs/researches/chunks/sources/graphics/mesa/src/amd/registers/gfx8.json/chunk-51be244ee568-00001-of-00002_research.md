## `sources/graphics/mesa/src/amd/registers/gfx8.json` (chunk `51be244ee568-00001-of-00002`)

### Purpose
This chunk is the front half of the GFX8 register database in JSON form. It defines:
- Hardware enums (format/tile/blend/compare/topology/perf/event constants).
- Register address mappings (`register_mappings`) for `chips: ["gfx8"]`.
- Bitfield schemas (`register_types`) that decode/encode register values.

### Important symbols and configuration
- `enums`: core canonical value sets used across many register fields.
  - Memory/layout: `ArrayMode`, `PipeConfig`, `TileSplit`, `BankWidth/Height`, `NumBanks`, `MicroTileMode`, `MacroTileAspect`.
  - Resource formats: `BUF_*`, `IMG_*`, `ColorFormat`, `SurfaceNumber`, `SurfaceSwap`, `ZFormat`, `StencilFormat`.
  - Pipeline behavior: `BlendOp`, `CombFunc`, `CompareFrag`, `StencilOp`, `VGT_*`, `SQ_TEX_*`, `SPI_SHADER_*`, `ROP3`.
  - Event/perf control: `VGT_EVENT_TYPE`, `CP_PERFMON_*`, `SPM_PERFMON_STATE`.
- `register_mappings`:
  - Schema pattern: `{ chips, map:{at,to}, name, type_ref? }`.
  - Large blocks map stage/state registers: `SPI_SHADER_*_{PS,VS,GS,ES,HS,LS}`, `COMPUTE_*`, `DB_*`, `CB_COLOR[0..7]_*`, `VGT_*`, `CP_*`, `*_PERFCOUNTER*`.
  - `type_ref` links each mapped register to a bitfield definition in `register_types`.
- `register_types`:
  - Defines field bit ranges and optional `enum_ref`.
  - Examples:
    - Render target/depth state: `CB_COLOR0_INFO`, `CB_BLEND0_CONTROL`, `DB_DEPTH_CONTROL`, `DB_RENDER_OVERRIDE*`.
    - Compute dispatch/program: `COMPUTE_DISPATCH_INITIATOR`, `COMPUTE_PGM_RSRC1/2`, `COMPUTE_RESOURCE_LIMITS`.
    - Command processor/cache ops: `CP_COHER_*`, `CP_DMA_*`, `CP_EOP_*`.

### Dependencies and integration role
- Internal dependency graph in this file:
  - `register_mappings.type_ref` -> `register_types` entry.
  - `register_types.fields[].enum_ref` -> `enums` entry.
- Integration role (inferred from structure):
  - Acts as machine-readable source for AMD GFX8 register packing/unpacking, validation, tracing, and command emission tooling in Mesa’s AMD stack.
  - Serves as a single source of truth for register offsets plus field semantics.

### Risks and correctness concerns
- This is only chunk 1/2; later `register_types` and mappings are missing in this view, so cross-reference completeness cannot be verified yet.
- Numerous `RESERVED_*` enum values and reused `type_ref` aliases require strict handling to avoid exposing unsupported modes.
- Repeated per-slot/per-stage register blocks (e.g., `CB_COLOR0..7_*`, `SPI_SHADER_USER_DATA_*`) are high-risk for off-by-one or copy/paste mapping mistakes.
- Naming typos appear in field identifiers (for example `Z_PASS_ACITVE`, `SEMAPOHRE`), so consumers must treat names as stable identifiers, not corrected English.

### Study notes
- Read this file as a 3-layer model: `enums` -> `register_types` -> `register_mappings`.
- For any register, decode flow is: find mapping by `name`/offset, follow `type_ref`, then resolve each field’s `enum_ref`.
- Prioritize auditing high-impact blocks first: `COMPUTE_*`, `SPI_SHADER_*`, `DB_*`, `CB_COLOR*`, and `CP_COHER/CP_DMA/CP_EOP` paths.
