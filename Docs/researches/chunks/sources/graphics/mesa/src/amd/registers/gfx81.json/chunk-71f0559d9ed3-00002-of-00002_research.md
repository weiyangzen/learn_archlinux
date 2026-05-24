### CHUNK: `sources/graphics/mesa/src/amd/registers/gfx81.json` (chunk-71f0559d9ed3-00002-of-00002)

**Purpose**
- This chunk is a machine-readable register map for AMD GFX8.1, defining register field layouts as bit ranges plus optional `enum_ref`.
- It appears to be the latter portion of the file and covers many graphics pipeline blocks (DB/PA/SPI/SQ/SX/VGT, etc.), performance counters, shader resource registers, and debug/trace controls.

**Important Symbols / Configuration**
- Schema pattern: register name → `fields` array of `{bits:[lo,hi], name, enum_ref?}`.
- Core functional groups in this chunk:
  - Depth/stencil/raster surface config: `DB_*`, `PA_SC_*`, `PA_SU_*`.
  - Tiling/addressing: `GB_ADDR_CONFIG`, `GB_TILE_MODE0`, `GB_MACROTILE_MODE0`.
  - Shader setup/resources: `SPI_SHADER_PGM_RSRC*_*`, `SPI_PS_INPUT_*`, `SPI_SHADER_*_FORMAT`.
  - Texture/image/buffer descriptors: `SQ_BUF_RSRC_WORD*`, `SQ_IMG_RSRC_WORD*`, `SQ_IMG_SAMP_WORD*`.
  - Pipeline/engine status and perf: `GRBM_STATUS*`, `*_PERFCOUNTER*`, `RLC_SPM_*`, `SQ_PERFCOUNTER_*`.
  - Wave/thread trace/debug: `SQ_THREAD_TRACE_*`, `SQ_WAVE_*`.
  - Geometry/tessellation/streamout control: `VGT_*` (GS/HS/LS/VS stage enable, tess params, primitive type, streamout).
- Frequent `enum_ref` usage (e.g., `CompareFrag`, `StencilOp`, `ArrayMode`, `FLOAT_MODE`, `EXCP_EN`, `VGT_DI_PRIM_TYPE`) indicates semantic decoding is externalized.

**Dependencies**
- Depends on enum definitions elsewhere in the same JSON (likely earlier sections) for all `enum_ref` links.
- Downstream Mesa tooling/drivers depend on these exact bitfield definitions to pack/unpack register values correctly.
- Hardware-generation coupling is strong: names/fields reflect GFX8.1-specific register ABI.

**Integration Role**
- Serves as source-of-truth metadata for AMD register programming in Mesa’s AMD stack (command stream emission, state setup, debug/perf tooling).
- Enables consistent interpretation across compiler/runtime pieces: shader resource config, raster/depth state, perf counters, and GPU trace/debug flows.

**Risks**
- Chunk begins mid-token (`MPAREFUNC0`), so local view is incomplete and should not be treated as standalone validated JSON.
- Incorrect `bits` ranges or wrong `enum_ref` mapping would cause silent misprogramming (rendering corruption, hangs, perf regressions).
- Reserved/unused bits appear widely; accidental writes to them can create generation-specific undefined behavior.
- Similar register families (`*_0`, `*_1`, stage variants) are easy to confuse during maintenance.

**Study Notes**
- Read by block, not alphabetically: DB/PA/SPI/SQ/VGT/SX/TCC to map to pipeline stages.
- Track common control themes:
  - Enable masks and stage routing (`VGT_SHADER_STAGES_EN`, `SPI_PS_INPUT_ENA`).
  - Resource sizing/limits (`LDS_SIZE`, `VGPRS/SGPRS`, wave limits).
  - Perf/trace controls (`*_PERFCOUNTER*`, `SQ_THREAD_TRACE_*`).
- When reviewing changes, verify three things per field: bit position, enum target, and stage-specific variant correctness.
