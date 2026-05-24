## CHUNK Research Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00009-of-00011)

### Purpose
This chunk defines many **MTLGT3 OA metric sets** (`<set name="Ext...">`) for Intel GPU performance profiling. Each set combines:
- high-level counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`),
- domain-specific counters (RT traversal/cache, pixel depth paths, SLM conflicts, L3/ICache/AMFS/XVE traffic),
- hardware programming blocks (`register_config type="NOA"` and `type="OA"`).

### Important symbols and configuration
- Repeated baseline counters:
  - `GpuTime` from `GPU_TIME` + `$GpuTimestampFrequency`.
  - `GpuCoreClocks` from `GPU_CLOCK`.
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`.
- Heavy use of **availability guards**:
  - `$GtSlice0XeCore*`, `$GtSlice1XeCore*`, `$GtSlice0`, `$GtSlice1`, `$SliceMask ...`.
- Equation DSL primitives seen: `READ`, `UADD`, `UMUL`, `UDIV`, `AND`, `<<`.
- Register programming pattern:
  - `0x00000D04` initialization (`0x00000200`) appears consistently.
  - `0x00009884` acts like selector/page control.
  - `0x00009888` carries long NOA command/value streams.
  - OA control/mux registers around `0x0000D900..0x0000D97C` (+ occasional `0xD90C`, `0xD908`).

### Metric families present in this chunk
- **RT metrics**:
  - internal node ray count (`Ext204`, `Ext206`),
  - instance node ray count (`Ext205`, `Ext207`),
  - quad leaf/procedural node ray count (`Ext212`–`Ext215`),
  - BVH cache miss (RayQuery-only) (`Ext220`).
- **Raster/pixel depth path metrics**:
  - post-rasterizer lit 2x2 early-depth (`Ext225`, `Ext226`),
  - post-rasterizer lit 2x2 late-depth (`Ext227`, `Ext228`).
- **Memory/locality/conflict metrics**:
  - SLM bank conflicts (`Ext229`–`Ext232`),
  - L3 misses per bank (`Ext236`),
  - AMFS L3 writes + XVE dataport fence messages (`Ext237`),
  - GPU memory L3 reads (SQIDI0/1) (`Ext239`, `Ext240`).
- **Instruction cache metrics**:
  - ICache hit/miss bank0 (`Ext500`), bank1 (`Ext501`), bank2 (`Ext502`, partial).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA infrastructure that parses this XML and emits metric set definitions for runtime OA programming.
- `hw_config_guid` per set is key for MDAPI/tooling compatibility.
- Intended consumers include profiling paths for `VK OGL OCL IO` (from `mdapi_supported_apis`).

### Risks and fragility
- Very high **copy/paste sensitivity**: many near-identical sets differ by tiny constants (example patterns like `...0E35` vs `...0E37`, altered OA masks).
- **Core/slice remapping complexity**: some sets switch `B` vs `C` channels and reverse lane ordering between slices.
- **Magic constants** dominate NOA/OA config; semantic intent is not self-describing.
- Chunk is partial (starts/ends mid-stream), so full set validity and surrounding context are not verifiable from this view alone.

### Study notes
- Build a diff matrix by set ID (`Ext204...Ext502`) to isolate only changing fields (counter equations, availability, NOA words, OA masks).
- Treat NOA streams as structured packets grouped by `0x00009884` mode changes; this helps avoid misreading long hex runs.
- Validate per-slice/per-core symmetry explicitly; several sets intentionally mirror with reordered channels.
