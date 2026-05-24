# Research: sources/graphics/mesa/src/amd/registers/gfx10.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx10.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx10.json/chunk-4568eaf6adb2-00001-of-00002_research.md` |
| 2 | 262144-402500 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx10.json/chunk-4568eaf6adb2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4568eaf6adb2-00001-of-00002`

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

### Chunk 2: `chunk-4568eaf6adb2-00002-of-00002`

## CHUNK Notes: [gfx10.json](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/registers/gfx10.json) (`chunk-4568eaf6adb2-00002-of-00002`)

- **Purpose (from this chunk)**: Defines a large portion of GFX10 register metadata:
  - MMIO register entries (`name`, `map.at`, optional `type_ref`) for later-address blocks (notably RLC/SPM/perf areas).
  - `register_types` bitfield schemas (`fields` with bit ranges and optional `enum_ref`) for many graphics/compute pipeline blocks.

- **Important symbols/configuration**
  - **Address map entries**: examples include `RLC_SPM_ACCUM_*`, `RLC_PERFMON_*`, `RMI_PERFCOUNTER*`, `GC_ATC_L2_*`, `GCMC_VM_L2_*`, `PA_PH_*`, `GL1A_*`, `CHA_*`, `GUS_*`.
  - **Core schema pattern**:
    - Register instance: `chips: ["gfx10"]`, `map: {"at": <offset>, "to": "mm"}`, `name`, optional `type_ref`.
    - Type definition: `register_types.<TYPE>.fields[]` with `bits` and optional `enum_ref`.
  - **Major functional families in this chunk**:
    - Color/depth/raster: `CB_*`, `DB_*`, `PA_*`, `SX_*`.
    - Command processor and coherency/DMA: `CP_*`.
    - Shader/program resources: `COMPUTE_*`, `SPI_SHADER_*`, `SQ_*`.
    - Geometry/tessellation/streamout: `GE_*`, `VGT_*`.
    - Performance/telemetry: widespread `*_PERFCOUNTER*`, `RLC_SPM_*`, thread-trace (`SQ_THREAD_TRACE_*`).

- **Dependencies**
  - Heavy dependency on enum definitions via `enum_ref` (e.g., `BlendOp`, `CompareFrag`, `VGT_*`, `EXCP_EN`, etc.), which must exist elsewhere in the same JSON or companion register metadata.
  - Tooling that consumes this JSON must understand:
    - Bit-range packing/unpacking.
    - Shared/reused type definitions via `type_ref`.
    - Chip filtering (`gfx10`).

- **Integration role**
  - Acts as declarative hardware-register source-of-truth for AMD GFX10 in Mesa’s register stack.
  - Enables generated/centralized register access logic, perf counter programming, pipeline state programming, and debug/perf tooling without hardcoding bit layouts in many places.

- **Risks / caveats**
  - **Partial-view limitation**: this is chunk 2/2, so context like full enum/type coverage is not visible here.
  - **Name sensitivity**: apparent misspellings (`SEMAPOHRE`, `ACITVE`, `VOLATLE`) may be intentional legacy identifiers; “fixing” names can break consumers.
  - **Reserved bits** are frequent; accidental writes or wrong masks can cause undefined hardware behavior.
  - Reused `type_ref` across many registers increases blast radius if a type definition is edited incorrectly.

- **Study notes**
  - Start by following one subsystem end-to-end (e.g., `RLC_SPM_*` control/status + counter types) to understand control flow.
  - Then map pipeline stages by prefix (`PA_`, `SPI_`, `SQ_`, `VGT_`) to see how shader/raster/tessellation state is encoded.
  - For any modification, verify both the register instance (`type_ref`) and the target `register_types` bit layout before changing fields.
