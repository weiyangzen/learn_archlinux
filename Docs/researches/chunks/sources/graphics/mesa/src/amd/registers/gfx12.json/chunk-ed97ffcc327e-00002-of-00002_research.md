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
