## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (bytes 0–262144)

### Purpose
This chunk defines Intel **KBLGT2** OA performance metric sets for Mesa’s Intel perf stack. It describes:
- Metric-set metadata (`name`, `symbol_name`, `chipset`, `hw_config_guid`, supported APIs).
- Counters with human labels, units, equations, and grouping.
- Low-level register programming blocks (`NOA`, `OA`, `FLEX`) required to collect each set.

### Important Symbols and Configuration
- Root: `<metrics version="1619078710">`.
- Repeated `<set ...>` blocks, including in this chunk:
  - `RenderBasic`
  - `ComputeBasic`
  - `RenderPipeProfile`
  - `MemoryReads`
  - `MemoryWrites`
  - `ComputeExtended`
  - `ComputeL3Cache`
  - `HDCAndSF` (chunk ends mid-set/register list)
- Counter schema fields: `symbol_name`, `underscore_name`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, watermarks.
- Equation DSL is postfix/stack-style (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `FMAX`, etc.).
- Hardware source groups appear as `A/B/C` counter blocks plus `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`.
- Common normalization variables: `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$EuSubslicesTotalCount`, `$SubsliceMask`, `$SliceMask`.

### Dependencies
- Depends on Intel OA hardware counter semantics and register interfaces (`NOA/OA/FLEX`).
- Depends on Mesa/Intel perf parser and evaluator for the equation language and variable substitution.
- Depends on API filtering logic via `mdapi_supported_apis` and visibility logic via `availability`.

### Integration Role
- Acts as a declarative hardware profile for KBLGT2 used by Intel perf query infrastructure.
- Bridges raw OA register/counter streams to higher-level metrics (EU activity, bottlenecks, L3/GTI traffic, sampler behavior, shader memory patterns).
- Enables multiple analysis profiles (basic render/compute, pipeline bottlenecks, memory read/write distributions, extended compute/L3 diagnostics).

### Risks and Caveats
- Highly hardware-specific: wrong chipset or mismatched register programming invalidates metrics.
- Equation safety: division operations can be sensitive to zero/near-zero denominators during short or idle captures.
- Availability masking (`$SubsliceMask`, `$SliceMask`) must be honored; otherwise per-subslice metrics can be misread.
- Cross-set name reuse (`GpuTime`, `GpuBusy`, etc.) is expected but requires proper set scoping in consumers.
- This is a **partial file view**; the last set (`HDCAndSF`) is truncated in this chunk, so full register/counter completeness cannot be confirmed here.

### Study Notes
- Read each set as: `register programming` + `raw counter mapping` + `derived formulas`.
- For triage, start with Tier1/Tier2 counters (`GpuBusy`, `EuActive`, GTI/L3 throughput), then drill into Tier3/Tier4 bottleneck or per-stage counters.
- Distinguish event counters (absolute counts) vs duration percentages (normalized by `$GpuCoreClocks`).
- Memory-focused sets (`MemoryReads`, `MemoryWrites`, `ComputeL3Cache`) are useful for cache-line behavior and GTI/L3 pressure analysis.
