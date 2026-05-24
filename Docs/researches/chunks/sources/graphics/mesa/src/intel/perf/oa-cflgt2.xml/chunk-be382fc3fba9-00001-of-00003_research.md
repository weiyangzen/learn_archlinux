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
