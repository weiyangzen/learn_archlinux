## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml` (chunk 3/3)

**Purpose**
This tail section defines a metrics set for Intel OA (observability architecture) performance monitoring on CFL GT2, focused on high-level GPU utilization and EU/shader activity. It maps raw OA accumulator slots (`A n READ`) into human-readable counters for tooling/telemetry consumers.

**Important symbols and configuration**
- Counter identity fields: `name`, `symbol_name`, `underscore_name`, `description`.
- Typing/semantics: `data_type` (`float`/`uint64`), `units` (`percent`, `threads`), `semantic_type` (`duration`, `event`).
- Equations:
  - Percent utilization pattern: `A n READ ... 100 UMUL $GpuCoreClocks FDIV` with normalization by `$EuCoresTotalCount` where needed.
  - Thread/event counters: direct `A n READ` (e.g., VS/HS/DS/GS/FS/CS threads dispatched).
- Key derived counters in this chunk:
  - Global: `GpuBusy`, `EuActive`, `EuStall`, `EuThreadOccupancy`.
  - Pipeline activity: `Fpu0Active`, `Fpu1Active` and stage-specific variants (`Vs*`, `Ps*`, `Cs*`).
- Metadata grouping/prioritization:
  - `mdapi_group` (GPU, EU Array, shader-stage groups).
  - `mdapi_usage_flags` (Tier1/Tier2/Tier3 + Overview/System/Frame/Batch/Draw).
- Register programming blocks:
  - `<register_config type="OA">` with OA register address/value pairs.
  - `<register_config type="FLEX">` with FLEX EU perf mux programming values.

**Dependencies**
- Internal variable dependencies in equations: `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`.
- Implicit dependency on Mesa Intel perf parser/codegen that interprets RPN-like equations and loads register configs.
- Downstream dependency on MDAPI-compatible tooling consuming `mdapi_*` metadata and symbols.

**Integration role**
This chunk is the hardware-binding part of the metric set: it finalizes both logical counters (naming + formulas) and low-level register mux setup needed to collect those counters on the target GPU SKU. It likely feeds generated runtime metric tables used by Intel perf query paths in Mesa.

**Risks / correctness concerns**
- Equation fragility: wrong accumulator index (`A n`) silently misattributes metrics.
- Normalization pitfalls: incorrect `$GpuCoreClocks` or EU count inputs distort percentages.
- Hardware specificity: OA/FLEX register values are platform-specific; reuse on non-CFL GT2 could yield invalid data.
- Semantic overlap/confusion: `EU Active`, `EU Stall`, occupancy, and per-pipe activity can be misread if sampling windows differ.

**Study notes**
- Trace `A n` index mapping back to register mux definitions to validate metric provenance.
- Compare stage-specific FPU counters vs total FPU counters to infer workload distribution.
- For diagnostics, correlate `GpuBusy` with `EuActive/EuStall`: high busy + high stall indicates bottlenecked execution rather than underutilization.
- Because this is chunk 3/3, metric-set header/context (set name, GUID, global constants) is outside this snippet and should be reviewed with earlier chunks for full interpretation.
