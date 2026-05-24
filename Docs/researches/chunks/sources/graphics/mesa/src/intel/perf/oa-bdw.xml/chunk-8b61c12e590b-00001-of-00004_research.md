## `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (chunk `8b61c12e590b-00001-of-00004`)

### Purpose
Defines Broadwell (`chipset="BDW"`) OA performance metric sets for Intel GPU profiling in Mesa/MDAPI-style tooling.  
This chunk contains multiple metric-set definitions with counters, derived equations, API visibility, and low-level register programming blocks.

### Important symbols and configuration
- Top-level schema:
  - `<metrics version="1619078710">`
  - Multiple `<set ...>` blocks, each with `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Metric sets visible in this chunk:
  - `RenderBasic`
  - `ComputeBasic`
  - `RenderPipeProfile`
  - `MemoryReads`
  - `MemoryWrites`
  - `ComputeExtended`
  - Start of `ComputeL3Cache` (truncated in this chunk)
- Counter structure:
  - Fields like `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, watermarks.
- Equation DSL:
  - Stack-style ops using tokens like `READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMAX`.
  - Reuses previously-defined counters (`$GpuCoreClocks`, `$SamplerL1Misses`, etc.) and hardware constants (`$EuCoresTotalCount`, `$GpuTimestampFrequency`, masks).
- Register programming:
  - `register_config` types: `NOA`, `OA`, `FLEX`.
  - `NOA` blocks often gated by `availability` on `$SliceMask` / `$SubsliceMask` and ordered with `priority`.
  - `OA` blocks configure OA mux/filter register addresses (e.g. `0x2710`..`0x27ac` ranges shown).
  - `FLEX` blocks configure flex EU/OA counters (`0xE458`..`0xE65C` ranges shown).

### Dependencies
- Depends on Mesa Intel perf/OA infrastructure that:
  - Parses XML metric sets.
  - Evaluates equation DSL.
  - Resolves hardware variables (`$GpuMaxFrequency`, `$EuThreadsCount`, masks).
  - Applies register programming sequences per selected set and topology.
- Coupled to BDW hardware register layout and slice/subslice topology.

### Integration role
- Acts as declarative data source for runtime profiling metrics.
- Bridges raw OA/NOA counter streams to user-facing metrics (GPU busy, EU activity, stage bottlenecks, L3/GTI throughput, memory read/write distributions).
- API gating (`mdapi_supported_apis`) controls which counters appear for Vulkan/OpenGL/OpenCL/IO/BB contexts.

### Risks and caveats
- Very high fragility: wrong register values or ordering can invalidate metrics or misprogram OA state.
- Mask/priority gating means behavior depends on exact slice/subslice configuration; portability across BDW SKUs is sensitive.
- Derived metrics can silently become misleading if base counters or constants change.
- Heavy duplication across sets increases drift risk when updating one set.
- Chunk is partial (ends mid-`ComputeL3Cache`), so cross-set consistency cannot be fully validated here.

### Study notes
- Read this file as a declarative metric catalog, not executable logic.
- Useful mental grouping:
  - Common baseline counters (time/clocks/busy/thread dispatch).
  - Domain-specific overlays (pipeline bottlenecks, GTI traffic, memory distribution, compute extended L3 dataport ratios).
- For reverse-mapping/debug:
  - Track a counter’s `equation` -> referenced base counters -> required `register_config`.
  - Check `availability` and `mdapi_supported_apis` before assuming a counter is active.
