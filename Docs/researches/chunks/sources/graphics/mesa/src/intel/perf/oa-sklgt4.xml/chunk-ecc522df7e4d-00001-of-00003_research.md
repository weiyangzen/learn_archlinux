## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml` (bytes 0-262144)

### Purpose
This chunk defines Intel SKLGT4 OA metric sets for Mesa perf tooling. It maps human-facing counters to low-level OA/NOA/FLEX register programming plus equation formulas that derive durations, throughput, ratios, bottlenecks, and event counts.

### Key symbols and configuration
- Root schema: `<metrics version="1619078710">` with many `<set>` blocks.
- Per-set identity fields: `name`, `chipset="SKLGT4"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter model:
  - Namespaces via `symbol_name`/`underscore_name`.
  - Types: `uint64`, `float`; units: `ns`, `cycles`, `percent`, `bytes`, `messages`, etc.
  - Equations use a stack-like DSL (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `FMAX`, `UMIN`, `USUB`) over counter slots (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`) and constants/vars.
  - Derived vars include `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$SubsliceMask`, `$SliceMask`, `$QueryMode`.
- Hardware programming:
  - `register_config type="NOA"`, `OA`, `FLEX` blocks per set.
  - Large address/value tables define mux/select state for each metric set.

### Metric sets visible in this chunk
- `RenderBasic`
- `ComputeBasic`
- `RenderPipeProfile`
- `MemoryReads`
- `MemoryWrites`
- `ComputeExtended`
- `ComputeL3Cache`
- `HDCAndSF` (chunk ends mid-set; partial)

### Dependencies and integration role
- Depends on Intel OA hardware counter architecture and SKLGT4-specific register layouts.
- Depends on MDAPI-compatible metadata (`mdapi_*`) for API/tool exposure.
- Integrates as a source-of-truth metric catalog consumed by Mesa Intel perf query infrastructure (counter definitions + register programs + availability gating).

### Risks and caveats
- Chunk is incomplete; `HDCAndSF` NOA config is truncated here, so full set validation requires later chunks.
- Equation safety: many ratios/divisions can be unstable if denominator counters are zero or unavailable.
- Availability masks (`$SubsliceMask`, `$SliceMask`) must be honored; otherwise counters may be misread on different fuse configs.
- Semantics can be subtle: similarly named counters differ by scope (`gpu`, `slice`, `subslice`) and by set-specific mux programming.
- API support flags vary per counter/set; exposing unsupported counters in tooling can mislead users.

### Study notes
- Read this file as a declarative pipeline: `set identity -> counters (logical meaning) -> register_config (physical mux programming)`.
- For understanding equations, track reusable base counters first (`GpuTime`, `GpuCoreClocks`, `EuActive/Stall`, L3/GTI primitives).
- Compare repeated counters across sets to see how different NOA/OA configurations target different profiling goals (basic, pipeline bottlenecking, memory read/write distribution, compute/L3 deep-dive).
