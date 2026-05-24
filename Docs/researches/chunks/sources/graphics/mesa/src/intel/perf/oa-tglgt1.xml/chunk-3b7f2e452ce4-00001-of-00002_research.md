## `sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml` (chunk `00001/00002`)

### Purpose
Defines Intel Tiger Lake GT1 (`chipset="TGLGT1"`) OA performance metric sets for Mesa’s Intel perf pipeline. It maps raw OA/NOA/FLEX hardware counters into named, user-facing metrics (time, occupancy, bottlenecks, throughput, pipeline-stage health).

### Important symbols/configuration
- Top-level `<metrics version="1619078711">` with many `<set>` blocks, each with:
  - `name`, `symbol_name`, `underscore_name`
  - `hw_config_guid` (unique config identity)
  - `mdapi_supported_apis` (VK/OGL/OCL/IO/MEDIA subsets)
- Visible sets include:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `HDCAndSF`, `RasterizerAndPixelBackend`
  - `L3_1`..`L3_6`
  - `Sampler_1`
  - `TDL_1` (chunk ends mid-set; partial)
- Counter definitions consistently use:
  - `equation` expressions with a stack-like DSL (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`)
  - normalization by `$GpuCoreClocks`, `$GpuTimestampFrequency`, and HW constants (`$EuCoresTotalCount`, `$DualSubsliceMask`, `$SliceMask`)
  - `availability` masks for slice/dualsubslice-gated metrics
  - `mdapi_group`, `mdapi_usage_flags` tiers, semantic/unit typing
- Each set includes hardware programming blocks:
  - `<register_config type="NOA">`
  - `<register_config type="OA">`
  - `<register_config type="FLEX">`
  - dense register address/value sequences (e.g., `0x00009888`, `0x0000D9xx`, `0x0000E4/5/6/758`).

### Dependencies
- Consumed by Mesa Intel perf metric loader/parser and OA query infrastructure.
- Coupled to Intel OA hardware programming model and i915 perf stream semantics.
- Interop-oriented metadata (`mdapi_*`) indicates compatibility with external tooling conventions.

### Integration role
Acts as the chipset-specific metric catalog/config payload enabling runtime selection of metric sets and correct register programming for profiling/telemetry on TGL GT1.

### Risks
- High fragility: small register/equation errors can silently corrupt metrics.
- Repetition across sets increases drift risk (same base counters repeated with slight OA/NOA differences).
- Availability-mask misuse can expose invalid counters on unsupported slice/subslice configs.
- This chunk is incomplete (ends inside `TDL_1`), so full-file validation is still required.

### Study notes
- Treat equations as a DSL: first understand token semantics and variable namespace (`$...` symbols).
- Compare shared baseline counters across sets first, then focus on set-specific bottleneck/readiness counters.
- Verify any interpretation against parser/evaluator code and OA register programming path in Mesa before drawing conclusions.
