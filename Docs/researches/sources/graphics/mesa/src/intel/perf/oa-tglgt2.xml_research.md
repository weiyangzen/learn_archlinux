# Research: sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml/chunk-dffc8567f390-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml/chunk-dffc8567f390-00002-of-00003_research.md` |
| 3 | 524288-537436 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml/chunk-dffc8567f390-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dffc8567f390-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `00001/00003`)  

### Purpose
Defines Intel Tiger Lake GT2 (`chipset="TGLGT2"`) OA performance metric sets for Mesa’s Intel perf pipeline.  
This chunk shows multiple metric-set definitions combining:
- logical counters (human-facing names, units, equations),
- HW programming blobs (`register_config` blocks for `NOA`, `OA`, `FLEX`),
- MDAPI metadata (groups, tiers, supported APIs, GUIDs).

### Important symbols/configuration
- Root: `<metrics version="1619078711" ...>`.
- Set identity fields: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Repeated baseline counters across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - EU status: `EuActive`, `EuStall`, `EuThreadOccupancy`
  - shader thread dispatch counts (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
- Equation language is stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`) with symbolic vars like:
  - `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$SliceMask`, `$DualSubsliceMask`.
- Counter source channels are indexed banks (`A n`, `B n`, `C n`) mapped by `register_config`.
- Availability gating is common for topology-specific metrics:
  - `availability="$DualSubsliceMask ... AND"`
  - `availability="$SliceMask ... AND"`

### Sets visible in this chunk (partial file view)
- `RenderBasic`
- `ComputeBasic`
- `RenderPipeProfile`
- `HDCAndSF`
- `RasterizerAndPixelBackend`
- `L3_1` to `L3_6`
- start of `Sampler_1` (chunk ends mid-`FLEX` block)

Specialized themes:
- 3D pipeline bottlenecks/stalls (`VfBottleneck`, `VsBottleneck`, `HsStall`, etc.)
- raster/pixel backend readiness and queue pressure
- per-bank L3 input/output readiness (`L30Bank*`)
- sampler dual-subslice input availability
- GTI throughput and queue fullness.

### Dependencies
- Intel OA counter hardware for TGL GT2 register programming (explicit MMIO addresses/values).
- Mesa Intel perf metric loader/evaluator that interprets XML equations and emits counter streams.
- MDAPI conventions for grouping and tooling compatibility (usage tiers, API tags, hardware unit types).

### Integration role
Acts as a declarative hardware profile: Mesa can program OA/NOA/FLEX registers for a selected set, sample raw counters, and compute higher-level metrics used by profiling/debug tools across Vulkan/OpenGL/OpenCL/IO/MEDIA contexts.

### Risks / caveats
- High fragility: wrong register values or equation/channel mismatches silently produce bad metrics.
- Heavy duplication of baseline counters across sets raises maintenance drift risk.
- Availability masks must match real SKU topology; otherwise counters may be exposed but invalid.
- Some formulas divide by time/clock-derived values; bad sampling windows can destabilize percentages.
- This is only chunk 1/3; file completeness, closing tags, and additional sets are not visible here.

### Study notes
- Treat each set as: `metadata + derived counters + register programming recipe`.
- To understand one metric end-to-end, trace:
  1. counter equation tokens (`A/B/C index`),
  2. corresponding `NOA/OA/FLEX` programming in the same set,
  3. mask-based availability and unit/type semantics.
- For comparison work, diff repeated baseline counters first, then focus on set-specific counters/register deltas (that is where profiling intent differs).

### Chunk 2: `chunk-dffc8567f390-00002-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `dffc8567f390-00002-of-00003`)

### Purpose
This chunk defines multiple **OA metric sets** for Intel **Tiger Lake GT2** (`chipset="TGLGT2"`), including `Sampler_2`, `TDL_1..3`, `GpuBusyness`, and `EuActivity1..8`.  
Each `<set>` packages:
- user-visible counters (names, equations, units, API tags),
- hardware programming sequences (`register_config` blocks),
- a GUID (`hw_config_guid`) used to identify the metric set in tooling/MDAPI flows.

### Important symbols and configuration
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
  - EU utilization family (`EuActive`, `EuStall`, `EuThreadOccupancy`)
- Equation DSL uses sources like `A/B/C`, `GPU_TIME`, `GPU_CLOCK`, and ops (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.).
- Availability gating uses bitmasks, e.g. `availability="$DualSubsliceMask ... AND"` for dual-subslice-local counters.
- `register_config` types:
  - `NOA`: long mux/programming streams selecting internal signals,
  - `OA`: counter routing/mask layout,
  - `FLEX`: additional programmable counter selectors.
- `GpuBusyness` adds engine-level busy counters (`RenderBusy`, `ComputeBusy`, `BlitterBusy`, `VeboxBusy`, `Vdbox0/1Busy`, `AnyEngineBusy`).
- `EuActivity*` sets specialize pipeline-level attribution (FPU/EM/Send, stage-specific variants) while reusing common base counters.

### Dependencies
- Depends on Mesa’s Intel OA metric parser/generator and runtime OA query infrastructure.
- Depends on platform constants/macros resolved elsewhere (`$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$DualSubsliceMask`, `$GpuMaxFrequency`).
- Coupled to Intel MDAPI naming/grouping metadata (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`).

### Integration role
- This file is declarative source-of-truth for TGLGT2 perf metric definitions.
- Driver/runtime selects a set by symbol/GUID, programs the listed NOA/OA/FLEX registers, samples OA reports, then computes final metrics via these equations.
- Multiple near-duplicate sets exist to expose different diagnostic views without changing consumer-side formula engine behavior.

### Risks / gotchas
- Very high fragility: wrong register sequence/order can silently invalidate many counters.
- Cross-set copy/paste drift risk (same base counters repeated in many sets).
- Semantic mismatch risk: some descriptions mention “render command streamer” for non-render engines; consumers must trust symbol/equation, not only prose.
- Availability masks must match actual fuse/topology; otherwise per-dualsubslice metrics can read as misleading zeros.
- This chunk ends mid-XML (partial file view), so final set completeness/closing tags are not verifiable here.

### Study notes
- Treat each set as: **(signal programming) + (equation map) + (metadata exposure)**.
- For validation, compare:
  1. `NOA/OA/FLEX` diffs between sibling sets (`EuActivity1..8`, `TDL_1..3`),
  2. equation source slots (`A/B/C index`) against intended metric names,
  3. API exposure differences (`mdapi_supported_apis`) for tooling behavior.

### Chunk 3: `chunk-dffc8567f390-00003-of-00003`

### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `...00003-of-00003`)

**Purpose (from visible slice)**  
This tail chunk defines Intel TGLGT2 OA metric-set data in XML: one partially visible metric set ending, plus a full `Metric set TestOa`. It maps human-facing counters to OA/NOA/FLEX register programming and counter equations used by Mesa Intel perf tooling.

**Important symbols / configuration**
- Metric set metadata:
  - `name="Metric set TestOa"`, `chipset="TGLGT2"`, `symbol_name="TestOa"`, `underscore_name="test_oa"`.
  - `mdapi_supported_apis="VK OGL OCL IO"`.
  - `hw_config_guid="6607f034-d053-40d1-8215-67c07f3041bb"`.
- Core counters in `TestOa`:
  - `GpuTime`: `GPU_TIME 0 READ ... $GpuTimestampFrequency UDIV` (ns conversion).
  - `GpuCoreClocks`: `GPU_CLOCK 0 READ`.
  - `AvgGpuCoreFrequency`: derived from `$GpuCoreClocks` and `$GpuTime`; capped by `$GpuMaxFrequency`.
- Test counters:
  - `Counter0..Counter7` read from `B 0..7`.
  - `Counter8`, `Counter9` read from `C 0..1`, with descriptions indicating expected validation behavior in IOStream/OAG/query modes.
- Register programming blocks:
  - `register_config type="NOA"`: long sequence writing mux/control values via `0x9884/0x9888` and setup registers like `0x0D04`, `0x9840`.
  - `register_config type="OA"`: OA unit control/filter programming (`0xD900`-`0xDC3C` ranges), including masks/compare fields.
  - `register_config type="FLEX"`: per-set FLEX config (`0xE65C = 0xFFFFFFFF` in `TestOa`; earlier set shows two FLEX writes).

**Dependencies**
- Depends on Mesa Intel perf metric XML schema and expression evaluator (`READ`, `UMUL`, `UDIV`, variable refs like `$GpuTimestampFrequency`).
- Hardware-specific dependency on Tiger Lake GT2 OA/NOA/FLEX register interface and counter slots (`B`/`C` domains).
- MDAPI-related metadata suggests interoperability expectations with external profiling ecosystems.

**Integration role**
- Acts as declarative source data for generated/runtime metric definitions: selecting this set should program listed registers, then expose counters with equations/units/semantics to profiling clients.
- `TestOa` appears to be a validation/bring-up-oriented set rather than workload KPI set (explicit “TestCounter*” naming and expected-value notes).

**Risks / correctness concerns**
- Highly brittle to register value mistakes: wrong mux/mask values can silently yield invalid counters.
- Mode-sensitive counters (`Counter8/9`) can confuse users if queried outside expected OA modes.
- Repeated writes to the same NOA address (`0x9888`) imply ordered command stream semantics; reordering or partial application would break behavior.
- Chunk-only visibility: cannot confirm surrounding set names, file-level invariants, or whether shared variables are defined elsewhere.

**Study notes**
- Cross-check these OA/NOA/FLEX tuples against generator scripts or Intel perf docs to understand field meanings, not just raw hex.
- Trace how `B n READ` / `C n READ` indices map to OA report layout in Mesa’s Intel perf code.
- Validate `TestOa` behavior by comparing expected `Counter8/9` values across IOStream, OAG query, and regular query paths.
