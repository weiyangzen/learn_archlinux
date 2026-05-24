## CHUNK Notes: `sources/graphics/mesa/src/amd/registers/gfx10.json` (bytes `0-262144`)

### Purpose
This chunk is a data-driven hardware description for AMD `gfx10` registers. It defines:
- `enums`: symbolic constants for register bitfields.
- `register_mappings`: symbolic register names mapped to MMIO space (`map.to = "mm"`) with chip scoping (`chips: ["gfx10"]`) and optional `type_ref` for bitfield layout typing.

### Important symbols/configuration
- High-value enum families in this chunk:
  - Surface/tiling/layout: `ArrayMode`, `PipeConfig`, `TileSplit`, `BankWidth/Height`, `MacroTileAspect`, `MicroTileMode`.
  - Render/depth/blend: `ColorFormat`, `SurfaceNumber`, `BlendOp`, `CombFunc`, `ZFormat`, `ZOrder`, `StencilOp`.
  - Pipeline topology/control: `VGT_DI_PRIM_TYPE`, `VGT_EVENT_TYPE`, tessellation enums, shader export/interp enums.
  - Perf/debug controls: `CP_PERFMON_*`, `SPM_PERFMON_STATE`, thread-trace include/exclude enums.
- Register map spans many functional blocks, e.g.:
  - `SQ_*` wave/thread-trace/debug.
  - `GRBM_*`, `CP_*` command processor/status/scratch/doorbells.
  - `SPI_SHADER_*` for PS/VS/GS/HS/LS/ES programs and user-data registers.
  - `COMPUTE_*` dispatch/program/resource controls.
  - `PA_*`, `VGT_*`, `DB_*`, `CB_*`, `SX_*` raster/depth/color state.
  - Large perfcounter data/select register sets across many units.

### Dependencies
- Structural dependency on a consumer that understands this JSON schema (`enums`, `register_mappings`, `chips`, `map.at`, `type_ref`).
- `type_ref` implies external or later-defined register type schemas; those definitions are not visible in this chunk.
- Strong coupling to gfx10 hardware programming model and exact register offsets.

### Integration role
This file is effectively a source-of-truth table for translating symbolic AMD gfx10 register names and enum values into concrete MMIO programming/decoding data used by low-level driver/tooling paths (state setup, debug, perf, tracing).

### Risks
- Offset or enum-value mistakes are high-impact (wrong hardware programming/debug data).
- Many `RESERVED` enum values: accidental use can cause undefined behavior.
- Repeated register patterns (e.g., per-stage/user-data/perfcounter banks) are error-prone for manual edits.
- Chunk is partial: full validation requires remaining file content (likely additional mappings/type definitions).

### Study notes
- Read by block/range (SQ, SPI, COMPUTE, PA/VGT, DB/CB, CP, perf) rather than linearly.
- Cross-check every `type_ref` target existence in later sections/related schema files.
- For auditing, script checks for duplicate `map.at`, missing `type_ref` targets, and inconsistent replicated register families.
