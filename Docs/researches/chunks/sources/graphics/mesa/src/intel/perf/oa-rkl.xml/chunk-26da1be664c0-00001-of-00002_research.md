## `sources/graphics/mesa/src/intel/perf/oa-rkl.xml` (CHUNK: bytes 0–262144, partial)

### Purpose
This XML defines Intel RKL (Rocket Lake) OA metric sets for Mesa/Intel perf tooling. Each `<set>` bundles:
- Logical counters (`<counter>`) with formulas.
- Hardware programming blobs (`<register_config type="NOA|OA|FLEX">`) needed to collect those counters.
- MDAPI metadata (`mdapi_*`, `hw_config_guid`) for external profiling consumers.

### Important symbols/configuration in this chunk
- Root metadata: `metrics version="1619078711"`.
- Repeated set-level identity fields: `name`, `symbol_name`, `underscore_name`, `chipset="RKL"`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter equation DSL uses tokens like `A/B/C <idx> READ`, `GPU_TIME`, `GPU_CLOCK`, arithmetic ops (`UMUL`, `UDIV`, `FDIV`, `FADD`), and variable refs (`$GpuCoreClocks`, `$EuCoresTotalCount`, etc.).
- Common baseline counters across most sets:
  - Timing/frequency: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - EU utilization: `EuActive`, `EuStall`, `EuThreadOccupancy`.
  - Shader dispatch counts: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`.
- Availability gating appears frequently:
  - `$DualSubsliceMask ... AND`
  - `$SliceMask ... AND`
- Notable sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`
  - `RenderPipeProfile` (adds 3D pipeline bottleneck/stall counters)
  - `HDCAndSF` (HDC/L3 stall + strip-fan readiness focus)
  - `RasterizerAndPixelBackend`
  - `L3_1`..`L3_6` (bank-specific L3 input/output readiness slices)
  - `Sampler_1`
  - `TDL_1` (thread dispatcher readiness by dual-subslice/port)
  - Start of `GpuBusyness` set is visible but truncated.

### Dependencies
- Depends on Intel OA/NOA/FLEX hardware register interfaces and RKL-specific mux programming.
- Depends on Mesa Intel perf metric expression evaluator for equation parsing/execution.
- Depends on runtime-provided hardware constants/vars (`$GpuTimestampFrequency`, `$EuThreadsCount`, masks, counts).
- MDAPI ecosystem compatibility depends on `mdapi_*` fields and `hw_config_guid` stability.

### Integration role
- Acts as declarative source-of-truth for RKL perf metric definitions consumed by Mesa intel/perf infrastructure.
- Bridges low-level counter register programming to user-facing metrics grouped by workload focus (render, compute, sampler, L3, thread dispatcher).
- Enables tool/UI tiering via `mdapi_usage_flags` (e.g., `Tier1 Overview`, `Tier3 Indicate`, `Tier4 Correlate`).

### Risks / maintenance concerns
- High copy-paste surface across many near-duplicate sets increases drift risk (formula/index mismatch, wrong register payload reused).
- Counter-symbol naming inconsistencies can confuse users (`FS Threads Dispatched` uses symbol `PsThreads`).
- Availability-mask-gated counters can silently disappear on SKU/topology differences if masks are wrong.
- Equation correctness is fragile: wrong `A/B/C` index mapping or denominator assumptions (`$GpuCoreClocks`) can skew percentages.
- Chunk is partial; full-file validation is required before concluding set completeness or uniqueness guarantees.

### Study notes
- Treat this file as a metric-spec + hardware-mux manifest, not executable logic.
- For reverse-mapping, start from a set’s `hw_config_guid` and correlate:
  1. `counter` equations,
  2. `NOA/OA/FLEX` register configs,
  3. `mdapi_group`/usage tiers.
- Compare `RenderBasic` vs `ComputeBasic` first; they expose how the same baseline schema shifts through `C`-counter index remaps and OA config differences.
- `L3_*`, `Sampler_1`, and `TDL_1` are specialized diagnostic sets intended for deeper subsystem bottleneck analysis beyond overview metrics.
