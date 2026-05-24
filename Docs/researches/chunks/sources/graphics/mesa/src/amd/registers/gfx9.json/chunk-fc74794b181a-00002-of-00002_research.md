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
