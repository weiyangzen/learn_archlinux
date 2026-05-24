## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml` (bytes 262144–524288)

### Purpose
This chunk is a chipset-specific OA metric catalog for Intel `CFLGT3` (Coffee Lake GT3).  
It defines multiple metric sets (`L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, start of `PMA_Stall`) combining:
- human-facing counter metadata
- equations for derived values
- low-level register programming blocks (`NOA`, `OA`, `FLEX`).

### Important symbols/configuration
- **Set identity/config**: `name`, `symbol_name`, `underscore_name`, `chipset="CFLGT3"`, `hw_config_guid`.
- **Counter schema**: `data_type`, `units`, `semantic_type`, `equation`, `max_equation`, `availability`, `mdapi_*`.
- **Equation VM style**: stack-like ops (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.) over sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
- **Baseline counters repeated across sets**: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, shader-thread counts, EU activity/stall, sampler/raster/output counters.
- **Specialized counters by set**:
  - `L3_*`: per-bank L3 active/stalled metrics.
  - `RasterizerAndPixelBackend`: rasterizer/PS pipeline readiness.
  - `Sampler`: per-subslice sampler input/output readiness.
  - `TDL_*`: thread dispatcher readiness (PS/non-PS, header ports).
  - `ComputeExtra`: adjusted FPU1 activity including extended math terms.
  - `VMEPipe`: media/VME busy signals.
  - `GpuBusyness`: ring-level busy% (Render/VDBOX/VEBOX/Blitter/Any).
  - `TestOa`: synthetic validation counters.
- **Register programming**:
  - Heavy use of `0x00009888` multiplexed `NOA` writes.
  - `OA` blocks define counter routing/masks (`0x00002770+` ranges vary by set).
  - `FLEX` config mostly reused, but differs in some sets (e.g., `VMEPipe`, `TestOa`).

### Dependencies
- Depends on Intel OA hardware semantics for `CFLGT3` and correct register mux programming.
- Consumed by Mesa/Intel perf metric ingestion and MDAPI-compatible tooling expecting these schema fields and GUIDs.
- Relies on runtime constants/props (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, masks, query mode).

### Integration role
This XML is a declarative bridge between hardware counters and user-visible metrics.  
At runtime, tooling selects a metric set by symbol/GUID, programs registers from `register_config`, samples OA streams, then evaluates equations to expose normalized counters in profiling APIs/tools.

### Risks and pitfalls
- **High copy-paste surface** across similar sets can introduce silent mismatches (equations vs register config).
- **Counter validity gating** via `availability` (`$SliceMask`, `$SubsliceMask`, `$QueryMode`) can be misinterpreted if caller ignores masks.
- **Normalization sensitivity**: many `%` counters divide by `$GpuCoreClocks`; low/zero-clock intervals can destabilize results.
- **Set-specific OA masks** are easy to misconfigure; incorrect bitmasks can yield nonsensical data.
- **Partial chunk**: ends mid-`PMA_Stall` counter definition, so this view is incomplete.

### Study notes
- Treat each `<set>` as an atomic profiling profile: metadata + equations + register recipe.
- Compare `L3_1`/`L3_2`/`L3_3` diffs to understand how one framework targets different banks/signals.
- Use `TestOa` as a sanity reference for equation parsing and expected scaling behavior.
- For debugging odd metrics, inspect three layers together: `availability`, equation source channels (`A/B/C/...`), and corresponding `NOA/OA` mux setup.
