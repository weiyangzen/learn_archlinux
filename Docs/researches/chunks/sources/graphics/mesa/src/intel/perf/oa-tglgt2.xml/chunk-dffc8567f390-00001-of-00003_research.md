## `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `00001/00003`)  

### Purpose
Defines Intel Tiger Lake GT2 (`chipset="TGLGT2"`) OA performance metric sets for Mesa’s Intel perf pipeline.  
This chunk shows multiple metric-set definitions combining:
- logical counters (human-facing names, units, equations),
- HW programming blobs (`register_config` blocks for `NOA`, `OA`, `FLEX`),
- MDAPI metadata (groups, tiers, supported APIs, GUIDs).

### Important symbols/configuration
- Root: `<metrics version="1619078711" ...>`.
- Set identity fields: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Repeated baseline counters across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - EU status: `EuActive`, `EuStall`, `EuThreadOccupancy`
  - shader thread dispatch counts (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
- Equation language is stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`) with symbolic vars like:
  - `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$SliceMask`, `$DualSubsliceMask`.
- Counter source channels are indexed banks (`A n`, `B n`, `C n`) mapped by `register_config`.
- Availability gating is common for topology-specific metrics:
  - `availability="$DualSubsliceMask ... AND"`
  - `availability="$SliceMask ... AND"`

### Sets visible in this chunk (partial file view)
- `RenderBasic`
- `ComputeBasic`
- `RenderPipeProfile`
- `HDCAndSF`
- `RasterizerAndPixelBackend`
- `L3_1` to `L3_6`
- start of `Sampler_1` (chunk ends mid-`FLEX` block)

Specialized themes:
- 3D pipeline bottlenecks/stalls (`VfBottleneck`, `VsBottleneck`, `HsStall`, etc.)
- raster/pixel backend readiness and queue pressure
- per-bank L3 input/output readiness (`L30Bank*`)
- sampler dual-subslice input availability
- GTI throughput and queue fullness.

### Dependencies
- Intel OA counter hardware for TGL GT2 register programming (explicit MMIO addresses/values).
- Mesa Intel perf metric loader/evaluator that interprets XML equations and emits counter streams.
- MDAPI conventions for grouping and tooling compatibility (usage tiers, API tags, hardware unit types).

### Integration role
Acts as a declarative hardware profile: Mesa can program OA/NOA/FLEX registers for a selected set, sample raw counters, and compute higher-level metrics used by profiling/debug tools across Vulkan/OpenGL/OpenCL/IO/MEDIA contexts.

### Risks / caveats
- High fragility: wrong register values or equation/channel mismatches silently produce bad metrics.
- Heavy duplication of baseline counters across sets raises maintenance drift risk.
- Availability masks must match real SKU topology; otherwise counters may be exposed but invalid.
- Some formulas divide by time/clock-derived values; bad sampling windows can destabilize percentages.
- This is only chunk 1/3; file completeness, closing tags, and additional sets are not visible here.

### Study notes
- Treat each set as: `metadata + derived counters + register programming recipe`.
- To understand one metric end-to-end, trace:
  1. counter equation tokens (`A/B/C index`),
  2. corresponding `NOA/OA/FLEX` programming in the same set,
  3. mask-based availability and unit/type semantics.
- For comparison work, diff repeated baseline counters first, then focus on set-specific counters/register deltas (that is where profiling intent differs).
