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
