# Research: sources/graphics/mesa/src/amd/registers/gfx12.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx12.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx12.json/chunk-ed97ffcc327e-00001-of-00002_research.md` |
| 2 | 262144-372733 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx12.json/chunk-ed97ffcc327e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ed97ffcc327e-00001-of-00002`

## `sources/graphics/mesa/src/amd/registers/gfx12.json` (chunk `00001/00002`)

**Purpose**
- Machine-readable register database for AMD `gfx12` GPU blocks.
- Encodes enum values, register address mappings, and bitfield layouts (`register_types`) used to interpret/program HW registers.

**Important symbols/configuration in this chunk**
- `enums`: canonical numeric encodings for many pipeline controls.
- High-impact enum families shown here:
  - Blending/color path: `BlendOp`, `CombFunc`, `CBMode`, `ColorFormat`, `SurfaceNumber`, `SurfaceSwap`, `ROP3`.
  - Depth/stencil/raster: `CompareFrag`, `StencilOp`, `ZFormat`, `ZOrder`, `CLIP_RULE`.
  - Geometry/tessellation: `VGT_DI_PRIM_TYPE`, `VGT_TESS_*`, `VGT_EVENT_TYPE`.
  - Compute/threading: `EXCP_EN`, `FLOAT_MODE`, `CP_PERFMON_*`, `SPM_PERFMON_STATE`.
  - VRS/binning: `VRSrate`, `VRSCombinerModeSC`, `BinningMode`, `BinSizeExtend`.
- `register_mappings`: large address map (`map.to = "mm"`, `chips = ["gfx12"]`) covering:
  - Shader stage programming (`SPI_SHADER_PGM_*`, `SPI_SHADER_USER_DATA_*` for PS/GS/HS).
  - Compute dispatch/state (`COMPUTE_*` registers).
  - DB/CB/PA/SC pipeline state (`DB_*`, `CB_*`, `PA_*`, `VGT_*`).
  - Performance counters and selects across many blocks (`*_PERFCOUNTER*`, `*_SELECT*`).
- `register_types` (partial in this chunk): concrete bitfield schemas, e.g.:
  - `CB_BLEND0_CONTROL`, `CB_COLOR0_INFO`, `CB_TARGET_MASK`, `CB_SHADER_MASK`.
  - `COMPUTE_DISPATCH_INITIATOR`, `COMPUTE_PGM_RSRC1/2/3`, `COMPUTE_RESOURCE_LIMITS`.
  - Several CP/CPC debug/perf structures.
- Chunk ends mid-definition (truncated), so `register_types` is incomplete here.

**Dependencies**
- Internal schema coupling:
  - `register_mappings[*].type_ref` must match keys in `register_types`.
  - `register_types[*].fields[*].enum_ref` must match keys in `enums`.
- Address/type reuse pattern is heavy (many registers share one `type_ref`), so correctness depends on shared definitions being stable.

**Integration role**
- Acts as a source-of-truth table for gfx12 register encode/decode in Mesa AMD stack.
- Likely consumed by tooling/runtime code to:
  - Build packets/state programs.
  - Decode dumps/debug traces/perf counters.
  - Keep symbolic names aligned with hardware numeric protocol.

**Risks**
- Any enum/value drift or bit-range error can silently misprogram hardware state.
- Shared `type_ref` reuse amplifies mistakes across many registers.
- Large contiguous perfcounter/select sections are error-prone for copy/paste misalignment.
- Because this is only chunk 1/2, validation of cross-references cannot be completed yet.

**Study notes**
- Best-first reading path for this file:
  1. Understand schema sections (`enums` → `register_types` → `register_mappings`).
  2. Trace one vertical slice (e.g., PS: `SPI_SHADER_*` + related `type_ref`s).
  3. Trace compute slice (`COMPUTE_*` mappings + `COMPUTE_*` types).
  4. Verify CB/DB color-depth path (`CB_COLOR*`, `DB_*`, blend/depth enums).
- On next chunk, prioritize:
  - Remaining `register_types` completion.
  - Integrity checks: every `type_ref`/`enum_ref` resolves exactly once.

### Chunk 2: `chunk-ed97ffcc327e-00002-of-00002`

## `sources/graphics/mesa/src/amd/registers/gfx12.json` (chunk `ed97ffcc327e-00002-of-00002`)

### Purpose
This chunk is the back half of a GFX12 register-field schema: a machine-readable map of register names to bitfields (and enum bindings) for AMD GPU blocks. It is primarily descriptive metadata, not executable logic.

### Important symbols/configuration in this chunk
- `CP_*` / `CP_CPC_*` / `CP_CPF_*`: command processor control, busy/stall diagnostics, DMA packet controls, IB buffers, EOP/event writeback behavior.
- `DB_*`: depth/stencil pipeline controls (`DB_DEPTH_CONTROL`, `DB_RENDER_OVERRIDE*`, `DB_SHADER_CONTROL`, `DB_Z_INFO`, `DB_STENCIL_*`).
- `GE_*`, `PA_*`, `PA_SC_*`, `PA_SU_*`: geometry/rasterizer setup, binning, clipping, conservative rasterization, VRS knobs, line/point/polygon behavior.
- `SPI_*`: shader interface and export/interp programming (`SPI_PS_INPUT_*`, `SPI_SHADER_PGM_RSRC*`, `SPI_SHADER_*_FORMAT`, launch/throttle controls).
- `SQ_*`: wave/thread-trace and exception/trap state (`SQ_THREAD_TRACE_*`, `SQ_WAVE_*`).
- `GRBM_*`, `RLC_*`, `SDMA*`, `TCP_*`, `TA_*`: global busy/perf counters, SPM/accumulation, DMA/perf instrumentation.
- `VGT_*`: draw/index/tessellation and shader-stage enable state.

### Dependencies
- Heavy use of `enum_ref` (`CompareFrag`, `ForceControl`, `VGT_DI_PRIM_TYPE`, `SPI_SHADER_EX_FORMAT`, etc.) implies dependency on enum definitions elsewhere in this JSON (likely earlier chunk) or companion schemas.
- Field naming/bit layout is coupled to GFX12 hardware packet/register specs; consumers must match exact bit positions.
- Cross-block coherence: many controls interact indirectly (e.g., CP event writes, DB/PA raster/depth state, SPI/SQ shader execution state).

### Integration role
- Serves as a canonical register contract for tooling/drivers to encode, decode, validate, or pretty-print register values.
- Supports performance/debug tooling via busy/stall/status and perfcounter register families.
- Provides stage-by-stage programming surface from draw submission (`CP`/`VGT`) through raster/depth (`PA`/`DB`) to shader execution (`SPI`/`SQ`).

### Risks / quality concerns
- Reserved fields are numerous; accidental writes or incorrect defaults can cause undefined behavior.
- Similar register families with small deltas (`*_INPUT_CNTL_0` vs `*_20`, multiple `*_RSRC*`) are easy to misuse.
- Typo/inconsistency risk exists in source data (example: `Z_PASS_ACITVE` appears misspelled), which can leak into generated code/docs.
- Bit alignment conventions vary (`[2,31]` address lows, split HI/LO registers); incorrect packing is a common integration bug.
- Security/privilege-sensitive fields (`VMID`, `PRIVILEGE`, trap/exception controls) require careful handling in kernel/user boundaries.

### Study notes
- Read by functional block, not alphabetically: `CP -> VGT -> PA/SC/SU -> DB -> SPI/SQ -> perf/debug`.
- Track recurring control themes: `CACHE_POLICY`, `TEMPORAL`, `SPECULATIVE_READ`, `WAVE_LIMIT`, `*_BUSY`, `*_STALL`.
- Build a quick map of “status vs control” registers per block to speed debugging (e.g., `GRBM_STATUS*`, `CP_*_STATUS`, `SQ_THREAD_TRACE_STATUS*`).
- Verify all referenced enums resolve before relying on this chunk for code generation or register decoding.
