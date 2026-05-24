# Research: sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml/chunk-ecc522df7e4d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml/chunk-ecc522df7e4d-00002-of-00003_research.md` |
| 3 | 524288-543554 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml/chunk-ecc522df7e4d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ecc522df7e4d-00001-of-00003`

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

### Chunk 2: `chunk-ecc522df7e4d-00002-of-00003`

## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml` (chunk 2/3)

### Purpose
This chunk defines multiple **SKLGT4 OA metric sets** (e.g., `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`) with:
- Counter metadata (name, units, type, formulas, API scope).
- Hardware programming blocks (`register_config` for `NOA`, `OA`, `FLEX`) needed to collect those counters.

### Important symbols and configuration
- Core/common counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader/EU activity counters (`VsThreads`, `PsThreads`, `EuActive`, `EuStall`, etc.).
- Formula language patterns:
  - Raw reads: `A/B/C/PERFCNT <idx> READ`.
  - Derived math: `UMUL`, `UDIV`, `FDIV`, `UADD`, `FADD`.
  - Normalization via `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`.
- Availability guards:
  - Slice/subslice gating: `$SliceMask ... AND`, `$SubsliceMask ... AND`.
  - Query-mode gating: `true $QueryMode &&`.
- Register programming:
  - Heavy use of `NOA` writes to `0x00009888` (mux/program stream), plus `0x00009840`, `0x000091BC`.
  - `OA` register masks/selectors around `0x00002710..0x000027AC`.
  - `FLEX` programming mostly `0x0000E458..0x0000E65C` (with a reduced FLEX block in `VMEPipe`).

### Dependencies
- Depends on platform constants/runtime variables referenced in equations:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuThreadsCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Depends on SKLGT4 hardware counter routing/register semantics.
- Depends on downstream OA/MDAPI consumers understanding:
  - `mdapi_supported_apis`, `mdapi_group`, usage tiers, and `hw_config_guid`.

### Integration role
- This chunk is a **data-driven hardware metric specification** for Intel perf on SKLGT4.
- It supplies both:
  - Human/consumer-visible metric taxonomy.
  - Exact low-level register setup required to expose those metrics.
- `TestOa` appears to be a validation-oriented set for MDAPI/testing paths, while others target subsystem profiling (L3, sampler, raster backend, thread dispatcher, media VME, ring busyness).

### Risks / maintenance concerns
- High duplication across sets increases drift risk (same base counters copied many times).
- Hardware-specific magic values in `NOA`/`OA` blocks are brittle and hard to audit manually.
- Formula correctness is sensitive to counter slot mapping (`A/B/C` index reuse differs by set).
- Availability expressions can silently hide counters if masks/query mode are unexpected.
- Chunk ends mid-`FLEX` block for `TestOa`; full-file context is required to validate structural completeness.

### Study notes
- Compare `L3_1/2/3` to see bank-specific metric targeting changes with mostly shared base counters.
- `RasterizerAndPixelBackend` and `Sampler` sets show how specialized slice/subslice “ready/available” signals are layered on top of common counters.
- `TDL_1` vs `TDL_2` highlight thread-dispatcher observability variants (ready-for-dispatch vs header-ready ports).
- `GpuBusyness` is a concise ring-level utilization set (render/vdbox/vebox/blitter/any-ring).
- `ComputeExtra` and `VMEPipe` demonstrate compute/media-focused reductions and custom FLEX/OA setups.

### Chunk 3: `chunk-ecc522df7e4d-00003-of-00003`

### File: [sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml) (chunk `524288-543554`, partial)

- **Purpose**
  - Defines SKL GT4 OA metric-set metadata, counter formulas, and hardware register programming for Intel GPU performance collection.
  - This chunk contains the end of one prior set, full `Metric set PMA Stall`, and the beginning/most of `AsyncCompute`.

- **Important symbols and configuration**
  - Metric sets:
    - `PMA_Stall` (`underscore_name="pma__stall"`, GUID `befe9fd6-474e-4a3d-b98e-cd793715cf91`)
    - `AsyncCompute` (`underscore_name="async_compute"`, GUID `796044f3-8f9d-4439-ab2c-aca5b046a1ef`)
  - Common base counters:
    - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency` (used as normalization denominators).
  - PMA-specific metric:
    - `StcPMAStall` uses `B 0` and `B 1` reads, averaged and normalized by `GpuCoreClocks`; gated by `availability="$SliceMask 1 AND"`.
  - AsyncCompute metrics emphasize:
    - GPU busy (`GpuBusy`), stage thread dispatch counts (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`).
    - EU pipeline activity split by FPU pipe and shader domain (`Fpu0/Fpu1` plus VS/PS/CS variants).
    - Occupancy and health (`EuThreadOccupancy`, `EuActive`, `EuStall`).
  - Register programming:
    - `PMA_Stall` includes `NOA` mux stream (`0x9888` sequence), `OA` config (`0x2710`..`0x277C`).
    - `AsyncCompute` includes `OA` baseline plus `FLEX` config at `0xE458/0xE558/.../0xE65C`.

- **Dependencies**
  - Depends on Mesa Intel perf metric parser/evaluator for reverse-polish-style `equation` strings (`READ`, `UMUL`, `FDIV`, etc.).
  - Relies on runtime/hardware constants such as `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$SliceMask`.
  - Tied to SKL GT4 OA/NOA/FLEX register semantics and MDAPI grouping/usage metadata.

- **Integration role**
  - Acts as declarative input for exposing selectable metric sets in profiling tooling (VK/OGL/OCL/media paths).
  - Bridges raw OA report slots (`A n`, `B n`, `GPU_TIME`, `GPU_CLOCK`) to human-meaningful utilization/stall percentages and thread activity counters.

- **Risks**
  - Formula sensitivity: denominator misuse (`GpuCoreClocks`, EU counts) can produce misleading percentages.
  - Hardware coupling: register sequences are chipset-specific; reuse outside SKLGT4 can break or mis-measure.
  - Partial-view caveat: this chunk ends inside `AsyncCompute`; full set/register closure should be verified in adjacent chunks.
  - Availability gating (`$SliceMask`) means some counters may silently disappear on different slice configurations.

- **Study notes**
  - Track mapping from `A/B` report indices to muxed signals; this is the key to validating each equation.
  - Compare `EuActive + EuStall` behavior against busy/idle expectations to detect overcounting or normalization drift.
  - For PMA analysis, inspect how stencil-cache overlap stalls correlate with fragment activity (`PsThreads`, PS FPU metrics) across workloads.
