### `sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml` (Chunk `00002/00003`)

**Purpose**
- Defines multiple Intel OA metric sets for `CFLGT2` (Coffee Lake GT2), including counters, equations, API exposure metadata, and low-level register programming blocks (`NOA`, `OA`, `FLEX`).
- This chunk is the middle of the file and focuses on L3, raster/pixel backend, sampler, thread dispatcher, media/VME, busyness, PMA stall, and test metrics.

**Important symbols/configuration in this chunk**
- Metric sets visible: `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, `PMA_Stall`, and start of `AsyncCompute`.
- Common baseline counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often plus pipeline thread counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`) and EU utilization counters (`EuActive`, `EuStall`, `EuFpuBothActive`).
- Equation DSL usage is central: tokens like `A/B/C/PERFCNT ... READ`, arithmetic ops (`UADD`, `UMUL`, `FDIV`, etc.), and hardware vars (`$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`).
- Register programming is explicit and hardware-specific:
  - `NOA` streams through `0x00009888` with many selector/value writes.
  - `OA` mux/select control registers around `0x00002710`..`0x000027AC`.
  - `FLEX` controls around `0x0000E458`..`0x0000E65C`.
- Availability gating appears frequently (`$SliceMask`/`$SubsliceMask` checks), indicating topology-dependent counters.

**Dependencies**
- Depends on Mesa Intel perf metric parser/codegen that interprets XML schema and equation DSL.
- Depends on MDAPI integration fields (`mdapi_supported_apis`, `mdapi_group`, usage flags, GUIDs) for external tooling/API exposure.
- Depends on runtime hardware constants/queries (`$GpuTimestampFrequency`, masks, EU counts, max frequency) provided by the driver/perf stack.

**Integration role**
- Acts as a declarative source of truth for OA query configurations and derived metrics for CFL GT2.
- Bridges low-level register mux programming and high-level metrics consumed by profiling tools across APIs (`VK`, `OGL`, `OCL`, `MEDIA`, `IO`, `BB` depending on set).
- Enables specialized analysis sets:
  - L3 bank stall/active variants (`L3_1/2/3`)
  - Rasterizer and pixel backend readiness
  - Sampler input/output readiness by subslice
  - Thread dispatcher readiness (`TDL_*`)
  - Media/VME activity
  - Ring busyness breakdown
  - PMA stall diagnostics
  - Test-only validation set (`TestOa`).

**Risks / maintenance concerns**
- Heavy duplication of baseline counters across sets increases drift risk if one formula or metadata field changes.
- Register values are opaque magic constants; accidental edits are high-risk and hard to review semantically.
- Counter meaning is tightly coupled to exact OA/NOA mux setup; mismatched edits between `counter` equations and `register_config` can silently corrupt results.
- Availability expressions can hide counters on some SKUs/topologies; easy to misinterpret missing data.
- Chunk is truncated at `AsyncCompute`, so this view is incomplete and should not be used alone for full-set validation.

**Study notes**
- Compare only the per-set delta counters first; baseline GPU/EU counters are mostly repeated boilerplate.
- For `L3_1/2/3`, key difference is which L3 bank signal gets mapped into `B/C` slots.
- In `RasterizerAndPixelBackend` and `Sampler`, `B`/`C` slots are reused for readiness signals; understanding those mappings requires reading corresponding `NOA` blocks side-by-side.
- `TestOa` is useful as a sanity/reference set for validating equation interpreter and OA wiring behavior.

