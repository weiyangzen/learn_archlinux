## Chunk Notes: [sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml)

### Purpose
This chunk defines the tail of one metric set and a full `AsyncCompute` OA metric set for `SKLGT3` (Intel Skylake GT3), including counter formulas and hardware register programming (`OA`, `NOA`, `FLEX`) needed to collect those counters.

### Important Symbols / Configuration
- Set metadata:
  - `set name="AsyncCompute"`, `chipset="SKLGT3"`, `symbol_name="AsyncCompute"`, `underscore_name="async_compute"`.
  - `hw_config_guid="9d8e6b6c-c6ec-4591-99b5-7d9983e10d64"`.
  - `mdapi_supported_apis="VK OGL OGL4 OCL MEDIA IO BB"`.
- Counter expression model is stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMUL`).
- Core counters and bases:
  - Time/clock base: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader thread dispatch counts: `Vs/Hs/Ds/Gs/Ps/CsThreads` from `A`-array slots.
  - EU pipeline/activity: `Fpu0Active`, `Fpu1Active`, per-stage variants, `EuThreadOccupancy`, `EuActive`, `EuStall`.
- Key normalization variables:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuCoreClocks`.
- Tail of prior set shows `availability="$SliceMask 1 AND"` and extensive `NOA` + `OA` register sequence before `AsyncCompute`.

### Dependencies
- Depends on OA report field layout (`A n READ`, `B n READ`, `GPU_TIME`, `GPU_CLOCK`) being consistent with programmed registers.
- Depends on platform constants/macros (`$GpuTimestampFrequency`, EU counts, etc.) provided by Mesa Intel perf infrastructure.
- Depends on MDAPI metadata consumers (grouping, usage flags, API filtering).

### Integration Role
- Acts as declarative source for generated/runtime Intel perf query definitions for SKLGT3.
- Bridges raw OA/NOA/FLEX hardware counters to higher-level metrics exposed to tools/profilers.
- `mdapi_group`, `mdapi_usage_flags`, and `mdapi_hw_unit_type` classify counters for UI/reporting pipelines.

### Risks
- Register misprogramming risk: incorrect `OA/FLEX/NOA` values can silently corrupt all derived metrics.
- Formula fragility: divisions by dynamic terms (`$GpuCoreClocks`, EU counts) can produce invalid/unstable values if sampling windows are tiny or zero-like.
- Semantic mismatch risk: names like “Active/Stall/Occupancy” rely on hardware-specific meanings of `A` slots; wrong slot mapping yields plausible but wrong telemetry.
- Availability/feature gating appears in adjacent set (`$SliceMask`); incomplete gating in this set could expose unsupported counters on variant configs.

### Study Notes
- Verify how `A` index assignments are tied to `OA` register config for this set (slot-to-metric mapping path in generator/runtime).
- Compare this `AsyncCompute` set’s lighter OA+FLEX programming with the preceding NOA-heavy set to understand when each config style is required.
- Trace how `mdapi_usage_flags` tiers are consumed by downstream tooling to prioritize which counters appear by default.
