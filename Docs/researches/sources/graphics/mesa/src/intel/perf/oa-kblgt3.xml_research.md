# Research: sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml/chunk-2bcc8ebbe09f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml/chunk-2bcc8ebbe09f-00002-of-00003_research.md` |
| 3 | 524288-541188 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml/chunk-2bcc8ebbe09f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2bcc8ebbe09f-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk 1/3) — Research Notes

### Purpose
Defines Intel Kaby Lake GT3 (`chipset="KBLGT3"`) OA performance metric sets used by Mesa/Intel perf tooling. This chunk contains multiple metric-set definitions (render, compute, memory-distribution, L3-focused, and HDC/SF diagnostics), each with counters plus hardware register programming blocks.

### Important symbols/configuration
- Top-level structure: `<metrics>` → repeated `<set>` blocks.
- Each set includes:
  - Identity: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`.
  - API exposure: `mdapi_supported_apis` (e.g., `VK`, `OGL`, `OCL`, `IO`, `BB`).
  - Counters: `<counter ... equation="...">` with typed semantics (`duration`, `event`, `throughput`, `ratio`).
  - Register programming: `<register_config type="NOA|OA|FLEX">`.
- Frequently reused baseline counters:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, `EuActive`, `EuStall`.
- Key sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - Start of `HDCAndSF` (truncated in this chunk)

### Dependencies
- Depends on Intel OA/NOA/FLEX counter infrastructure and register layouts (addresses like `0x00009888`, `0x000027xx`, `0x0000Exxx`).
- Depends on runtime/external variables in equations:
  - `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuMaxFrequency`
  - `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$EuSubslicesTotalCount`, `$SubsliceMask`, `$SliceMask`, `$QueryMode`.
- Depends on MDAPI-style consumer expectations (`mdapi_group`, `mdapi_usage_flags`, API filtering).

### Integration role
- Acts as declarative metric database for Intel perf query pipelines in Mesa.
- Connects low-level hardware counter mux programming (`register_config`) to high-level named metrics exposed to tools/profilers.
- Enables workload-specific profiling presets: basic overview, pipeline bottlenecks, memory read/write distribution, compute/L3 deep dives.

### Risks / maintenance concerns
- High fragility: manual register/equation edits can silently skew metric correctness.
- Cross-set duplication is heavy (baseline counters repeated), increasing drift risk.
- Availability masks (`$SubsliceMask`, `$SliceMask`) can cause partial/conditional metric validity.
- Ratio/FDIV metrics can become unstable if denominators are zero in edge captures.
- API support tags vary per set/counter; mismatches can create inconsistent tool behavior.
- This chunk is incomplete (file and final `HDCAndSF` set continue in later chunks), so full set coverage cannot be validated yet.

### Study notes
- Equation DSL patterns:
  - Raw reads: `A/B/C/PERFCNT ... READ`
  - Arithmetic: `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FMAX`, `UMIN`.
- Bottleneck metrics in `RenderPipeProfile` include tuned low/high watermarks; useful for heuristic diagnostics.
- `MemoryReads`/`MemoryWrites` sets provide GTI source breakdown by pipeline/cache component.
- `ComputeExtended`/`ComputeL3Cache` add instruction-class and bank-level L3 counters beyond basic compute metrics.
- For full understanding, correlate this XML with the code that parses equations and applies OA/NOA/FLEX configs in the Intel perf subsystem.

### Chunk 2: `chunk-2bcc8ebbe09f-00002-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk `00002/00003`)

**Scope observed**  
This chunk is the middle of the KBLGT3 OA metric catalog. It begins mid-`register_config` and then covers full metric-set blocks for:
`L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, and the start of `PMA_Stall`.

**Purpose**  
Defines hardware performance metric sets for Intel Kaby Lake GT3, including:
- Counter metadata (name, units, semantic type, API availability).
- Counter equations (derived metrics and normalization).
- OA/NOA/FLEX register programming needed to route hardware signals into OA query reports.

**Important symbols and configuration patterns**  
- Set identity fields: `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Repeated baseline counters across most sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often shader-thread and EU utilization counters.
- Equation DSL primitives: `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMUL`, `UADD`; sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
- Runtime variables used for normalization/availability: `$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, `$EuSlicesTotalCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Gating logic: `availability="$SliceMask ..."` / `"$SubsliceMask ..."` / `true $QueryMode &&`.
- Register programming structure:
  - `NOA` writes heavily through `0x00009888` plus setup regs like `0x00009840`, `0x000091BC`.
  - `OA` mux/mask regs around `0x00002710`..`0x000027AC`.
  - `FLEX` regs typically `0x0000E458`..`0x0000E65C` (sometimes smaller subsets).

**Set-specific integration role (high level)**  
- `L3_1/2/3`: L3-bank-focused diagnostics (bank-specific active/stalled counters per slice).
- `RasterizerAndPixelBackend`: rasterizer and post-PS backend readiness/flow signals.
- `Sampler`: per-subslice sampler input/output availability.
- `TDL_1/TDL_2`: thread-dispatch pipeline readiness/port-level visibility.
- `ComputeExtra`: adjusted compute FPU activity (`Fpu1ActiveAdjusted`) with extended-math contribution.
- `VMEPipe`: media/VME activity (`VMEBusy`) for MEDIA workloads.
- `GpuBusyness`: per-engine ring busy breakdown (Render/Vdbox/Vebox/Blitter/AnyRingBusy).
- `TestOa`: MDAPI validation set with synthetic/reference counters.
- `PMA_Stall`: starts here; detailed counters continue in next chunk.

**Dependencies**  
- Depends on Intel OA query infrastructure in Mesa/MDAPI-compatible tooling to parse equations and program registers.
- Depends on KBLGT3 hardware signal map; equations assume specific A/B/C counter slot wiring set by accompanying register configs.
- API tags (`VK`, `OGL`, `OCL`, `MEDIA`, `IO`, `BB`) influence exposure/consumption in upper layers.

**Risks and caveats**  
- Very high fragility: small hex/register changes can silently remap signals or invalidate equations.
- Heavy duplication across sets increases drift risk when updating shared baseline counters.
- Availability masks can cause “missing” counters on different slice/subslice topologies.
- `QueryMode`-gated counters (e.g., `GTRequestQueueFull`) may be unavailable depending on query path.
- As this is a partial chunk, opening/closing context for first/last sets is incomplete here.

**Study notes**  
- Best reading strategy: treat each `<set>` as `(common baseline) + (domain-specific signals) + (NOA/OA/FLEX routing)`.
- Compare `OA` register masks across sets to understand which counter lanes are enabled per workload focus.
- Track how `B`/`C` lanes are reused for different domains; semantic meaning comes from the set-specific NOA programming, not lane index alone.

### Chunk 3: `chunk-2bcc8ebbe09f-00003-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk `...00003-of-00003`)

### Purpose
This tail chunk defines OA metric-set content for Intel KBLGT3, including:
- End of a prior set (with `NOA` + `OA` register programming and a stencil-cache-related percentage metric).
- Full `AsyncCompute` metric set, focused on GPU time/clock normalization, shader thread dispatch counts, and EU/FPU utilization/stall/occupancy percentages.

### Important symbols and configuration
- Metric-set identity:
  - `set name="AsyncCompute"`, `chipset="KBLGT3"`, `symbol_name="AsyncCompute"`, `underscore_name="async_compute"`.
  - `hw_config_guid="8d6d28f5-f699-4eec-89f7-216956bf2ed5"`.
  - `mdapi_supported_apis="VK OGL OGL4 OCL MEDIA IO BB"`.
- Core counters and formulas:
  - Time/clock baselines: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader dispatch event counters from A-buffer indices: VS/HS/DS/GS/PS/CS threads (`A 1..6` with stage-specific mapping).
  - EU pipeline activity:
    - Global FPU pipes: `Fpu0Active`, `Fpu1Active`.
    - Stage-specific FPU activity: `VsFpu*`, `PsFpu*`, `CsFpu*`.
  - EU state: `EuThreadOccupancy`, `EuActive`, `EuStall`.
- Normalization variables used across equations:
  - `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
  - `$EuCoresTotalCount`, `$EuThreadsCount`.
- Register programming in this chunk:
  - Prior set includes heavy `NOA` programming (`0x00009888` sequence) plus OA mux registers (`0x00002710`..`0x0000277C`).
  - `AsyncCompute` defines its own `OA` block (`0x00002710/14/20/24/40`) and `FLEX` block (`0x0000E458`..`0x0000E65C`).

### Dependencies
- Depends on the Intel OA metric expression engine (stack/RPN ops like `READ`, `UMUL`, `UDIV`, `FDIV`, `FMUL`, `FADD`).
- Depends on hardware counter stream groups (`A`, `B`, `GPU_TIME`, `GPU_CLOCK`) and platform constants injected by driver/runtime (`$...` symbols).
- MDAPI metadata fields (`mdapi_group`, usage tiers/flags, API tags) indicate downstream consumption by profiling tooling.

### Integration role
- This is declarative perf configuration data consumed by Mesa Intel perf infrastructure to:
  - Program OA/NOA/FLEX registers for a metric set.
  - Expose normalized, tool-facing counters for async/compute-heavy analysis on KBLGT3.
- `mdapi_*` annotations align these counters with external profiling ecosystems and UI grouping.

### Risks / caveats
- Counter correctness is tightly coupled to exact register values and A-buffer slot mapping; any mismatch silently corrupts derived metrics.
- Percentage metrics rely on denominator health (`$GpuCoreClocks`, EU counts); zero/invalid values can produce unstable outputs if not guarded upstream.
- Stage-specific interpretations (VS/PS/CS FPU activity) assume correct hardware attribution in the configured mux.
- Chunk is partial-file context; set boundaries and preceding/following metric relationships outside this segment are not visible.

### Study notes
- Verify A-index mapping (`A 1..17`) against generated C headers or Intel perf docs for KBLGT3.
- Trace how `hw_config_guid` is referenced by userspace tooling to ensure set selection path is understood.
- Compare `AsyncCompute` OA/FLEX programming with other KBLGT3 sets to identify reuse vs specialization.
- Review upstream handling of divide-by-zero/invalid timestamps in metric evaluator for robustness.
