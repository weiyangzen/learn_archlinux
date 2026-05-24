### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (`chunk-3d2607aef87c-00002-of-00003`)

**Purpose**
This chunk defines multiple Intel KBLGT2 OA metric sets (XML) used for GPU performance queries. It describes counters, their equations, API visibility, and the low-level register programming (`NOA`/`OA`/`FLEX`) required to collect each set.

**Important symbols/configuration**
- Metric sets covered (fully or mostly): `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, `PMA_Stall`; `AsyncCompute` begins but is truncated.
- Common baseline counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`, shader thread counts (`VsThreads`/`HsThreads`/`DsThreads`/`GsThreads`/`PsThreads`/`CsThreads`), EU utilization (`EuActive`, `EuStall`, `EuFpuBothActive`).
- Equation DSL is stack-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`) using sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK` and constants/vars (`$EuCoresTotalCount`, `$GpuTimestampFrequency`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`).
- Availability gates are explicit for topology/query-mode constraints, e.g. `availability="$SliceMask 0x1 AND"` and `availability="true $QueryMode &&"`.
- Each set has per-set `hw_config_guid`, API metadata (`mdapi_supported_apis`), grouping (`mdapi_group`), and hardware unit scope (`gpu`/`slice`/`subslice`).

**Dependencies**
- Depends on Intel OA pipeline semantics and register interface: `register_config type="NOA"`, `type="OA"`, `type="FLEX"` with chipset-specific addresses (e.g., `0x00009888`, `0x00002770`, `0x0000E45C`).
- Depends on Mesa/MDAPI consumers that parse:
  - counter metadata and formulas,
  - API filters (`VK/OGL/OCL/MEDIA/IO/BB`),
  - unit/usage tiers.
- Depends on runtime hardware/topology variables (`$SliceMask`, `$SubsliceMask`, EU counts, frequency/timestamp).

**Integration role**
- Acts as declarative hardware metric inventory for KBLGT2, enabling tools/drivers to select a metric set, program OA registers, and compute derived counters.
- Provides specialized diagnostics by domain:
  - `L3_*`: bank activity/stall variations.
  - `RasterizerAndPixelBackend`: raster/PS backend readiness paths.
  - `Sampler`: subslice sampler input/output readiness.
  - `TDL_*`: thread-dispatcher readiness/port metrics.
  - `ComputeExtra`: adjusted FPU activity including ext-math.
  - `VMEPipe`: media/VME utilization.
  - `GpuBusyness`: ring-level busy breakdown.
  - `TestOa`: validation counters for MDAPI testing.
  - `PMA_Stall`: stencil/PMA stall signal.

**Risks**
- High fragility from dense magic constants in NOA/OA/FLEX programming; small hex mistakes can silently corrupt metric meaning.
- Repeated baseline counters across many sets increase drift risk if one set is updated and others are not.
- Availability expressions can misreport if topology/query-mode assumptions are wrong.
- Mixed API support flags per counter/set can create confusing visibility differences.
- Chunk starts/ends mid-file (begins inside register list, ends mid-`AsyncCompute`), so full structural validation is not possible from this chunk alone.

**Study notes**
- Read each set in this order: `counter` formulas first, then `register_config` blocks to understand how measurements are physically wired.
- Treat `A/B/C` as report slots/selectors (inferred from repeated `READ` patterns), then validate against parser code in adjacent Mesa perf/OA modules.
- Compare sibling sets (`L3_1` vs `L3_2` vs `L3_3`, `TDL_1` vs `TDL_2`) to isolate only the deltas that target specific banks/ports/subslices.
