## `sources/graphics/mesa/src/intel/perf/oa-glk.xml` (chunk `...00002-of-00002`)

### Purpose
This chunk defines multiple **GLK (Gemini Lake) OA metric sets** used for Intel GPU performance collection.  
It maps human-facing counters to low-level OA/NOA/FLEX register programming and counter equations for MDAPI-style consumers.

### Key symbols and configuration
- Repeated per-set metadata:
  - `set name`, `symbol_name`, `underscore_name`
  - `chipset="GLK"`
  - `mdapi_supported_apis` (varies by set)
  - `hw_config_guid` (unique ID per metric set config)
- Common baseline counters appear in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - Shader thread counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
  - EU utilization/stall/FPU/send metrics
  - Rasterizer/output/sampler and L3/SLM metrics
- Equation DSL is stack-based (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.) over domains like `A`, `B`, `C`, `PERFCNT`, `GPU_TIME`, `GPU_CLOCK`.
- Availability gating uses topology/runtime vars:
  - `$SliceMask`, `$SubsliceMask`, `$QueryMode`
- Hardware programming blocks:
  - `register_config type="NOA"` (heavy use of `0x00009888` mux writes)
  - `register_config type="OA"` (OA counter routing/selectors)
  - `register_config type="FLEX"` (flex EU/perf select lines)

### Metric sets visible in this chunk
- `L3_1`: L3 bank active/stall + GT request queue pressure.
- `RasterizerAndPixelBackend`: Rasterizer/post-EarlyZ/PS-output readiness signals.
- `Sampler`: Subslice sampler input/output readiness plus common pipeline counters.
- `TDL_1`, `TDL_2`: Thread-dispatch focused readiness metrics (PS/non-PS and per-port header readiness).
- `ComputeExtra` (`Compute Metrics Extra set`): adjusted FPU1 activity including extended math; distinct FLEX config from most sets.
- `TestOa` (`MDAPI testing set`): synthetic test counters (`Counter0..8`) for validation.
- `PMA_Stall`: stencil-cache/PMA stall percentage (`StcPMAStall`) with slice availability check.

### Dependencies and integration role
- Depends on Intel OA hardware semantics (counter slots A/B/C, mux programming, slice/subslice topology).
- Consumed by Mesa Intel perf infrastructure/MDAPI mapping path to expose stable metric names and equations to tooling.
- `hw_config_guid` likely serves as compatibility key between producer/consumer metric definitions.

### Risks and caveats
- **Register fragility**: wrong NOA/OA mux values can silently produce invalid counters.
- **Topology assumptions**: metrics gated by `$SliceMask`/`$SubsliceMask` may be absent or misleading on different fused configs.
- **Comparability risk**: same counter names recur across sets, but OA routing differs by set; cross-set comparisons are unsafe unless normalized.
- **Equation sensitivity**: many percentage metrics divide by `$GpuCoreClocks`; very small sampling windows can amplify noise.
- **Chunk boundary limitation**: this starts/ends mid-file context; global file-level invariants are not fully visible here.

### Study notes
- Treat each `<set>` as a self-contained profiling recipe: semantic counters + exact register program.
- Start analysis from `hw_config_guid`, then inspect:
  1. set-specific counters beyond the common baseline,
  2. `availability` predicates,
  3. OA/NOA programming deltas versus neighboring sets.
- `TestOa` is a useful anchor for validating parser/equation correctness before trusting complex production sets.
