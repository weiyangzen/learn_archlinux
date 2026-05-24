## Chunk Notes: [sources/graphics/mesa/src/intel/perf/oa-bxt.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-bxt.xml)

### Purpose
This chunk defines a large portion of **BXT (Broxton) OA metric sets** used by Intel performance queries in Mesa/MDAPI-style tooling. It maps human-readable counters to OA accumulator slots (`A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`) plus the register programming needed to collect them (`NOA`, `OA`, `FLEX` configs).

### Important symbols and configuration
- Metric sets present in this chunk include: `L3_1`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `GpuBusyness`, `TestOa`, `PMA_Stall`, `AsyncCompute`.
- Common baseline counters are repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`, shader thread counts, EU activity/stall, raster/sampler/L3 traffic.
- Equations use the OA DSL operators: `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `UADD`, etc., with platform variables like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`, `$SkuRevisionId`.
- Conditional availability is heavily used:
  - Revision split for `L3_1` NOA config (`$SkuRevisionId 0x03 UGTE` vs `ULT`).
  - Slice/subslice gated counters (`$SliceMask ... AND`, `$SubsliceMask ... AND`).
  - Query-mode-only counters (`true $QueryMode &&`) for `GTRequestQueueFull`.
- Register programming patterns:
  - Large NOA mux streams written via `address="0x00009888"`.
  - OA control/select masks on `0x00002710`-`0x000027AC`.
  - FLEX EU mux setup commonly at `0x0000E458`-`0x0000E65C` (with set-specific variants, especially `ComputeExtra`/`AsyncCompute`).

### Dependencies and integration role
- Depends on Intel OA hardware counter semantics for `BXT`.
- Depends on Mesa’s intel-perf metric parser/generator to ingest XML and build runtime query definitions.
- Exposes MDAPI metadata (`mdapi_supported_apis`, groups, usage tiers, GUIDs), so external profilers and internal query APIs can select/label metric sets consistently.

### Risks and gotchas
- High duplication across sets increases drift risk (same logical counter can diverge in formula/config between sets).
- Revision-specific NOA blocks (`UGTE` vs `ULT`) are easy to mis-edit and can silently break only certain SKUs.
- Many percentage counters divide by `$GpuCoreClocks`; short/idle captures can make interpretation noisy.
- `availability` predicates are critical; ignoring them can expose invalid counters on unsupported slice/subslice layouts.
- Complex multiplexed NOA sequences are opaque; a single wrong value can invalidate multiple counters.

### Study notes
- Treat each set as a **domain profile**:
  - `L3_1`: L3 banks/GT request pressure.
  - `RasterizerAndPixelBackend`: post-raster/OM pipeline readiness.
  - `Sampler`: sampler input/output readiness by subslice.
  - `TDL_1`/`TDL_2`: thread-dispatcher readiness and port-level signals.
  - `ComputeExtra`/`AsyncCompute`: EU pipe occupancy and compute-oriented utilization.
  - `GpuBusyness`: ring-level busy (Render/VDBOX/VEBOX/Blitter/AnyRing).
  - `TestOa`: validation/test counters.
  - `PMA_Stall`: stencil/PMA stall characterization.
- For analysis correctness, always pair equation interpretation with that set’s exact `NOA/OA/FLEX` block, not just counter names.
