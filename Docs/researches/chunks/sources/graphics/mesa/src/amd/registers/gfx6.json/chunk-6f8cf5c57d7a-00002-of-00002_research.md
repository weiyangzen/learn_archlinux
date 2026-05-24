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
