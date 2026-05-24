# Research: sources/graphics/mesa/src/intel/perf/oa-hsw.xml

Source group: `group-021544-0ced8baed320`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/perf/oa-hsw.xml`

**Purpose**
- Defines Intel Haswell (`chipset="HSW"`) OA metric sets and counter formulas for GPU performance collection.
- Encodes both user-facing metrics (time, busy %, shader activity, memory traffic, cache stats) and low-level register programming needed to collect them.

**Important symbols and configuration**
- Top-level metric sets: `RenderBasic`, `ComputeBasic`, `ComputeExtended`, `MemoryReads`, `MemoryWrites`, `SamplerBalance` (each with its own `hw_config_guid`).
- Counter schema is consistent: `name`, `symbol_name`, `underscore_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, plus MDAPI metadata (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`).
- Equation DSL uses stack-like ops (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FMUL`, `FMAX`) and derived variables (for example `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$EuSlicesTotalCount`).
- Availability gating appears in expressions like `$SubsliceMask ... AND` and `true $QueryMode &&`.
- Each set includes hardware programming blocks:
  - `register_config type="NOA"` for mux/select configuration.
  - `register_config type="OA"` for OA trigger/report/CEC register setup.

**Dependencies**
- Depends on Haswell OA/NOA register interface and OA report layout assumptions.
- Depends on runtime-provided platform/query variables (`$GpuTimestampFrequency`, masks, EU/slice counts, query mode).
- Depends on MDAPI/OpenGL/OpenCL support tagging for API exposure filtering.

**Integration role**
- Acts as declarative source for Intel perf metric collection in Mesa’s Intel perf pipeline.
- Bridges raw OA counter slots (`A/B/C`, `PERFCNT`) to stable, named metrics grouped by workload focus (render, compute, memory, sampler behavior).
- Enables both high-level “overview” counters and specialized diagnostic sets without changing collector code logic.

**Risks / caveats**
- Hardware-specific fragility: register values and slot mappings are tightly tied to HSW; misuse on other gens yields invalid data.
- Formula safety: per-thread/per-ratio metrics can hit divide-by-zero conditions when thread counts or denominators are zero.
- Semantic drift risk: long arithmetic chains (especially shader duration formulas) are hard to validate and easy to regress if one source counter meaning changes.
- API gating inconsistencies can confuse consumers (similar counters exposed under different `mdapi_supported_apis` across sets).
- Availability-guarded counters may silently disappear depending on subslice mask/query mode.

**Study notes**
- Read this file as a mapping layer: `raw OA slots -> equation -> named metric -> MDAPI/UI grouping`.
- Start by comparing repeated baseline counters (`GpuTime`, `GpuCoreClocks`, `GpuBusy`, `EuActive/Stall`) across sets, then inspect set-specific additions.
- Treat `register_config` as part of metric correctness, not just setup boilerplate; equations are only valid with matching mux programming.
- For validation, prioritize cross-checking units and denominator relationships (percent/duration vs throughput/event) in derived counters.

