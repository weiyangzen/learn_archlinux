## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk 1/12, bytes 0–262144)

### Purpose
Defines Intel ARLGT2 OA performance metric sets for Mesa/MDAPI-style GPU profiling.  
This chunk is mostly metric-set declarations plus low-level register programming (`NOA`, `OA`, `FLEX`) that binds symbolic counters to hardware signals.

### Important symbols/configuration
- Top-level: `<metrics version="1729001597">`.
- Per-set identity fields:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `symbol_name`, `underscore_name`, `hw_config_guid`
  - `mdapi_supported_apis` varies by set (`VK OGL OCL IO` or subset).
- Counter model:
  - Core timing counters repeated in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Equation VM uses tokens like `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB` with sources `A/B/C` and vars like `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineThreadsCount`.
  - `availability` gates (example: `$GtSlice*`, `$XeCoreMask`, `$SliceMask ...`) conditionally expose counters by topology.
- Major set families visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `XveActivity`, `GpuBusyness`
  - `HDCAndSF1`, `HDCAndSF2`
  - `L3`
  - `RasterizerAndPixelBackend1`, `RasterizerAndPixelBackend2`
  - `RenderPipeProfile1`, `RenderPipeProfile2`
  - `Sampler` (slice-focused), `TDL1`, `TDL2`, partial `TDL3` (chunk ends mid-set)

### Dependencies
- Hardware-specific OA/NOA/FLEX register interfaces (explicit addresses like `0x00009888`, `0x0000D9xx`, `0x0000E4xx`).
- Mesa Intel perf metric parser/generator and OA query runtime.
- MDAPI metadata consumers (grouping, usage tiers, API tags, unit semantics).

### Integration role
This XML is a declarative source-of-truth for ARLGT2 profiling presets.  
Mesa consumes it to program OA muxes and expose named counters/sets to profiling tools, enabling workload views (render, compute, sampler, L3, pipeline bottlenecks, thread-dispatch readiness).

### Risks / gotchas
- High fragility: equations and register mux programming must stay aligned; small edits can silently corrupt metric meaning.
- Cross-set duplication can drift (`GpuBusy`, shader-thread counters, etc.).
- `availability` masks are topology-dependent; wrong masks cause missing or invalid counters on some SKUs.
- Mixed API support per set may confuse tooling expectations.
- Chunk is incomplete (ends during `TDL3`), so full-set consistency cannot be validated from this excerpt alone.

### Study notes
- Read sets as “profiling lenses” over same OA buffer format.
- Track three layers together: counter equation, availability gate, register config.
- For validation, compare repeated canonical counters (`GpuTime`, `GpuCoreClocks`, `GpuBusy`) across sets, then inspect what each set uniquely muxes.
