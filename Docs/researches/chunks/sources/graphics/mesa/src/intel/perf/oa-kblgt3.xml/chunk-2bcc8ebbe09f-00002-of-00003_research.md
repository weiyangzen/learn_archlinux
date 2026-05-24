## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk `00002/00003`)

**Scope observed**  
This chunk is the middle of the KBLGT3 OA metric catalog. It begins mid-`register_config` and then covers full metric-set blocks for:
`L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, and the start of `PMA_Stall`.

**Purpose**  
Defines hardware performance metric sets for Intel Kaby Lake GT3, including:
- Counter metadata (name, units, semantic type, API availability).
- Counter equations (derived metrics and normalization).
- OA/NOA/FLEX register programming needed to route hardware signals into OA query reports.

**Important symbols and configuration patterns**  
- Set identity fields: `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Repeated baseline counters across most sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often shader-thread and EU utilization counters.
- Equation DSL primitives: `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMUL`, `UADD`; sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
- Runtime variables used for normalization/availability: `$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, `$EuSlicesTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Gating logic: `availability="$SliceMask ..."` / `"$SubsliceMask ..."` / `true $QueryMode &&`.
- Register programming structure:
  - `NOA` writes heavily through `0x00009888` plus setup regs like `0x00009840`, `0x000091BC`.
  - `OA` mux/mask regs around `0x00002710`..`0x000027AC`.
  - `FLEX` regs typically `0x0000E458`..`0x0000E65C` (sometimes smaller subsets).

**Set-specific integration role (high level)**  
- `L3_1/2/3`: L3-bank-focused diagnostics (bank-specific active/stalled counters per slice).
- `RasterizerAndPixelBackend`: rasterizer and post-PS backend readiness/flow signals.
- `Sampler`: per-subslice sampler input/output availability.
- `TDL_1/TDL_2`: thread-dispatch pipeline readiness/port-level visibility.
- `ComputeExtra`: adjusted compute FPU activity (`Fpu1ActiveAdjusted`) with extended-math contribution.
- `VMEPipe`: media/VME activity (`VMEBusy`) for MEDIA workloads.
- `GpuBusyness`: per-engine ring busy breakdown (Render/Vdbox/Vebox/Blitter/AnyRingBusy).
- `TestOa`: MDAPI validation set with synthetic/reference counters.
- `PMA_Stall`: starts here; detailed counters continue in next chunk.

**Dependencies**  
- Depends on Intel OA query infrastructure in Mesa/MDAPI-compatible tooling to parse equations and program registers.
- Depends on KBLGT3 hardware signal map; equations assume specific A/B/C counter slot wiring set by accompanying register configs.
- API tags (`VK`, `OGL`, `OCL`, `MEDIA`, `IO`, `BB`) influence exposure/consumption in upper layers.

**Risks and caveats**  
- Very high fragility: small hex/register changes can silently remap signals or invalidate equations.
- Heavy duplication across sets increases drift risk when updating shared baseline counters.
- Availability masks can cause “missing” counters on different slice/subslice topologies.
- `QueryMode`-gated counters (e.g., `GTRequestQueueFull`) may be unavailable depending on query path.
- As this is a partial chunk, opening/closing context for first/last sets is incomplete here.

**Study notes**  
- Best reading strategy: treat each `<set>` as `(common baseline) + (domain-specific signals) + (NOA/OA/FLEX routing)`.
- Compare `OA` register masks across sets to understand which counter lanes are enabled per workload focus.
- Track how `B`/`C` lanes are reused for different domains; semantic meaning comes from the set-specific NOA programming, not lane index alone.
