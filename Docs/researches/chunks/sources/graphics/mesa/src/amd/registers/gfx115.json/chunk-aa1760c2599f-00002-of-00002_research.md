## Chunk Notes: `sources/graphics/mesa/src/amd/registers/gfx115.json` (partial, bytes 262144–370883)

### Purpose
This chunk is a large bitfield catalog for GFX11.5 registers, encoded as JSON objects of the form:

- register name (e.g., `CP_CPC_STATUS`, `DB_DEPTH_CONTROL`)
- `fields[]` with `bits`, `name`, and optional `enum_ref`

It defines how command processor, raster/depth, shader, geometry, and performance/debug registers are packed/unpacked.

### Important symbols/configuration in this chunk
- **CP/queue + sync/control**: `CP_CPC_*`, `CP_CPF_*`, `CP_DMA_*`, `CP_EOP_DONE_*`, `CP_IB*`, `CP_ME_*`, `CP_SIG_SEM_*`
- **Depth/stencil backend (DB)**: `DB_DEPTH_CONTROL`, `DB_RENDER_CONTROL`, `DB_RENDER_OVERRIDE*`, `DB_SHADER_CONTROL`, `DB_Z_INFO`, `DB_STENCIL_*`
- **Global/busy/perf visibility**: `GRBM_STATUS*`, `GRBM_GFX_INDEX`, `GRBM_PERFCOUNTER*`, `GB_ADDR_CONFIG`
- **Primitive assembly/raster/scissor/VRS**: `PA_CL_*`, `PA_SC_*`, `PA_SU_*`
- **Shader interface/program resources**: `SPI_*` (`SPI_SHADER_PGM_RSRC1/2/3/4_*`, `SPI_PS_INPUT_*`, export formats)
- **SQ wave/thread trace/debug**: `SQ_THREAD_TRACE_*`, `SQ_WAVE_*`, `SQC_CACHES`
- **Geometry/tessellation draw control**: `VGT_*` (`VGT_DRAW_INITIATOR`, `VGT_SHADER_STAGES_EN`, `VGT_TF_PARAM`, etc.)
- **Perf/telemetry blocks**: `RLC_SPM_*`, `SDMA0_PERF*`, `TCP_PERFCOUNTER_FILTER*`, `UTCL1_PERFCOUNTER0_SELECT`

### Dependencies
- Heavy use of `enum_ref` (e.g., `CompareFrag`, `VGT_INDEX_TYPE_MODE`, `SPI_SHADER_EX_FORMAT`, `EXCP_EN`) implies dependency on enum definitions elsewhere in the same register spec.
- Consumers depend on strict bit positions and names; this is schema-like data for generated or table-driven register handling.

### Integration role
This chunk likely feeds Mesa AMD register metadata paths used by:
- packet/state programming helpers,
- register decoding/dumping tools,
- perf counter/thread trace setup,
- low-level validation/debug of command streams.

It spans most pipeline stages, so it acts as a central contract between driver logic and hardware register layout.

### Risks
- **Partial-view risk**: this is chunk 2/2; no full-file context here (e.g., surrounding metadata, full enum table).
- **Name fidelity risk**: typo-like identifiers (`VOLATLE`, `Z_PASS_ACITVE`) may be intentional; “fixing” names could break consumers.
- **Semantic coupling**: many fields are only meaningful in combination across registers (e.g., CP status/stall pairs, DB override chains, VRS combiner controls).
- **Reserved/privileged bits**: many `RESERVED`/`PRIVILEGE`/`VMID`/fault-control fields are sensitive; incorrect use can cause hangs or incorrect isolation behavior.

### Study notes
- Read by **functional blocks** (CP, DB, PA/SC/SU, SPI/SQ, VGT) instead of alphabetically.
- Track **status vs control** register pairs to understand runtime diagnostics.
- For shader resource regs (`SPI_SHADER_PGM_RSRC*`), map fields to occupancy/exception/scratch behavior.
- For perf/debug (`RLC_SPM_*`, `SQ_THREAD_TRACE_*`, `GRBM_STATUS*`), build a small cross-reference table of “enable/config/status/result” registers.
