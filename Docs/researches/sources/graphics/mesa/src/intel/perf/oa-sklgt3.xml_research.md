# Research: sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml/chunk-bc5e4522579d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml/chunk-bc5e4522579d-00002-of-00003_research.md` |
| 3 | 524288-541231 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml/chunk-bc5e4522579d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc5e4522579d-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml` (chunk `chunk-bc5e4522579d-00001-of-00003`)

### Purpose
Defines Intel SKLGT3 OA performance metric sets in XML: counter metadata, derivation equations, and hardware register programming blocks (`NOA`, `OA`, `FLEX`) for multiple profiling presets.

### Important symbols/configuration
- Root: `<metrics version="1619078710">`.
- Repeated `<set>` blocks keyed by:
  - `name`, `chipset="SKLGT3"`, `symbol_name`, `underscore_name`
  - `mdapi_supported_apis` (VK/OGL/OCL/IO/BB variants)
  - `hw_config_guid` (stable ID for selecting set/config)
- Sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (starts but is truncated in this chunk)
- Counter structure:
  - Descriptive metadata (`description`, `units`, `semantic_type`, `mdapi_group`, usage tiers)
  - Equation DSL (stack/RPN-like), using raw signals (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`) and derived vars (`$GpuCoreClocks`, `$EuCoresTotalCount`, masks, etc.)
  - Optional guardrails: `availability`, `low_watermark`, `high_watermark`, `max_equation`.
- Hardware programming:
  - Large `register_config type="NOA"` sequences for muxing signals.
  - `OA` configs set report format/counter routing.
  - `FLEX` configs define flexible EU/perf signal mappings.

### Dependencies
- Depends on Intel OA hardware counter architecture for Skylake GT3 (register addresses/encodings must match hardware spec).
- Depends on Mesa/Intel perf XML parser + metric compiler path that interprets:
  - equation DSL
  - API gating (`mdapi_supported_apis`)
  - availability predicates and GUID-based set selection.

### Integration role
- Acts as the declarative source of truth for SKLGT3 profiling presets used by driver-side OA query infrastructure and tooling layers (including MDAPI-style groupings/usages).
- Enables same raw OA stream to be interpreted into domain-focused sets (render basics, pipe bottlenecks, memory read/write distribution, L3-focused compute views).

### Risks
- High brittleness: register tables are opaque and hardware-specific; any accidental edit can silently corrupt metrics.
- Equation safety: divisions (`UDIV`/`FDIV`) rely on nonzero denominators; runtime handling must avoid divide-by-zero artifacts.
- API/support drift risk: repeated counters across sets have slightly different `mdapi_supported_apis`; mismatches can cause confusing availability.
- Availability-mask correctness (`$SliceMask`, `$SubsliceMask`) is critical for partial/fused SKUs; wrong masks yield bogus per-slice counters.
- Chunk is partial: `HDCAndSF` register config is cut mid-block, so completeness/consistency cannot yet be validated.

### Study notes
- This file is pattern-heavy: same baseline counters recur, then each set adds targeted diagnostics.
- Useful mental model:
  - `A*` mostly EU/3D pipeline events,
  - `B*` often stage/bank/detail channels,
  - `C*` often aggregate/GTI/L3 side channels (exact mapping set-dependent).
- In next chunks, confirm:
  - remainder of `HDCAndSF`,
  - any additional sets,
  - whether there are global constraints/macros outside set bodies.

### Chunk 2: `chunk-bc5e4522579d-00002-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml` (bytes 262144-524288)

### Purpose
This chunk defines multiple **SKLGT3 OA metric sets** for Intel GPU performance profiling, each with:
- Human/MDAPI metadata (`name`, `symbol_name`, `hw_config_guid`, supported APIs).
- Counter formulas (`equation`, `max_equation`, `units`, `semantic_type`).
- Hardware programming blocks (`register_config` for `NOA`, `OA`, `FLEX`).

It appears to be the core data Mesa uses to expose predefined profiling configurations.

### Important symbols/configuration in this chunk
- Repeated baseline counters across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, shader thread counts, EU activity/stall, sampler/raster/output counters, SLM/L3 counters.
- Set-specific groups in this range:
  - `L3_1`, `L3_2`, `L3_3`: per-bank L3 activity/stall focus.
  - `RasterizerAndPixelBackend`: rasterizer/PS backend readiness signals.
  - `Sampler`: per-subslice sampler input/output readiness.
  - `TDL_1`, `TDL_2`: thread-dispatcher readiness/port diagnostics.
  - `ComputeExtra`: compute-focused extra metric (`Fpu1ActiveAdjusted` includes extended math paths via multiple `C` counters).
  - `VMEPipe`: media/VME pipeline utilization.
  - `GpuBusyness`: ring-level busy breakdown (render/vdbox/vebox/blitter/any ring).
  - `TestOa`: MDAPI validation/test counters.
  - Start of `PMA_Stall` set (truncated in this chunk).
- Counter equation DSL patterns:
  - Reads from groups `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
  - Arithmetic ops like `UMUL`, `UDIV`, `FDIV`, `FADD`, `UADD`.
  - Availability gating with `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Register programming:
  - Large `NOA` sequences (`0x9888` stream + setup registers like `0x9840`/`0x91BC`).
  - `OA` mux/select programming (`0x2710`-`0x27AC` region).
  - `FLEX` setup (`0xE458`+).

### Dependencies
- Depends on Intel OA hardware counter architecture for Skylake GT3 (`chipset="SKLGT3"`).
- Depends on Mesa/Intel perf infrastructure that parses this XML and programs OA/NOA/FLEX registers.
- Cross-depends on runtime variables/constants provided by driver context (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, masks/query mode).

### Integration role
- Serves as a declarative source for building metric-query objects and hardware configs.
- Bridges low-level OA register programming and high-level tooling (Mesa perf queries/MDAPI consumers).
- `mdapi_*` fields indicate intended external profiling/tool integration and UI categorization.

### Risks / maintenance concerns
- High duplication across sets increases drift risk (same baseline counters copied many times).
- Magic register values are opaque; correctness is hard to review without hardware docs.
- Availability masks are easy to misconfigure; can expose invalid counters on unsupported slice/subslice layouts.
- Formulas frequently divide by `$GpuCoreClocks`; guard behavior for near-zero windows must be handled by runtime.
- API support flags vary per counter/set; mismatches can silently affect tool output.

### Study notes
- Compare `L3_1`/`L3_2`/`L3_3` to understand bank-selection pattern (same baseline + different bank counters/register payloads).
- Treat `TestOa` as a reference for validating equation plumbing and OA read paths.
- `GpuBusyness` is a compact example of ring-utilization metrics using `C` and `B` channels.
- `ComputeExtra`’s adjusted FPU equation is a useful example of composing base counters with auxiliary pipeline signals.

### Chunk 3: `chunk-bc5e4522579d-00003-of-00003`

## Chunk Notes: [sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml)

### Purpose
This chunk defines the tail of one metric set and a full `AsyncCompute` OA metric set for `SKLGT3` (Intel Skylake GT3), including counter formulas and hardware register programming (`OA`, `NOA`, `FLEX`) needed to collect those counters.

### Important Symbols / Configuration
- Set metadata:
  - `set name="AsyncCompute"`, `chipset="SKLGT3"`, `symbol_name="AsyncCompute"`, `underscore_name="async_compute"`.
  - `hw_config_guid="9d8e6b6c-c6ec-4591-99b5-7d9983e10d64"`.
  - `mdapi_supported_apis="VK OGL OGL4 OCL MEDIA IO BB"`.
- Counter expression model is stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMUL`).
- Core counters and bases:
  - Time/clock base: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader thread dispatch counts: `Vs/Hs/Ds/Gs/Ps/CsThreads` from `A`-array slots.
  - EU pipeline/activity: `Fpu0Active`, `Fpu1Active`, per-stage variants, `EuThreadOccupancy`, `EuActive`, `EuStall`.
- Key normalization variables:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuCoreClocks`.
- Tail of prior set shows `availability="$SliceMask 1 AND"` and extensive `NOA` + `OA` register sequence before `AsyncCompute`.

### Dependencies
- Depends on OA report field layout (`A n READ`, `B n READ`, `GPU_TIME`, `GPU_CLOCK`) being consistent with programmed registers.
- Depends on platform constants/macros (`$GpuTimestampFrequency`, EU counts, etc.) provided by Mesa Intel perf infrastructure.
- Depends on MDAPI metadata consumers (grouping, usage flags, API filtering).

### Integration Role
- Acts as declarative source for generated/runtime Intel perf query definitions for SKLGT3.
- Bridges raw OA/NOA/FLEX hardware counters to higher-level metrics exposed to tools/profilers.
- `mdapi_group`, `mdapi_usage_flags`, and `mdapi_hw_unit_type` classify counters for UI/reporting pipelines.

### Risks
- Register misprogramming risk: incorrect `OA/FLEX/NOA` values can silently corrupt all derived metrics.
- Formula fragility: divisions by dynamic terms (`$GpuCoreClocks`, EU counts) can produce invalid/unstable values if sampling windows are tiny or zero-like.
- Semantic mismatch risk: names like “Active/Stall/Occupancy” rely on hardware-specific meanings of `A` slots; wrong slot mapping yields plausible but wrong telemetry.
- Availability/feature gating appears in adjacent set (`$SliceMask`); incomplete gating in this set could expose unsupported counters on variant configs.

### Study Notes
- Verify how `A` index assignments are tied to `OA` register config for this set (slot-to-metric mapping path in generator/runtime).
- Compare this `AsyncCompute` set’s lighter OA+FLEX programming with the preceding NOA-heavy set to understand when each config style is required.
- Trace how `mdapi_usage_flags` tiers are consumed by downstream tooling to prioritize which counters appear by default.
