# Research: sources/graphics/mesa/src/intel/perf/oa-bdw.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-bdw.xml`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bdw.xml/chunk-8b61c12e590b-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bdw.xml/chunk-8b61c12e590b-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bdw.xml/chunk-8b61c12e590b-00003-of-00004_research.md` |
| 4 | 786432-791638 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bdw.xml/chunk-8b61c12e590b-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b61c12e590b-00001-of-00004`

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

### Chunk 2: `chunk-8b61c12e590b-00002-of-00004`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (chunk-8b61c12e590b-00002-of-00004)

### Purpose
This chunk defines multiple **Broadwell (BDW) OA metric sets** and their hardware programming blocks. It focuses on:
- EU/pipeline activity and shader-thread counters.
- L3/GTI/Data Port throughput and stall diagnostics.
- Specialized coalescing metrics for Data Port reads/writes.
- Per-set register programming (`NOA`, `OA`, `FLEX`) required to collect each metric set.

### Important Symbols and Configuration
- `<set ...>` blocks include key identifiers:
  - `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="BDW"`, `mdapi_supported_apis`.
- Repeated core counters appear in many sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `EuActive`, `EuStall`, shader thread counts (`VsThreads`, `PsThreads`, etc.).
- Metric equation DSL patterns:
  - `A/B/C <idx> READ`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`, arithmetic ops (`UADD`, `USUB`, `UDIV`, `FDIV`, `UMUL`, `UMIN`), and references like `$GpuCoreClocks`, `$ShaderMemoryAccesses`.
- Availability gates:
  - `$SubsliceMask`, `$SliceMask`, and `true $QueryMode &&` constrain when counters are valid.
- Register programming:
  - Dense `NOA` address/value sequences (mostly `0x00009888` stream + control writes).
  - `OA` mux/register masks (`0x000027xx` region).
  - `FLEX` PMON config (`0x0000E45x` etc.).

### Dependencies
- Depends on the OA metric evaluation engine understanding the equation DSL and variable substitution (`$...` symbols).
- Depends on hardware topology/runtime state for mask-gated counters (`SliceMask`, `SubsliceMask`).
- Depends on consumers that map `mdapi_*` metadata to API/tool visibility and grouping.

### Integration Role
- This is a declarative metrics source for Intel BDW performance tooling in Mesa’s Intel perf stack.
- It bridges low-level counter mux programming and high-level named metrics exposed to profiling consumers (grouped by EU/L3/GTI/Data Port domains).
- Coalescing sets (`DataPortReadsCoalescing`, `DataPortWritesCoalescing`) add derived efficiency ratios used for memory access quality analysis.

### Risks / Quality Concerns
- Several ratios divide by event counters (for example cache-line denominators) without explicit zero guards in equations; runtime handling must prevent divide-by-zero artifacts.
- Some counter naming/descriptions look copy-paste inconsistent (for example labels saying “Writes 64B” while symbol implies `96B`/`128B` variants), which can confuse downstream interpretation.
- Heavy duplication across sets increases maintenance drift risk when one set is updated and peers are not.
- Hard-coded register sequences are architecture-specific and fragile; small errors silently skew metric validity.
- This chunk ends mid-set (`L3_4`), so full validation requires adjacent chunks.

### Study Notes
- Track metric families by set:
  - Coalescing sets: focus on `EuBytes*PerCacheLine` and `EuData*PerCacheLine`.
  - `HDCAndSF`: combines Data Port/L3 pressure with SF pipeline readiness.
  - `L3_1`/`L3_2`/`L3_3`: slice/bank-specific L3 stall/active views.
- Build a quick symbol map of base signals (`A/B/C`) vs derived counters (`$Name`) to verify dependency chains and denominator safety.
- Compare NOA/OA/FLEX blocks between similar sets to identify intentional mux differences vs accidental drift.

### Chunk 3: `chunk-8b61c12e590b-00003-of-00004`

## `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (CHUNK `chunk-8b61c12e590b-00003-of-00004`)

### Purpose
This chunk defines a large middle portion of Broadwell (`chipset="BDW"`) OA metric sets: counter metadata, counter equations, and low-level register programming (`NOA`, `OA`, `FLEX`) needed to collect those counters.

### Important symbols and configuration
- Metric sets visible here include:
  - `RasterizerAndPixelBackend`
  - `Sampler_1`, `Sampler_2`
  - `TDL_1`, `TDL_2`
  - `ComputeExtra`
  - `VMEPipe`
  - `GpuBusyness`
  - `TestOa` (MDAPI testing)
  - Start of `STC_PmaStall`
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
  - often `GpuBusy`, EU activity/stall, shader-thread dispatch counts
- Equation DSL patterns:
  - Sources like `A n READ`, `B n READ`, `C n READ`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`
  - Ops like `UMUL`, `UDIV`, `FDIV`, `FADD`
  - Derived counters normalize by `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`
- Scope gating:
  - `availability` uses `$SliceMask`, `$SubsliceMask`, and `$QueryMode`
  - `mdapi_supported_apis` varies per set/counter (graphics, compute, media paths)
- Hardware programming:
  - Very large `register_config type="NOA"` blocks with fixed magic register/value sequences
  - Set-specific `OA` mux programming and smaller `FLEX` setups
  - Each set keyed by `hw_config_guid`

### Dependencies
- Depends on Mesa Intel perf OA metric infrastructure that parses XML and programs OA/NOA/FLEX registers.
- Depends on BDW hardware counter layout and register semantics.
- Depends on MDAPI-style metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`) for tooling/UI categorization.

### Integration role
- Acts as a data/spec layer for runtime metric set selection and counter computation.
- Bridges high-level performance concepts (EU stall, sampler readiness, ring busyness, VME busy) to raw OA accumulator slots and register mux configuration.
- Enables multiple domain-focused profiling presets without code changes, via different `<set>` definitions.

### Risks and correctness concerns
- High copy/paste risk due to repeated counter templates across many sets; easy to introduce index/register mismatches.
- Magic register values are opaque; small edits can silently invalidate a whole set.
- Repeated counters across sets can drift in semantics/flags over time (`mdapi_usage_flags` inconsistencies are plausible).
- `availability` masks are critical; wrong mask yields misleading per-slice/subslice percentages.
- Chunk boundaries show truncation at both ends (starts mid-token, ends mid-counter), so full-set validation must be done against adjacent chunks.

### Study notes
- Treat each set as: `counter equations` + `register mux program` pair; both must match.
- Validate counters by grouping:
  - baseline GPU timing
  - EU/thread utilization
  - domain-specific block (rasterizer/sampler/thread dispatcher/media/rings)
- For comprehension, map equation inputs (`A/B/C/PERFCNT`) to OA report fields used by Mesa’s parser/generator.
- `TestOa` is useful as a sanity fixture: simple counters plus deterministic OA programming can help verify the pipeline before touching complex sets.

### Chunk 4: `chunk-8b61c12e590b-00004-of-00004`

### `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (chunk `8b61c12e590b-00004-of-00004`)

- **Purpose**
  - This tail chunk defines final OA metric counters and the hardware register programming blocks (`NOA` and `OA`) for a Broadwell (`bdw`) metric set, then closes `<set>` and `<metrics>`.
  - It captures shader-thread dispatch counts and a stencil-cache stall percentage derived from core clocks.

- **Important symbols / configuration**
  - Counter (partially shown): geometry shader thread dispatch count (`equation="A 5 READ"`, `units="threads"`).
  - `PsThreads` / `ps_threads`: fragment shader thread dispatch count (`A 6 READ`).
  - `CsThreads` / `cs_threads`: compute shader thread dispatch count (`A 4 READ`).
  - `StcPMAStall` / `stc_pma_stall`: stall percentage formula `B 0 READ * 100 / $GpuCoreClocks`, gated by `availability="$SliceMask 1 AND"`.
  - MDAPI metadata present on each counter (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`) for external tooling classification.
  - `register_config type="NOA"`: long sequence of writes to `0x00009888` bracketed by mode-like writes to `0x00009840` (`0xA0` then `0x80`).
  - `register_config type="OA"`: OA mux/flex configuration writes to `0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`, `0x2770`, `0x2774`.

- **Dependencies**
  - Relies on Intel OA equation interpreter semantics (`READ`, `UMUL`, `FDIV`, symbolic vars like `$GpuCoreClocks`, `$SliceMask`).
  - Depends on BDW-specific counter routing and register map correctness.
  - Coupled to MDAPI consumers via symbol/group/usage metadata fields.

- **Integration role**
  - Acts as declarative input for Mesa Intel perf metric generation/runtime programming.
  - Enables runtime to program OA/NOA registers and decode OA report fields (`A*`, `B*`) into user-facing metrics.

- **Risks**
  - Register literals are hardware-generation specific; reuse on wrong platform can produce invalid metrics or undefined behavior.
  - Derived percent metric quality depends on correct clock normalization and availability gating.
  - Truncated visibility of the first counter in this chunk means name-level validation should be cross-checked in earlier bytes.

- **Study notes**
  - Verify how `A 4/5/6` and `B 0` map to OA report slots in BDW docs/codegen.
  - Trace where `availability` expressions are evaluated in Mesa Intel perf pipeline.
  - Compare this set’s OA/NOA programming pattern with adjacent sets to identify reusable programming templates vs set-specific routing.
