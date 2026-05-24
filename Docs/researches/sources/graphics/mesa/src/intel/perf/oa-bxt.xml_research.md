# Research: sources/graphics/mesa/src/intel/perf/oa-bxt.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-bxt.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bxt.xml/chunk-440699db9df0-00001-of-00002_research.md` |
| 2 | 262144-478266 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bxt.xml/chunk-440699db9df0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-440699db9df0-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-bxt.xml` (chunk 1/2)

- **Purpose**: Defines Intel BXT OA (Observability Architecture) metric sets used by Mesa/Intel perf infrastructure. Each `<set>` packages counters, equations, API visibility, and low-level register programming needed to collect/derive GPU performance metrics.

- **Important symbols/configuration**:
- Top-level metadata: `metrics version="1619078710"`, per-set `chipset="BXT"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Major sets present in this chunk: `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`, `MemoryReads`, `MemoryWrites`, `ComputeExtended`, `ComputeL3Cache`, and start of `HDCAndSF` (truncated).
- Counter schema is consistent: `name`, `symbol_name`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, watermarks.
- Equation DSL is stack/RPN-like (`READ`, `UMUL`, `UADD`, `USUB`, `FDIV`, `FMAX`, etc.) and references runtime/hardware variables like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SubsliceMask`.
- Register programming blocks per set: `register_config type="NOA"`, `OA`, `FLEX`; some include platform gating (`availability="$SkuRevisionId 0x03 UGTE"`).

- **Dependencies**:
- Depends on Mesa Intel perf metric parser/evaluator for this XML format and equation operators.
- Depends on BXT hardware OA/NOA/FLEX register semantics and counter slot mappings (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`).
- Depends on MDAPI/driver consumers that map `hw_config_guid`, usage tiers, and API filters.

- **Integration role**:
- Acts as declarative source-of-truth for exposing prebuilt profiling presets (basic render/compute, pipeline bottlenecks, memory read/write distribution, L3-focused sets).
- Bridges raw hardware counters to user-facing metrics used by profiling tools and driver telemetry paths.

- **Risks / caveats**:
- High duplication across sets increases drift risk (same metric names/equations repeated with slight API or register differences).
- Equation correctness and unit consistency are fragile; small register/equation mistakes can silently skew derived metrics.
- `availability` masks (`$SubsliceMask`, `$SliceMask`, stepping checks) can cause missing/invalid counters if topology assumptions are wrong.
- Some ratios/divisions may need runtime guards for zero denominators (handling is parser/runtime-dependent, not visible here).
- Chunk is partial and ends mid-`HDCAndSF` NOA register list; full validation requires chunk 2.

- **Study notes**:
- Start by mapping common baseline counters reused in all sets (`GpuTime`, `GpuCoreClocks`, `GpuBusy`, thread dispatch counters).
- Then compare “specialized” sets (`RenderPipeProfile`, `MemoryReads/Writes`, `ComputeL3Cache`) to see what extra counters/register muxing they add.
- Build a quick operator cheat sheet for the equation DSL and verify dimensional analysis (cycles, ns, bytes, percent) when reviewing or editing.

### Chunk 2: `chunk-440699db9df0-00002-of-00002`

## Chunk Notes: [sources/graphics/mesa/src/intel/perf/oa-bxt.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-bxt.xml)

### Purpose
This chunk defines a large portion of **BXT (Broxton) OA metric sets** used by Intel performance queries in Mesa/MDAPI-style tooling. It maps human-readable counters to OA accumulator slots (`A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`) plus the register programming needed to collect them (`NOA`, `OA`, `FLEX` configs).

### Important symbols and configuration
- Metric sets present in this chunk include: `L3_1`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `GpuBusyness`, `TestOa`, `PMA_Stall`, `AsyncCompute`.
- Common baseline counters are repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`, shader thread counts, EU activity/stall, raster/sampler/L3 traffic.
- Equations use the OA DSL operators: `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `UADD`, etc., with platform variables like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`, `$SkuRevisionId`.
- Conditional availability is heavily used:
  - Revision split for `L3_1` NOA config (`$SkuRevisionId 0x03 UGTE` vs `ULT`).
  - Slice/subslice gated counters (`$SliceMask ... AND`, `$SubsliceMask ... AND`).
  - Query-mode-only counters (`true $QueryMode &&`) for `GTRequestQueueFull`.
- Register programming patterns:
  - Large NOA mux streams written via `address="0x00009888"`.
  - OA control/select masks on `0x00002710`-`0x000027AC`.
  - FLEX EU mux setup commonly at `0x0000E458`-`0x0000E65C` (with set-specific variants, especially `ComputeExtra`/`AsyncCompute`).

### Dependencies and integration role
- Depends on Intel OA hardware counter semantics for `BXT`.
- Depends on Mesa’s intel-perf metric parser/generator to ingest XML and build runtime query definitions.
- Exposes MDAPI metadata (`mdapi_supported_apis`, groups, usage tiers, GUIDs), so external profilers and internal query APIs can select/label metric sets consistently.

### Risks and gotchas
- High duplication across sets increases drift risk (same logical counter can diverge in formula/config between sets).
- Revision-specific NOA blocks (`UGTE` vs `ULT`) are easy to mis-edit and can silently break only certain SKUs.
- Many percentage counters divide by `$GpuCoreClocks`; short/idle captures can make interpretation noisy.
- `availability` predicates are critical; ignoring them can expose invalid counters on unsupported slice/subslice layouts.
- Complex multiplexed NOA sequences are opaque; a single wrong value can invalidate multiple counters.

### Study notes
- Treat each set as a **domain profile**:
  - `L3_1`: L3 banks/GT request pressure.
  - `RasterizerAndPixelBackend`: post-raster/OM pipeline readiness.
  - `Sampler`: sampler input/output readiness by subslice.
  - `TDL_1`/`TDL_2`: thread-dispatcher readiness and port-level signals.
  - `ComputeExtra`/`AsyncCompute`: EU pipe occupancy and compute-oriented utilization.
  - `GpuBusyness`: ring-level busy (Render/VDBOX/VEBOX/Blitter/AnyRing).
  - `TestOa`: validation/test counters.
  - `PMA_Stall`: stencil/PMA stall characterization.
- For analysis correctness, always pair equation interpretation with that set’s exact `NOA/OA/FLEX` block, not just counter names.
