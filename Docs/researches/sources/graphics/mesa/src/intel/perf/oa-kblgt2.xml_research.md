# Research: sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml/chunk-3d2607aef87c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml/chunk-3d2607aef87c-00002-of-00003_research.md` |
| 3 | 524288-536547 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml/chunk-3d2607aef87c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3d2607aef87c-00001-of-00003`

## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (bytes 0–262144)

### Purpose
This chunk defines Intel **KBLGT2** OA performance metric sets for Mesa’s Intel perf stack. It describes:
- Metric-set metadata (`name`, `symbol_name`, `chipset`, `hw_config_guid`, supported APIs).
- Counters with human labels, units, equations, and grouping.
- Low-level register programming blocks (`NOA`, `OA`, `FLEX`) required to collect each set.

### Important Symbols and Configuration
- Root: `<metrics version="1619078710">`.
- Repeated `<set ...>` blocks, including in this chunk:
  - `RenderBasic`
  - `ComputeBasic`
  - `RenderPipeProfile`
  - `MemoryReads`
  - `MemoryWrites`
  - `ComputeExtended`
  - `ComputeL3Cache`
  - `HDCAndSF` (chunk ends mid-set/register list)
- Counter schema fields: `symbol_name`, `underscore_name`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, watermarks.
- Equation DSL is postfix/stack-style (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `FMAX`, etc.).
- Hardware source groups appear as `A/B/C` counter blocks plus `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`.
- Common normalization variables: `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$EuSubslicesTotalCount`, `$SubsliceMask`, `$SliceMask`.

### Dependencies
- Depends on Intel OA hardware counter semantics and register interfaces (`NOA/OA/FLEX`).
- Depends on Mesa/Intel perf parser and evaluator for the equation language and variable substitution.
- Depends on API filtering logic via `mdapi_supported_apis` and visibility logic via `availability`.

### Integration Role
- Acts as a declarative hardware profile for KBLGT2 used by Intel perf query infrastructure.
- Bridges raw OA register/counter streams to higher-level metrics (EU activity, bottlenecks, L3/GTI traffic, sampler behavior, shader memory patterns).
- Enables multiple analysis profiles (basic render/compute, pipeline bottlenecks, memory read/write distributions, extended compute/L3 diagnostics).

### Risks and Caveats
- Highly hardware-specific: wrong chipset or mismatched register programming invalidates metrics.
- Equation safety: division operations can be sensitive to zero/near-zero denominators during short or idle captures.
- Availability masking (`$SubsliceMask`, `$SliceMask`) must be honored; otherwise per-subslice metrics can be misread.
- Cross-set name reuse (`GpuTime`, `GpuBusy`, etc.) is expected but requires proper set scoping in consumers.
- This is a **partial file view**; the last set (`HDCAndSF`) is truncated in this chunk, so full register/counter completeness cannot be confirmed here.

### Study Notes
- Read each set as: `register programming` + `raw counter mapping` + `derived formulas`.
- For triage, start with Tier1/Tier2 counters (`GpuBusy`, `EuActive`, GTI/L3 throughput), then drill into Tier3/Tier4 bottleneck or per-stage counters.
- Distinguish event counters (absolute counts) vs duration percentages (normalized by `$GpuCoreClocks`).
- Memory-focused sets (`MemoryReads`, `MemoryWrites`, `ComputeL3Cache`) are useful for cache-line behavior and GTI/L3 pressure analysis.

### Chunk 2: `chunk-3d2607aef87c-00002-of-00003`

### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (`chunk-3d2607aef87c-00002-of-00003`)

**Purpose**
This chunk defines multiple Intel KBLGT2 OA metric sets (XML) used for GPU performance queries. It describes counters, their equations, API visibility, and the low-level register programming (`NOA`/`OA`/`FLEX`) required to collect each set.

**Important symbols/configuration**
- Metric sets covered (fully or mostly): `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, `PMA_Stall`; `AsyncCompute` begins but is truncated.
- Common baseline counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`, shader thread counts (`VsThreads`/`HsThreads`/`DsThreads`/`GsThreads`/`PsThreads`/`CsThreads`), EU utilization (`EuActive`, `EuStall`, `EuFpuBothActive`).
- Equation DSL is stack-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`) using sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK` and constants/vars (`$EuCoresTotalCount`, `$GpuTimestampFrequency`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`).
- Availability gates are explicit for topology/query-mode constraints, e.g. `availability="$SliceMask 0x1 AND"` and `availability="true $QueryMode &&"`.
- Each set has per-set `hw_config_guid`, API metadata (`mdapi_supported_apis`), grouping (`mdapi_group`), and hardware unit scope (`gpu`/`slice`/`subslice`).

**Dependencies**
- Depends on Intel OA pipeline semantics and register interface: `register_config type="NOA"`, `type="OA"`, `type="FLEX"` with chipset-specific addresses (e.g., `0x00009888`, `0x00002770`, `0x0000E45C`).
- Depends on Mesa/MDAPI consumers that parse:
  - counter metadata and formulas,
  - API filters (`VK/OGL/OCL/MEDIA/IO/BB`),
  - unit/usage tiers.
- Depends on runtime hardware/topology variables (`$SliceMask`, `$SubsliceMask`, EU counts, frequency/timestamp).

**Integration role**
- Acts as declarative hardware metric inventory for KBLGT2, enabling tools/drivers to select a metric set, program OA registers, and compute derived counters.
- Provides specialized diagnostics by domain:
  - `L3_*`: bank activity/stall variations.
  - `RasterizerAndPixelBackend`: raster/PS backend readiness paths.
  - `Sampler`: subslice sampler input/output readiness.
  - `TDL_*`: thread-dispatcher readiness/port metrics.
  - `ComputeExtra`: adjusted FPU activity including ext-math.
  - `VMEPipe`: media/VME utilization.
  - `GpuBusyness`: ring-level busy breakdown.
  - `TestOa`: validation counters for MDAPI testing.
  - `PMA_Stall`: stencil/PMA stall signal.

**Risks**
- High fragility from dense magic constants in NOA/OA/FLEX programming; small hex mistakes can silently corrupt metric meaning.
- Repeated baseline counters across many sets increase drift risk if one set is updated and others are not.
- Availability expressions can misreport if topology/query-mode assumptions are wrong.
- Mixed API support flags per counter/set can create confusing visibility differences.
- Chunk starts/ends mid-file (begins inside register list, ends mid-`AsyncCompute`), so full structural validation is not possible from this chunk alone.

**Study notes**
- Read each set in this order: `counter` formulas first, then `register_config` blocks to understand how measurements are physically wired.
- Treat `A/B/C` as report slots/selectors (inferred from repeated `READ` patterns), then validate against parser code in adjacent Mesa perf/OA modules.
- Compare sibling sets (`L3_1` vs `L3_2` vs `L3_3`, `TDL_1` vs `TDL_2`) to isolate only the deltas that target specific banks/ports/subslices.

### Chunk 3: `chunk-3d2607aef87c-00003-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (chunk `chunk-3d2607aef87c-00003-of-00003`)

- **Purpose**
  - This tail chunk defines a metrics **set** for Intel KBL GT2 OA performance collection, focused on GPU/EU utilization, shader-stage thread dispatch counts, and EU pipeline activity, then finishes with required OA/FLEX register programming for the set.

- **Important symbols and configuration**
  - **High-level utilization counters**: `GpuBusy`, `EuActive`, `EuStall`, `EuThreadOccupancy`.
  - **Per-stage dispatch counters**: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads` (FS/PS naming), `CsThreads`.
  - **Pipeline activity counters**: `Fpu0Active`/`Fpu1Active` plus stage-specific variants (`VsFpu*`, `PsFpu*`, `CsFpu*`).
  - **Equation DSL patterns**:
    - Raw reads: `A <index> READ`.
    - Normalization/scaling via `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, arithmetic ops (`UDIV`, `FDIV`, `UMUL`, `FMUL`), often capped with `max_equation="100"` for percent metrics.
  - **Metadata fields used by tooling**:
    - `mdapi_group`, `mdapi_usage_flags` (Tier1/2/3 + Overview/System/Frame/Batch/Draw), `mdapi_hw_unit_type="gpu"`, `mdapi_supported_apis=""`.
  - **Hardware programming blocks**:
    - `<register_config type="OA">` with OA register writes (e.g., `0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`).
    - `<register_config type="FLEX">` with FLEX EU/pipe selector programming (`0xE458`...`0xE65C`).

- **Dependencies**
  - Depends on Mesa Intel perf metric infrastructure that parses XML, emits query definitions, evaluates equation expressions, and applies OA/FLEX register configs.
  - Depends on kernel/driver OA report delivery matching the `A <index>` layout expected by these equations.
  - MDAPI-compatible consumers rely on `mdapi_*` metadata for grouping/presentation.

- **Integration role**
  - Acts as declarative source data for generated runtime metrics exposed through Intel/Mesa perf query paths and external profiling tools.
  - This chunk appears to close one metric set (`</set>`) and the document (`</metrics>`), so it is the terminal configuration segment for that source file.

- **Risks / caveats**
  - Percent metrics rely on denominator symbols (`$GpuCoreClocks`, `$EuCoresTotalCount`); invalid/zero runtime values can skew results if not guarded by evaluator/runtime.
  - Stage naming mismatch (`FS Threads Dispatched` uses symbol `PsThreads`) can confuse consumers unless naming conventions are understood.
  - `mdapi_supported_apis` is empty throughout this snippet, so API applicability must come from external context, not this field alone.
  - Register values are hardware-specific; reuse outside matching platform/stepping risks incorrect counters.

- **Study notes**
  - For full understanding, correlate `A` indices (`A 0`, `A 1`, … `A 17`) with OA report field mapping defined elsewhere in the same file/gen pipeline.
  - Compare this set’s register config with other KBL GT variants/sets to see what signal multiplexing changed.
  - Track how Tier flags are used in UI/tool filtering (Tier1 overview vs Tier3 deep-stage diagnostics).
