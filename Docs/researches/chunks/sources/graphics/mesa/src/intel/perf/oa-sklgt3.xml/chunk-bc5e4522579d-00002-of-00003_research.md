## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml` (bytes 262144-524288)

### Purpose
This chunk defines multiple **SKLGT3 OA metric sets** for Intel GPU performance profiling, each with:
- Human/MDAPI metadata (`name`, `symbol_name`, `hw_config_guid`, supported APIs).
- Counter formulas (`equation`, `max_equation`, `units`, `semantic_type`).
- Hardware programming blocks (`register_config` for `NOA`, `OA`, `FLEX`).

It appears to be the core data Mesa uses to expose predefined profiling configurations.

### Important symbols/configuration in this chunk
- Repeated baseline counters across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, shader thread counts, EU activity/stall, sampler/raster/output counters, SLM/L3 counters.
- Set-specific groups in this range:
  - `L3_1`, `L3_2`, `L3_3`: per-bank L3 activity/stall focus.
  - `RasterizerAndPixelBackend`: rasterizer/PS backend readiness signals.
  - `Sampler`: per-subslice sampler input/output readiness.
  - `TDL_1`, `TDL_2`: thread-dispatcher readiness/port diagnostics.
  - `ComputeExtra`: compute-focused extra metric (`Fpu1ActiveAdjusted` includes extended math paths via multiple `C` counters).
  - `VMEPipe`: media/VME pipeline utilization.
  - `GpuBusyness`: ring-level busy breakdown (render/vdbox/vebox/blitter/any ring).
  - `TestOa`: MDAPI validation/test counters.
  - Start of `PMA_Stall` set (truncated in this chunk).
- Counter equation DSL patterns:
  - Reads from groups `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
  - Arithmetic ops like `UMUL`, `UDIV`, `FDIV`, `FADD`, `UADD`.
  - Availability gating with `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Register programming:
  - Large `NOA` sequences (`0x9888` stream + setup registers like `0x9840`/`0x91BC`).
  - `OA` mux/select programming (`0x2710`-`0x27AC` region).
  - `FLEX` setup (`0xE458`+).

### Dependencies
- Depends on Intel OA hardware counter architecture for Skylake GT3 (`chipset="SKLGT3"`).
- Depends on Mesa/Intel perf infrastructure that parses this XML and programs OA/NOA/FLEX registers.
- Cross-depends on runtime variables/constants provided by driver context (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, masks/query mode).

### Integration role
- Serves as a declarative source for building metric-query objects and hardware configs.
- Bridges low-level OA register programming and high-level tooling (Mesa perf queries/MDAPI consumers).
- `mdapi_*` fields indicate intended external profiling/tool integration and UI categorization.

### Risks / maintenance concerns
- High duplication across sets increases drift risk (same baseline counters copied many times).
- Magic register values are opaque; correctness is hard to review without hardware docs.
- Availability masks are easy to misconfigure; can expose invalid counters on unsupported slice/subslice layouts.
- Formulas frequently divide by `$GpuCoreClocks`; guard behavior for near-zero windows must be handled by runtime.
- API support flags vary per counter/set; mismatches can silently affect tool output.

### Study notes
- Compare `L3_1`/`L3_2`/`L3_3` to understand bank-selection pattern (same baseline + different bank counters/register payloads).
- Treat `TestOa` as a reference for validating equation plumbing and OA read paths.
- `GpuBusyness` is a compact example of ring-utilization metrics using `C` and `B` channels.
- `ComputeExtra`’s adjusted FPU equation is a useful example of composing base counters with auxiliary pipeline signals.
