## `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk 1/3) — Research Notes

### Purpose
Defines Intel Kaby Lake GT3 (`chipset="KBLGT3"`) OA performance metric sets used by Mesa/Intel perf tooling. This chunk contains multiple metric-set definitions (render, compute, memory-distribution, L3-focused, and HDC/SF diagnostics), each with counters plus hardware register programming blocks.

### Important symbols/configuration
- Top-level structure: `<metrics>` → repeated `<set>` blocks.
- Each set includes:
  - Identity: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`.
  - API exposure: `mdapi_supported_apis` (e.g., `VK`, `OGL`, `OCL`, `IO`, `BB`).
  - Counters: `<counter ... equation="...">` with typed semantics (`duration`, `event`, `throughput`, `ratio`).
  - Register programming: `<register_config type="NOA|OA|FLEX">`.
- Frequently reused baseline counters:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, `EuActive`, `EuStall`.
- Key sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - Start of `HDCAndSF` (truncated in this chunk)

### Dependencies
- Depends on Intel OA/NOA/FLEX counter infrastructure and register layouts (addresses like `0x00009888`, `0x000027xx`, `0x0000Exxx`).
- Depends on runtime/external variables in equations:
  - `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuMaxFrequency`
  - `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$EuSubslicesTotalCount`, `$SubsliceMask`, `$SliceMask`, `$QueryMode`.
- Depends on MDAPI-style consumer expectations (`mdapi_group`, `mdapi_usage_flags`, API filtering).

### Integration role
- Acts as declarative metric database for Intel perf query pipelines in Mesa.
- Connects low-level hardware counter mux programming (`register_config`) to high-level named metrics exposed to tools/profilers.
- Enables workload-specific profiling presets: basic overview, pipeline bottlenecks, memory read/write distribution, compute/L3 deep dives.

### Risks / maintenance concerns
- High fragility: manual register/equation edits can silently skew metric correctness.
- Cross-set duplication is heavy (baseline counters repeated), increasing drift risk.
- Availability masks (`$SubsliceMask`, `$SliceMask`) can cause partial/conditional metric validity.
- Ratio/FDIV metrics can become unstable if denominators are zero in edge captures.
- API support tags vary per set/counter; mismatches can create inconsistent tool behavior.
- This chunk is incomplete (file and final `HDCAndSF` set continue in later chunks), so full set coverage cannot be validated yet.

### Study notes
- Equation DSL patterns:
  - Raw reads: `A/B/C/PERFCNT ... READ`
  - Arithmetic: `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FMAX`, `UMIN`.
- Bottleneck metrics in `RenderPipeProfile` include tuned low/high watermarks; useful for heuristic diagnostics.
- `MemoryReads`/`MemoryWrites` sets provide GTI source breakdown by pipeline/cache component.
- `ComputeExtended`/`ComputeL3Cache` add instruction-class and bank-level L3 counters beyond basic compute metrics.
- For full understanding, correlate this XML with the code that parses equations and applies OA/NOA/FLEX configs in the Intel perf subsystem.
