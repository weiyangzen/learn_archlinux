# Research: sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml/chunk-be382fc3fba9-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml/chunk-be382fc3fba9-00002-of-00003_research.md` |
| 3 | 524288-536571 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml/chunk-be382fc3fba9-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-be382fc3fba9-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml` (chunk `00001/00003`)

- **Purpose**
  - Declarative OA metric definition file for Intel **CFLGT2** (Coffee Lake GT2), used to program OA/NOA/FLEX registers and expose derived performance counters.
  - This chunk covers the start of the file and multiple metric sets (render, compute, memory distribution, L3-focused, and HDC/SF diagnostics).

- **Important symbols and configuration**
  - Root: `<metrics version="1619078710">`.
  - Repeating `<set ...>` blocks with key identifiers:
    - `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
  - Counter schema fields:
    - `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`.
    - Optional behavior controls: `max_equation`, `low_watermark`, `high_watermark`, `availability`.
  - Equation DSL patterns visible in chunk:
    - Raw reads: `A|B|C <idx> READ`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`.
    - Math ops: `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMAX`, `UMIN`.
    - Symbol references: `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`, `$QueryMode`, etc.
  - Register programming blocks per set:
    - `<register_config type="NOA">`, `<register_config type="OA">`, `<register_config type="FLEX">`.
    - Large hardware-specific address/value tables (e.g., `0x00009888`, `0x0000271x`, `0x0000E4/5/6/758`).

- **Dependencies**
  - Depends on Mesa Intel perf infrastructure that parses this XML and emits runtime metric/query configuration.
  - Depends on Intel OA hardware semantics for counter blocks A/B/C and register mux programming.
  - MDAPI-facing metadata (`mdapi_*`) indicates interoperability expectations for Vulkan/OpenGL/OpenCL tooling paths.

- **Integration role**
  - Serves as chipset-specific source-of-truth for selectable metric sets such as:
    - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`,
    - `MemoryReads`, `MemoryWrites`,
    - `ComputeExtended`, `ComputeL3Cache`,
    - `HDCAndSF` (begins in this chunk).
  - Enables both high-level KPIs (GPU busy/frequency/EU active) and deep bottleneck localization (pipeline stages, L3 bank traffic, GTI read/write distribution).

- **Risks / caveats**
  - Heavy hardware coupling: wrong register tuples or equations can silently produce misleading counters.
  - Derived metrics rely on denominators (`$GpuCoreClocks`, per-bank counters); zero/near-zero sampling windows can destabilize ratios.
  - Availability-gated counters (`$SubsliceMask`, `$SliceMask`, `$QueryMode`) can disappear depending on topology/query mode.
  - Significant duplicated baseline counters across sets increases maintenance drift risk.
  - Chunk ends mid-`HDCAndSF` NOA config, so this is a **partial** view; later chunk(s) may redefine or complete behavior.

- **Study notes**
  - First parse by set-level intent, then map each set’s custom counters beyond the shared baseline.
  - Treat OA/NOA/FLEX tables as metric-program templates; compare across sets to see what muxing changed for each profiling goal.
  - For correctness review, prioritize:
    - Equation symbol dependency chains,
    - `availability` predicates,
    - consistency between `mdapi_supported_apis` and stage-specific counters.

### Chunk 2: `chunk-be382fc3fba9-00002-of-00003`

### `sources/graphics/mesa/src/intel/perf/oa-cflgt2.xml` (Chunk `00002/00003`)

**Purpose**
- Defines multiple Intel OA metric sets for `CFLGT2` (Coffee Lake GT2), including counters, equations, API exposure metadata, and low-level register programming blocks (`NOA`, `OA`, `FLEX`).
- This chunk is the middle of the file and focuses on L3, raster/pixel backend, sampler, thread dispatcher, media/VME, busyness, PMA stall, and test metrics.

**Important symbols/configuration in this chunk**
- Metric sets visible: `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, `PMA_Stall`, and start of `AsyncCompute`.
- Common baseline counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often plus pipeline thread counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`) and EU utilization counters (`EuActive`, `EuStall`, `EuFpuBothActive`).
- Equation DSL usage is central: tokens like `A/B/C/PERFCNT ... READ`, arithmetic ops (`UADD`, `UMUL`, `FDIV`, etc.), and hardware vars (`$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`).
- Register programming is explicit and hardware-specific:
  - `NOA` streams through `0x00009888` with many selector/value writes.
  - `OA` mux/select control registers around `0x00002710`..`0x000027AC`.
  - `FLEX` controls around `0x0000E458`..`0x0000E65C`.
- Availability gating appears frequently (`$SliceMask`/`$SubsliceMask` checks), indicating topology-dependent counters.

**Dependencies**
- Depends on Mesa Intel perf metric parser/codegen that interprets XML schema and equation DSL.
- Depends on MDAPI integration fields (`mdapi_supported_apis`, `mdapi_group`, usage flags, GUIDs) for external tooling/API exposure.
- Depends on runtime hardware constants/queries (`$GpuTimestampFrequency`, masks, EU counts, max frequency) provided by the driver/perf stack.

**Integration role**
- Acts as a declarative source of truth for OA query configurations and derived metrics for CFL GT2.
- Bridges low-level register mux programming and high-level metrics consumed by profiling tools across APIs (`VK`, `OGL`, `OCL`, `MEDIA`, `IO`, `BB` depending on set).
- Enables specialized analysis sets:
  - L3 bank stall/active variants (`L3_1/2/3`)
  - Rasterizer and pixel backend readiness
  - Sampler input/output readiness by subslice
  - Thread dispatcher readiness (`TDL_*`)
  - Media/VME activity
  - Ring busyness breakdown
  - PMA stall diagnostics
  - Test-only validation set (`TestOa`).

**Risks / maintenance concerns**
- Heavy duplication of baseline counters across sets increases drift risk if one formula or metadata field changes.
- Register values are opaque magic constants; accidental edits are high-risk and hard to review semantically.
- Counter meaning is tightly coupled to exact OA/NOA mux setup; mismatched edits between `counter` equations and `register_config` can silently corrupt results.
- Availability expressions can hide counters on some SKUs/topologies; easy to misinterpret missing data.
- Chunk is truncated at `AsyncCompute`, so this view is incomplete and should not be used alone for full-set validation.

**Study notes**
- Compare only the per-set delta counters first; baseline GPU/EU counters are mostly repeated boilerplate.
- For `L3_1/2/3`, key difference is which L3 bank signal gets mapped into `B/C` slots.
- In `RasterizerAndPixelBackend` and `Sampler`, `B`/`C` slots are reused for readiness signals; understanding those mappings requires reading corresponding `NOA` blocks side-by-side.
- `TestOa` is useful as a sanity/reference set for validating equation interpreter and OA wiring behavior.

### Chunk 3: `chunk-be382fc3fba9-00003-of-00003`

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
