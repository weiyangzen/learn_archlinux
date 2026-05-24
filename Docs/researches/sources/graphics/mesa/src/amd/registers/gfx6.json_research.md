# Research: sources/graphics/mesa/src/amd/registers/gfx6.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/registers/gfx6.json`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx6.json/chunk-6f8cf5c57d7a-00001-of-00002_research.md` |
| 2 | 262144-285433 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/registers/gfx6.json/chunk-6f8cf5c57d7a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6f8cf5c57d7a-00001-of-00002`

## `sources/graphics/mesa/src/amd/registers/gfx6.json` (chunk `00001/00002`, bytes `0-262144`)

### Purpose
- Machine-readable GFX6 register database: enums, MMIO register address mappings, and typed bitfield layouts.
- Encodes hardware-facing constants for AMD GPU pipeline blocks (CP/GRBM/VGT/SPI/SQ/PA/SC/DB/CB/COMPUTE, etc.).

### Important symbols/configuration in this chunk
- `enums`: large canonical value sets used by bitfields.
  - Memory/tile layout: `ArrayMode`, `PipeConfig`, `TileSplit`, `MicroTileMode`, `NumBanks`, `BankWidth/Height`, `MacroTileAspect`.
  - Format/packing: `ColorFormat`, `ZFormat`, `StencilFormat`, `BUF_*`, `IMG_*`, `Surface*`.
  - Pipeline behavior: `VGT_*` primitive/topology/source enums, `BlendOp`/`CombFunc`, `CompareFrag`, `StencilOp`, `ZOrder`.
  - Events/perf: `VGT_EVENT_TYPE`, `CP_PERFMON_*`, `SPM_PERFMON_STATE`.
- `register_mappings`:
  - `chips: ["gfx6"]`, `map: {"to":"mm","at":...}` maps register names to MM space offsets.
  - Optional `type_ref` links mapping entries to structured bitfields in `register_types`.
  - Visible ranges include shader wave debug regs (`SQ_WAVE_*`), command processor (`CP_*`), graphics front-end (`GRBM_*`, `IA_*`, `VGT_*`), shader stages (`SPI_SHADER_*`), compute (`COMPUTE_*`), depth/color buffers (`DB_*`, `CB_COLOR*`), scissor/viewport (`PA_SC_*`, `PA_CL_*`).
- `register_types`:
  - Defines packed field slices (`bits: [lo, hi]`), with optional `enum_ref`.
  - Examples: `CB_BLEND0_CONTROL`, `DB_DEPTH_CONTROL`, `PA_SU_SC_MODE_CNTL`, `SPI_PS_INPUT_CNTL_0`, `COMPUTE_PGM_RSRC*`, `CP_COHER_CNTL`, `GB_TILE_MODE*`.

### Dependencies and cross-links
- Internal schema dependencies:
  - `register_types.*.fields[].enum_ref` must match keys under `enums`.
  - `register_mappings[].type_ref` must match keys under `register_types`.
- Practical dependency: downstream Mesa AMD tooling/drivers rely on this JSON for register definitions and packing/unpacking logic.

### Integration role
- Serves as a source-of-truth layer between low-level hardware docs and driver codegen/runtime setup.
- Centralizes per-register semantics so multiple components can share consistent encodings (draw/dispatch setup, cache flush control, perf/debug tooling, tiling/format programming).

### Risks / gotchas
- This is only chunk 1/2; analysis is partial.
- Many registers lack `type_ref` in mappings (opaque/raw unless handled elsewhere).
- Multiple aliased/overlapping field names appear on same bits (likely hw-generation aliases); naive codegen may treat them as conflicts.
- Numerous `RESERVED_*` enum entries: accidental use can produce undefined behavior.
- Address interpretation risk: `map.at` values are MM register offsets, not obviously raw byte addresses without consumer convention.

### Study notes
- Best reading order:
  1. `enums` (domain vocabulary),
  2. `register_types` (bit semantics),
  3. `register_mappings` (where each type lands).
- Focus first on high-impact groups for runtime behavior:
  - `CP_*` (synchronization/coherency/perf control),
  - `SPI_SHADER_*` + `COMPUTE_*` (program/resource setup),
  - `DB_*`/`CB_*` + `GB_*` (render target/depth/tiling correctness).
- When implementing tooling, add validation for unresolved `enum_ref`/`type_ref`, duplicate-bit aliases, and reserved-value usage.

### Chunk 2: `chunk-6f8cf5c57d7a-00002-of-00002`

## `sources/graphics/mesa/src/amd/registers/gfx6.json` (chunk `00002/00002`)

**Purpose**
- Defines GFX6 register bitfield schemas for late-file blocks, mainly `SQ_*` (shader core/control/debug) and `VGT_*` (vertex/geometry/tessellation pipeline).
- Encodes field names, bit ranges, and enum bindings (`enum_ref`) used to pack/unpack register values consistently.

**Important symbols/configuration**
- Texture/image resources and samplers: `SQ_IMG_RSRC_WORD1..6`, `SQ_IMG_SAMP_WORD0..3` with format/filter/clamp/LOD/tile/type controls.
- Shader tracing/debug/perf: `SQ_THREAD_TRACE_*`, `SQ_WAVE_*`, `SQ_PERFCOUNTER*`, `SQ_IND_INDEX`, `SQ_INTERRUPT_WORD_AUTO`.
- Pipeline + geometry/tessellation setup: `VGT_DRAW_INITIATOR`, `VGT_DMA_INDEX_TYPE`, `VGT_GS_MODE`, `VGT_SHADER_STAGES_EN`, `VGT_TF_PARAM`, `VGT_STRMOUT_*`.
- Resource sizing/depth controls: FIFO/ring/dealloc/reuse registers (`SQ_FIFO_SIZES`, `VGT_FIFO_DEPTHS`, `VGT_TF_RING_SIZE`, `VGT_VERTEX_REUSE_BLOCK_CNTL`).

**Dependencies**
- Heavy dependency on in-file enum definitions via `enum_ref` (examples: `IMG_DATA_FORMAT`, `SQ_TEX_*`, `VGT_*` enums).
- Also depends on downstream consumers that interpret this JSON schema (register helpers/codegen/pack-unpack logic), not shown in this chunk.

**Integration role**
- Serves as a hardware contract layer: higher-level driver code can refer to symbolic fields instead of hardcoded masks/shifts.
- Critical for correct programming of texture sampling, shader execution state, perf counters, thread trace, and geometry/tessellation command setup.

**Risks / data-quality flags**
- Duplicate field entry detected: `SQ_THREAD_TRACE_MASK` contains `RANDOM_SEED` twice on bits `[16,31]`.
- Apparently misspelled field: `SQ_IMG_RSRC_WORD6` has `UNUNSED` (likely `UNUSED`).
- Many reserved/deprecated/legacy flags exist (`RESERVED_*`, `DEPRECATED`, `SPRITE_EN_R6XX`), which can be easy to misuse if callers do not gate by ASIC/feature support.
- Overlapping semantic names across words (for example repeated `MTYPE` labels in different words) require context-specific handling to avoid mistaken mapping.

**Study notes**
- Read in clusters rather than alphabetically:
  1. `SQ_IMG_RSRC_*` + `SQ_IMG_SAMP_*` for texture path.
  2. `SQ_THREAD_TRACE_*` + `SQ_WAVE_*` for debug/trace observability.
  3. `VGT_*` for draw initiation, GS/HS/LS staging, tessellation, and streamout.
- Validate suspicious entries (`RANDOM_SEED` duplicate, `UNUNSED`) against authoritative register headers before generating code or docs.
