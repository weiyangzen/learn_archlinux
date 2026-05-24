# Research: sources/graphics/mesa/src/intel/perf/oa-ptl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-ptl.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-ptl.xml/chunk-44f8528b2842-00001-of-00002_research.md` |
| 2 | 262144-432707 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-ptl.xml/chunk-44f8528b2842-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-44f8528b2842-00001-of-00002`

## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-ptl.xml` (bytes 0–262144)

### Purpose
Defines Intel PTL (chipset=`PTL`) OA performance metric sets for Mesa/Intel perf tooling.  
This XML maps raw OA/PEC hardware counters into named, user-facing metrics (time, utilization, throughput, cache/memory activity, pipeline behavior) via equation expressions.

### Important Symbols / Configuration
- Root: `<metrics version="1755907958" merge_md5="">`
- Metric set metadata fields:
  - `name`, `symbol_name`, `underscore_name`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - `oa_format="576B_PEC64LL"`
  - per-set `hw_config_guid` (stable ID for external consumers)
- Observed sets in this chunk (partial file):
  - `RenderBasic`
  - `ComputeBasic`
  - `DepthProfile`
  - `DeviceCacheProfile`
  - `MemoryProfile`
  - `RenderPipeProfile`
  - `RTProfile` (truncated mid-definition in this chunk)
- Counter fields:
  - `data_type` (`uint64`/`float`), `units`, `semantic_type`, `description`
  - `equation` DSL using tokens like `READ`, `UMUL`, `UDIV`, `FDIV`
  - macros/variables like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$L3BankTotalCount`
- Hardware programming blocks:
  - `<register_config type="OA">` with many `<register address,value>` pairs
  - occasional `<register_config type="FLEX">` overrides
  - these define mux/select programming per metric set

### Dependencies
- Depends on OA hardware counter infrastructure for PTL and correctness of register programming.
- Depends on Mesa Intel perf equation evaluator and symbol resolver for `$...` variables.
- Tied to MDAPI naming/grouping conventions (`mdapi_group`, `mdapi_usage_flags`).

### Integration Role
- Acts as a declarative source for generated/runtime metric definitions consumed by Intel perf query paths.
- Bridges low-level PEC slots/register muxes to higher-level profiling sets (render, compute, depth, cache, memory, RT, render pipe).
- Enables consistent API-facing telemetry across Vulkan/OpenGL/OpenCL/IO paths.

### Risks / Gotchas
- PEC index meaning is set-specific; same PEC number maps to different semantic counters across sets.
- Equation unit correctness is fragile (ns/cycles/percent/gbps conversions depend on macro values and division order).
- Register blocks are long and repetitive; copy/paste errors are easy and hard to detect.
- Cross-tool compatibility risk if `hw_config_guid` or symbol names change unexpectedly.
- This chunk is incomplete (ends mid-`RTProfile` counter), so full set closure/validation requires chunk 2.

### Study Notes
- Start by comparing baseline counters repeated in all sets (`GpuTime`, `GpuCoreClocks`, `GPU_BUSY`, `IA_VERTEX`, `GPGPU_THREADGROUP_COUNT`).
- Then map each profile’s specialization:
  - `DepthProfile`: HiZ/IZ/depth-stencil behavior
  - `DeviceCacheProfile`: L3/client-originated cache traffic
  - `MemoryProfile`: GTI/memory transaction and L1/L3 interactions
  - `RenderPipeProfile`: stage-ready/stall signals across geometry/color/sampler/raster/thread dispatch
  - `RTProfile`: ray-tracing traversal/dispatch counters
- For validation, treat each set as: **register mux programming + PEC slot mapping + equation post-processing**.

### Chunk 2: `chunk-44f8528b2842-00002-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-ptl.xml` (chunk 2/2) — Research Notes

### Purpose
This chunk defines multiple PTL OA metric `set` blocks for Intel GPU performance collection, covering:
- Vector engine general profiling (`VectorEngineProfile`)
- Vector engine stall-focused profiling (`VectorEngineStalls`)
- Pipeline-specific vector engine profiles for rasterization and ray tracing
- A validation/debug set (`TestOa`)
- Media engine sets (`MediaSet1`, `MediaSet2`)

It is declarative metric metadata: counters, equations, API tags, and low-level register programming sequences.

### Important Symbols and Configuration
- Set identity fields: `name`, `symbol_name`, `underscore_name`, `chipset="PTL"`, `oa_format`, `hw_config_guid`.
- Common base counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Equation DSL uses tokens like `PEC N READ`, `A N READ`, `UMUL`, `UDIV`, `FDIV`; many metrics normalize by `$GpuCoreClocks`.
- Hardware/topology variables used in formulas:
  - `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$VectorEngineThreadsCount`, `$VectorEngineTotalCount`
  - `$L3BankTotalCount`, `$ComputeEngineTotalCount`, `$SqidiTotalCount`
  - `$GpuTimestampFrequency`, `$GpuTime`, `$GpuMaxFrequency`
- Per-core conditional counters in `TestOa` use `availability` flags like `$GtXeCore0...$GtXeCore11`.
- Register programming:
  - `register_config type="OA"` with dense address/value tables (e.g., `0x13000+`, `0x13300+`, `0x13500+`, `0x13700+`).
  - `register_config type="FLEX"` differs by set and appears to retarget multiplexed event sources.
- Media sets switch format to `oa_format="128B_MPEC8_NOA16"` and use `A` counters, not `PEC`.

### Dependencies
- Depends on Mesa Intel perf/OA ingestion that parses this XML and emits runtime metric sets.
- Depends on hardware-specific OA/MMIO programming semantics for PTL.
- Depends on MDAPI-compatible metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`) for tooling interoperability.
- Depends on runtime availability of topology variables and engine counts for correct normalization.

### Integration Role
- Acts as the PTL metrics catalog consumed by performance tools/profilers.
- Enables choosing targeted measurement presets:
  - Broad vector execution utilization (`VectorEngineProfile`)
  - Stall root-cause analysis (`VectorEngineStalls`)
  - Pipeline-focused attribution (raster vs RT thread classes in ALU pipes)
  - Media engine activity (`MediaSet1/2`)
  - Sanity/bring-up validation (`TestOa`)
- Bridges raw OA registers/counters to user-facing named metrics and percentages.

### Risks and Gotchas
- Chunk begins/ends mid-file; first lines include tail of a previous RT-related set, so full context for that set is missing here.
- Many percent equations divide by `$GpuCoreClocks`; interpretation is invalid if clock domain assumptions differ across engines.
- Throughput equations like `GPU_MEMORY_BYTE_*_RATE` divide by `$GpuTime`; guardrails against zero/near-zero intervals are external.
- Large, repetitive OA register tables are error-prone; a single wrong selector value can silently remap metric meaning.
- Similar counter names across sets can mislead comparisons if collected under different `oa_format` or FLEX routing.
- `TestOa` appears synthetic/diagnostic; using it as production telemetry could give misleading conclusions.

### Study Notes
- Compare `XvePipelineRasterizationProfile` vs `XvePipelineRaytracingProfile`:
  - Same structural backbone for ALU utilization/stalls.
  - Different thread-class counters (VS/MS/TS/PS/CS vs RT_AHS/RT_CHS/RT_MS plus PS/CS).
  - Different FLEX values indicate different event multiplexing.
- `VectorEngineStalls` is useful for bottleneck decomposition (`ALUWR`, `SBID`, `SENDWR`, `INSTFETCH`, etc.).
- `VectorEngineProfile` includes broader memory/cache/front-end signals (L3, command parser, memory bytes, compressor, TLB).
- Media sets are minimal and engine-specific:
  - `MediaSet2`: VEBOX0/VEBOX1 busy/read/write.
  - `MediaSet1`: GSCCS busy only.
