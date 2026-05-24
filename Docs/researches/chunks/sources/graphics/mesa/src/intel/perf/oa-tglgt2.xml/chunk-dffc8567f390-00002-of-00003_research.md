## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `dffc8567f390-00002-of-00003`)

### Purpose
This chunk defines multiple **OA metric sets** for Intel **Tiger Lake GT2** (`chipset="TGLGT2"`), including `Sampler_2`, `TDL_1..3`, `GpuBusyness`, and `EuActivity1..8`.  
Each `<set>` packages:
- user-visible counters (names, equations, units, API tags),
- hardware programming sequences (`register_config` blocks),
- a GUID (`hw_config_guid`) used to identify the metric set in tooling/MDAPI flows.

### Important symbols and configuration
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
  - EU utilization family (`EuActive`, `EuStall`, `EuThreadOccupancy`)
- Equation DSL uses sources like `A/B/C`, `GPU_TIME`, `GPU_CLOCK`, and ops (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.).
- Availability gating uses bitmasks, e.g. `availability="$DualSubsliceMask ... AND"` for dual-subslice-local counters.
- `register_config` types:
  - `NOA`: long mux/programming streams selecting internal signals,
  - `OA`: counter routing/mask layout,
  - `FLEX`: additional programmable counter selectors.
- `GpuBusyness` adds engine-level busy counters (`RenderBusy`, `ComputeBusy`, `BlitterBusy`, `VeboxBusy`, `Vdbox0/1Busy`, `AnyEngineBusy`).
- `EuActivity*` sets specialize pipeline-level attribution (FPU/EM/Send, stage-specific variants) while reusing common base counters.

### Dependencies
- Depends on Mesa’s Intel OA metric parser/generator and runtime OA query infrastructure.
- Depends on platform constants/macros resolved elsewhere (`$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$DualSubsliceMask`, `$GpuMaxFrequency`).
- Coupled to Intel MDAPI naming/grouping metadata (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`).

### Integration role
- This file is declarative source-of-truth for TGLGT2 perf metric definitions.
- Driver/runtime selects a set by symbol/GUID, programs the listed NOA/OA/FLEX registers, samples OA reports, then computes final metrics via these equations.
- Multiple near-duplicate sets exist to expose different diagnostic views without changing consumer-side formula engine behavior.

### Risks / gotchas
- Very high fragility: wrong register sequence/order can silently invalidate many counters.
- Cross-set copy/paste drift risk (same base counters repeated in many sets).
- Semantic mismatch risk: some descriptions mention “render command streamer” for non-render engines; consumers must trust symbol/equation, not only prose.
- Availability masks must match actual fuse/topology; otherwise per-dualsubslice metrics can read as misleading zeros.
- This chunk ends mid-XML (partial file view), so final set completeness/closing tags are not verifiable here.

### Study notes
- Treat each set as: **(signal programming) + (equation map) + (metadata exposure)**.
- For validation, compare:
  1. `NOA/OA/FLEX` diffs between sibling sets (`EuActivity1..8`, `TDL_1..3`),
  2. equation source slots (`A/B/C index`) against intended metric names,
  3. API exposure differences (`mdapi_supported_apis`) for tooling behavior.
