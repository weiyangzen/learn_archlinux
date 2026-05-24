# Research: sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml`
Chunk count: 12

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00001-of-00012_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00002-of-00012_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00003-of-00012_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00004-of-00012_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00005-of-00012_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00006-of-00012_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00007-of-00012_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00008-of-00012_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00009-of-00012_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00010-of-00012_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00011-of-00012_research.md` |
| 12 | 2883584-3095134 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml/chunk-10fe78dfb9d4-00012-of-00012_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-10fe78dfb9d4-00001-of-00012`

## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk 1/12, bytes 0–262144)

### Purpose
Defines Intel ARLGT2 OA performance metric sets for Mesa/MDAPI-style GPU profiling.  
This chunk is mostly metric-set declarations plus low-level register programming (`NOA`, `OA`, `FLEX`) that binds symbolic counters to hardware signals.

### Important symbols/configuration
- Top-level: `<metrics version="1729001597">`.
- Per-set identity fields:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `symbol_name`, `underscore_name`, `hw_config_guid`
  - `mdapi_supported_apis` varies by set (`VK OGL OCL IO` or subset).
- Counter model:
  - Core timing counters repeated in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Equation VM uses tokens like `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB` with sources `A/B/C` and vars like `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineThreadsCount`.
  - `availability` gates (example: `$GtSlice*`, `$XeCoreMask`, `$SliceMask ...`) conditionally expose counters by topology.
- Major set families visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `XveActivity`, `GpuBusyness`
  - `HDCAndSF1`, `HDCAndSF2`
  - `L3`
  - `RasterizerAndPixelBackend1`, `RasterizerAndPixelBackend2`
  - `RenderPipeProfile1`, `RenderPipeProfile2`
  - `Sampler` (slice-focused), `TDL1`, `TDL2`, partial `TDL3` (chunk ends mid-set)

### Dependencies
- Hardware-specific OA/NOA/FLEX register interfaces (explicit addresses like `0x00009888`, `0x0000D9xx`, `0x0000E4xx`).
- Mesa Intel perf metric parser/generator and OA query runtime.
- MDAPI metadata consumers (grouping, usage tiers, API tags, unit semantics).

### Integration role
This XML is a declarative source-of-truth for ARLGT2 profiling presets.  
Mesa consumes it to program OA muxes and expose named counters/sets to profiling tools, enabling workload views (render, compute, sampler, L3, pipeline bottlenecks, thread-dispatch readiness).

### Risks / gotchas
- High fragility: equations and register mux programming must stay aligned; small edits can silently corrupt metric meaning.
- Cross-set duplication can drift (`GpuBusy`, shader-thread counters, etc.).
- `availability` masks are topology-dependent; wrong masks cause missing or invalid counters on some SKUs.
- Mixed API support per set may confuse tooling expectations.
- Chunk is incomplete (ends during `TDL3`), so full-set consistency cannot be validated from this excerpt alone.

### Study notes
- Read sets as “profiling lenses” over same OA buffer format.
- Track three layers together: counter equation, availability gate, register config.
- For validation, compare repeated canonical counters (`GpuTime`, `GpuCoreClocks`, `GpuBusy`) across sets, then inspect what each set uniquely muxes.

### Chunk 2: `chunk-10fe78dfb9d4-00002-of-00012`

## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk `00002-of-00012`)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** for Intel GPU performance telemetry. It maps symbolic counters to OA/NOA/FLEX register programming and expression equations, mainly for thread-dispatch, memory/dataport, L3, load-store cache, and SLM profiling.

### Important symbols/configuration
- Metric sets in this chunk include:
  - `TDL4`, `TestOa`, `ComputeOverview`
  - `DataportWrites`, `DataportReads`
  - `L1ProfileSlmBankConflicts`
  - `LoadStoreCacheProfile_XeCore0`, `LoadStoreCacheProfile_XeCore3`
  - `SLMProfile_XeCore0`, `SLMProfile_XeCore3`
  - `Ext1`, `Ext3`, `Ext4`, `Ext5`, partial `Ext6`
- Common set metadata:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - Unique `hw_config_guid` per set
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - Raw reads from OA slots (`A n READ`, `B n READ`, `C n READ`)
  - Arithmetic ops (`UADD`, `UMUL`, `UDIV`, `FDIV`, `FMUL`, `UGT`)
  - Variables/macros (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$SliceTotalCount`, `$GtSlice*XeCore*`)
- Availability gating:
  - Per-core/slice conditions (e.g., `$GtSlice1XeCore3`)
  - Slice-mask bit tests (escaped XML shifts/ands like `&lt;&lt; AND`)
- Register programming blocks:
  - Extensive `register_config type="NOA"` sequences for mux/programming
  - `register_config type="OA"` selector/mask setup
  - Some sets also use `register_config type="FLEX"`

### Dependencies
- Depends on Mesa Intel perf metric ingestion for:
  - XML parsing
  - equation evaluation
  - register programming upload for OA streams/queries
- Depends on ARLGT2 hardware counter layout and correct NOA/OA register semantics.
- MDAPI-facing fields (`mdapi_group`, `mdapi_usage_flags`, hw unit type) suggest downstream tooling/UI grouping dependencies.

### Integration role
- Provides **hardware-specific metric recipes** used by Intel perf query paths.
- Supports both:
  - general overview sets (`ComputeOverview`)
  - focused diagnostic sets (`Dataport*`, `L1Profile*`, `SLMProfile`, `Ext*`)
  - validation/test instrumentation (`TestOa`)
- Enables per-XeCore/per-slice visibility by duplicating sets with different availability/register mappings.

### Risks / caveats
- High copy-paste volume across XeCore variants increases drift risk (formula/register mismatch between `_XeCore0` and `_XeCore3` versions).
- Availability masks and slice/core selectors are easy to misconfigure; wrong gating can silently report invalid counters.
- Unit interpretation needs care:
  - several “BW” counters divide bytes by `GpuTime`; scaling conventions (ns->GB/s) are implicit in ecosystem, not obvious in formula text alone.
- NOA/OA programming is brittle; small register sequence changes can invalidate entire set behavior.
- Chunk is partial and starts/ends mid-structure, so full cross-set consistency can’t be confirmed here.

### Study notes
- Treat each set as: **metadata + equations + register programming**; all three must align.
- `TestOa` is useful as a sanity/reference set for expected fixed values in specific query modes.
- For future review, compare duplicated families (`LoadStoreCacheProfile_*`, `SLMProfile_*`) with a diff tool to catch unintended divergence.
- Next chunk likely continues `Ext6` NOA sequence (truncated here), so this section is not a complete set definition.

### Chunk 3: `chunk-10fe78dfb9d4-00003-of-00012`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk-10fe78dfb9d4-00003-of-00012)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** (`Ext7` through `Ext29`, partial) used by Intel/Mesa performance collection. Each `<set>` bundles:
- Counter metadata (name, units, equations, availability)
- Low-level `NOA` register programming sequences
- `OA` register setup for report formatting/filtering

### Important symbols/configuration
- Common set attributes repeated:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - per-set `hw_config_guid` (unique identifier)
- Baseline counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - Raw reads: `B n READ`, `C n READ`
  - Arithmetic: `UADD`, `FADD`, `UMUL`, `UDIV`, `FDIV`
  - Normalization to percent via `$GpuCoreClocks`
- Availability gating:
  - Bank-level: `$SliceMask ...`
  - XeCore-level: `$GtSlice0XeCore*`, `$GtSlice1XeCore*`
- Register programming patterns:
  - Heavy use of `NOA` writes to `0x00009884/0x00009888` (+ `0x00000D04`)
  - `OA` control at `0x0000D900+`; some sets add masks at `0xD940..0xD97C`
  - Some sets switch `D904/D914` to `0xF0800000` (more selective OA mux behavior)

### Functional coverage seen in this chunk
- L3 bank metrics: sampler/icache/color/z/dataport access/hit/busy/stall/superq/input/output
- XeCore Load/Store Cache metrics:
  - input/output ready
  - access/hit
  - L3 read/write
  - partial write count
- Split-by-slice design:
  - slice0 sets (e.g., `Ext17`, `Ext21`, `Ext23`, `Ext28`)
  - slice1 mirror sets (e.g., `Ext18`, `Ext22`, `Ext24`, `Ext29`)

### Dependencies and integration role
- Depends on Mesa Intel perf metric parser/generator understanding this XML schema and equation DSL.
- Depends on runtime symbols/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/xe-core availability flags).
- Integrates as hardware-specific metric definitions consumed by OA query infrastructure and MDAPI-compatible tooling.

### Risks
- **High brittleness**: register sequences are long and opaque; one wrong value can invalidate a set.
- **Symmetry drift risk**: paired sets (slice0 vs slice1, bank0-3 vs bank4-7) can silently diverge.
- **Equation/channel mismatch risk**: counter label may not match `B/C` source lane if edited incorrectly.
- **Partial-view risk**: chunk starts/ends mid-XML (start is mid-register list; end truncates `Ext29`), so completeness cannot be verified here.

### Study notes
- Validate mirrored pairs together:
  - `Ext13/Ext14`, `Ext15/Ext16`, `Ext17/Ext18`, `Ext21/Ext22`, `Ext23/Ext24`, `Ext28/Ext29`
- For review/maintenance, check three layers per counter:
  1. Counter name/description
  2. Equation lane mapping (`B/C` indices)
  3. Matching `NOA` mux setup in same set
- Track sets with extended OA masks (`D940+`) separately; they likely rely on stricter OA bitfield filtering than default sets.

### Chunk 4: `chunk-10fe78dfb9d4-00004-of-00012`

### CHUNK Notes: `chunk-10fe78dfb9d4-00004-of-00012` ([oa-arlgt2.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml))

- **Purpose:** This chunk defines many ARLGT2 OA metric sets (`Ext31` through at least `Ext76`) for Intel GPU performance collection, each combining counter formulas plus low-level `NOA`/`OA` register programming.
- **Core repeated symbols:** Almost every set includes `GpuTime`, `GpuCoreClocks`, and `AvgGpuCoreFrequency`, then adds a focused micro-metric family.
- **Metric families seen:**  
  - XVE Load/Store Cache traffic: read, write, fence, atomic, register request/response counts.  
  - XVE SLM traffic: read, write, fence, atomic counts.  
  - Dataport pressure: `DATAPORT_INPUT_AVAILABLE_XECORE*` as `% of GPU core clocks`.
- **Counter math pattern:** Equations mostly sum OA accumulator lanes (`B n READ` / `C n READ` + `UADD`) with per-XeCore `availability` gates like `$GtSlice0XeCore0` … `$GtSlice1XeCore3`.
- **Configuration pattern:** Each set has `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, and a unique `hw_config_guid`.
- **Register programming pattern:**  
  - `register_config type="NOA"` uses dense sequences to mux/select signals.  
  - `register_config type="OA"` sets OA control/mask registers (`0xD900+`, `0xD940+`) that determine which counters are captured.
- **Dependencies:** This XML depends on Mesa Intel perf/OA infrastructure that parses set metadata, programs OA/NOA registers, evaluates equations, and exposes results to MDAPI-style tooling.
- **Integration role:** These sets are selectable hardware configs used by runtime profiling paths (graphics/compute APIs listed in metadata), enabling targeted diagnosis per XeCore slice/subslice.
- **Risks:** High copy/paste density and near-duplicate sets make mapping errors likely (wrong `B/C` lanes, wrong `availability`, or mismatched register masks); subtle mistakes would silently skew metrics.
- **Chunk boundary note:** The chunk starts/ends mid-stream (begins inside prior register list and truncates `Ext76` NOA block), so full validation requires adjacent chunks for complete set closure and consistency checks.
- **Study notes:** Best review strategy is diff-by-family (`Ext31/32`, `35/36`, `43/44/...`) and verify three alignments per set: metric name ↔ equation lanes ↔ slice/core availability, then confirm OA mask block matches intended number/type of counters.

### Chunk 5: `chunk-10fe78dfb9d4-00005-of-00012`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk-10fe78dfb9d4-00005-of-00012)

### Purpose
This chunk defines a large run of Intel ARLGT2 OA metric `set` blocks (roughly `Ext77` through `Ext103`, with the chunk ending mid-`Ext103`).  
Each `set` packages:
- metric/counter definitions (names, equations, units, availability)
- hardware programming sequences (`register_config` for `NOA` and `OA`)
- metadata (`hw_config_guid`, `oa_format`, API tags)

### Important symbols/configuration
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ...`)
  - `GpuCoreClocks` (`GPU_CLOCK ...`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks ... $GpuTime UDIV`)
- Per-XeCore counters use operand banks like `B n READ` and `C n READ`, with arithmetic ops (`UADD`, `UMUL`, `FDIV`, `FADD`).
- Availability gating is explicit per core/slice:
  - `$GtSlice0XeCore0..3`
  - `$GtSlice1XeCore0..3`
- `OA` format is consistently `256B_GENERIC_NOA16`; APIs listed as `VK OGL OCL IO`.
- Register programming pattern is consistent:
  - `NOA` writes centered on `0x00009884/0x00009888` (+ setup at `0x00000D04`)
  - `OA` writes centered on `0x0000D9xx` / `0x0000DC40` / `0x0000DD40` / `0x00002B2C`
  - set-specific OA mux masks in `0xD940..0xD97C` where present.

### Metric families seen in this chunk
- Dataport readiness (`DATAPORT_OUTPUT_READY_*`)
- Dataport byte read/write (`DATAPORT_BYTE_READ_*`, `DATAPORT_BYTE_WRITE_*`)
- Dataport texture cache access/hit
- XVE dataport message classes: read/write/atomic
- XVE dataport register request/response counts
- Sampler signals: output ready, memory latency stall, input available, texture cache access/miss
- Thread dispatch stall/input-available

### Dependencies
- Depends on Mesa Intel perf metric XML pipeline (parser/codegen/runtime loader for OA sets).
- Depends on Intel OA/NOA hardware register semantics and ARLGT2 counter routing.
- Depends on MDAPI naming/metadata conventions (`mdapi_group`, `mdapi_usage_flags`, units/types).

### Integration role
This chunk is part of the hardware metric catalog used by Intel perf tooling/runtime to:
1. program OA/NOA multiplexers for a selected metric set,
2. collect OA reports,
3. derive user-facing counters via equation DSL.

### Risks / review points
- High copy-paste sensitivity: many mirrored slice/core sets differ only by bank/index mapping.
- Potential type consistency issues: similar “response count” counters sometimes use `uint64` vs `float`.
- Equation/index mapping errors are easy to introduce (e.g., swapped `B`/`C` lanes across slice0 vs slice1).
- Chunk is partial (starts/ends mid-structure), so completeness/closure of `Ext103` cannot be validated here.

### Study notes
- Best way to audit is by pairwise diff of mirrored sets (`slice0` vs `slice1`, read vs write vs atomic variants).
- Validate that OA mux masks (`D940+`) align with the number/order of equations consuming `B`/`C` lanes.
- Track each `hw_config_guid` as a stable identifier for external tooling compatibility.

### Chunk 6: `chunk-10fe78dfb9d4-00006-of-00012`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (bytes `1310720-1572864`)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** (`Ext104` through `Ext127`, plus tail of a prior set), mapping raw OA/NOA hardware signals into named counters for Intel GPU performance analysis.

### Important symbols and configuration
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter equation DSL patterns:
  - Raw reads: `B n READ`, `C n READ`
  - Derived ratios: `... 100 UMUL $GpuCoreClocks FDIV`
  - Aggregations: `UADD`
- Availability gating:
  - Per Xe core: `$GtSlice{0|1}XeCore{0..7}`
  - Per slice: `$GtSlice0`, `$GtSlice1`
  - L3-node mask gating: `$SliceMask ... << AND`
- Set metadata is consistent and important:
  - `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`
  - Per-set unique `hw_config_guid`
- Each set contains two programming blocks:
  - `<register_config type="NOA">` with many `0x00009888` payload writes (signal mux/programming)
  - `<register_config type="OA">` with OA mux/mask registers (`0xD900+`, `0xD940+`, etc.)

### What this chunk measures (by set families)
- **Ext104–Ext111**: async/task thread exit and threadgroup counters across Xe cores/slices.
- **Ext113–Ext114**: thread dispatch activity (PS and queue0/queue1) per Xe core.
- **Ext116–Ext117**: threadgroup dispatch resource stalls per Xe core.
- **Ext118–Ext123**: AMFS, render cache/L3 node behavior, pixel backend/cache latency.
- **Ext120–Ext121**: pixel post-process input availability per Xe core.
- **Ext124–Ext125**: geometry/vertex/clipper/PS pipeline readiness and counts by slice.
- **Ext126–Ext127**: stripsfan/rasterizer/clipper transaction and cull metrics by slice.
- Tail from prior set includes sampler texture cache access/miss counters by Xe core.

### Dependencies and integration role
- Depends on Mesa Intel perf metric tooling that parses XML sets, equations, availability expressions, and register blobs.
- Integrates with OA query selection/runtime programming: chosen `ExtNNN` set drives hardware mux config and output decoding.
- MDAPI-facing metadata (`mdapi_group`, usage flags, unit types) suggests downstream tooling compatibility expectations.

### Risks / review focus
- High copy-paste risk across mirrored slice/core sets (index swaps in `B/C` lanes and availability masks can silently miswire counters).
- `hw_config_guid` uniqueness is critical; collisions would break set identity.
- Equation denominator safety: frequency/utilization counters divide by `$GpuTime` or `$GpuCoreClocks`; zero-window handling must be verified in consumer code.
- OA/NOA register tables are opaque bitfields; small errors can invalidate an entire set.
- Chunk ends mid-`Ext127`, so full set completeness must be checked against adjacent chunks.

### Study notes
- Validate mirrored sets in pairs (`slice0` vs `slice1`) to catch lane/index inversion.
- Cross-check `availability` predicates against counter names (`XecoreN`, `SliceN`, `L3nodeN`).
- When debugging bad metrics, start with OA register masks (`0xD940+`) and then NOA mux writes (`0x09888`) for the affected `ExtNNN`.

### Chunk 7: `chunk-10fe78dfb9d4-00007-of-00012`

## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (CHUNK `chunk-10fe78dfb9d4-00007-of-00012`)

**Purpose**
- Defines ARLGT2 OA/NOA performance metric sets (`Ext128` through `Ext163` visible here) for Mesa Intel perf.
- Encodes how raw OA report slots (`A/B/C ... READ`) map to derived counters via equation DSL (`UADD`, `UMUL`, `FDIV`), plus hardware register programming needed to collect them.

**Important symbols/configuration**
- Common baseline counters repeated in each set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Per-set identity and integration keys: `name="ExtNNN"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ARLGT2"`.
- Common metadata: `mdapi_supported_apis="VK OGL OCL IO"`, `oa_format="256B_GENERIC_NOA16"`.
- Availability gates used heavily: `$GtSlice0`, `$GtSlice1`, `$GtSlice*XeCore*`.
- Register programming blocks:
  - `register_config type="NOA"`: long sequences on `0x9884/0x9888` plus setup/teardown writes.
  - `register_config type="OA"`: mux/control writes around `0xD900` family and sometimes `0xD940+` pairs.

**Counter families visible in this chunk**
- `Ext128-129`: URB read/write/cross-slice read (slice0 vs slice1 variants).
- `Ext130-133`: `EARLY_DEPTH_STENCIL_TEST_FAIL_P_ZPIPE{0..3}`.
- `Ext134-141`: HiZ ambiguous counters (`AMBIG_NP` and `AMBIG_P`) across zpipes/slices.
- `Ext142-149`: HiZ fail counters (`FAIL_NP`, `FAIL_P`) across zpipes/slices.
- `Ext150-153`: HiZ pass counters (`PASS_P`) across zpipes/slices.
- `Ext154`: HiZ/IZ subspan latency FIFO-full and IZ output-ready percentages for zpipe0..3.
- `Ext155`: command parser engine busy percentages and dispatch/draw/flush event counts.
- `Ext158`: RT input message and traversal input ray counts per XeCore0..7.
- `Ext159-160`: RT closest-hit thread ray dispatch counts (slice0 then slice1 XeCores).
- `Ext161-162`: RT miss-thread ray dispatch counts (slice0 then slice1 XeCores).
- `Ext163` begins RT any-hit dispatch (truncated in this chunk).

**Dependencies and integration role**
- Depends on Intel OA hardware report layout and NOA mux programming semantics.
- Consumed by Mesa Intel perf metric generation/runtime (XML-driven metric definitions).
- Designed for MDAPI-style exposure (groups, usage flags, hw unit types), enabling tools/profilers to query consistent metric sets per chipset.

**Risks / review hotspots**
- High copy/paste risk: many near-identical sets differ by tiny address/value/equation changes.
- Slice/pipe remapping errors are easy to introduce (`B` vs `C` slots swap patterns across slice0/slice1 variants).
- Throughput counters labeled `bytes` are weighted bucket sums; semantic interpretation should be validated against HW spec.
- This chunk is partial (starts mid-set and ends mid-`Ext163`), so full set completeness/cross-file consistency cannot be confirmed here.

**Study notes**
- Validate symmetry by pairing slice0/slice1 sets and zpipe0..3 variants.
- Track each metric family by `Ext` range; this file is effectively a catalog of small, specialized OA profiles.
- When auditing changes, diff both `equation` and `NOA/OA` register blocks together; either side alone is insufficient.

### Chunk 8: `chunk-10fe78dfb9d4-00008-of-00012`

## Chunk `chunk-10fe78dfb9d4-00008-of-00012` — `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml`

### Purpose
This chunk defines a large block of ARLGT2 OA metric sets (`Ext164` through partial `Ext185`) for Intel GPU performance telemetry, mainly for ray-tracing and XVE pipeline diagnostics. It encodes both counter formulas and the low-level NOA/OA register programming needed to expose those counters.

### Important symbols and configuration
- Repeated baseline counters in every set:
  - `GpuTime` (`GPU_TIME` + `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks / GpuTime`)
- Set metadata pattern:
  - `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Counter equation style:
  - Raw mux reads from `B n READ` / `C n READ`.
  - Aggregations via `UADD`.
  - Percent metrics via `... 100 UMUL $GpuCoreClocks FDIV`.
- Availability gating:
  - Per-XeCore guards like `$GtSlice0XeCore0` … `$GtSlice1XeCore3`.
  - Slice mask gating appears for L3 node counters (`$SliceMask ... AND`).
- Register programming structure:
  - `register_config type="NOA"` heavily writes `0x00009888` with selector/state via `0x00009884`.
  - `register_config type="OA"` programs OA mux/filter addresses (`0xD900+`, `0xD940+` masks).

### Metric families seen in this chunk
- `Ext164–Ext168`: RT dispatch counters (Any Hit, Intersection, Callable) split across slice0/slice1 XeCores.
- `Ext169–Ext170`: RT traversal output ray count (slice0/slice1 variants).
- `Ext171–Ext172`: RT quad-test, transform counts, request-collision, message-stall percentages.
- `Ext173–Ext180`: Per-core XVE stall reason breakdown (`ALUWR`, `BARRIER`, `INSTFETCH`, `OTHER`, `SBID`, `SHARED_FUNCTION_ACCESS_HOLD`, `CONTROL`, `SENDWR`) for XeCore0..7.
- `Ext181–Ext182`: `XVE_INST_ISSUED_ALL` aggregations for subsets of XeCores.
- `Ext183–Ext184`: `XVE_STALL_PIPESTALL`, `XVE_INST_ISSUED_ALL`, plus render cache alloc counters for `L3NODE0/1`.
- `Ext185`: only beginning is visible (chunk ends mid-definition).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA infrastructure that parses XML sets, programs OA/NOA registers, and evaluates equations.
- Designed for MDAPI-compatible tooling and driver-side OA stream collection.
- Integrates as chipset-specific metric catalog entries; each `ExtNNN` is a selectable query profile with a fixed hardware register recipe.

### Risks and correctness concerns
- High copy/paste density across near-identical sets increases risk of per-core miswiring (wrong `B/C` index, wrong availability, wrong mux literal).
- NOA/OA register literals are hardware-fragile; small bitmask differences can silently produce wrong metrics.
- Percent metrics normalized by `$GpuCoreClocks` are sensitive when clock deltas are very low (short/idle captures can amplify noise).
- Chunk is partial (starts/ends mid-set), so cross-set consistency must be verified in adjacent chunks.

### Study notes
- Read these sets as paired templates: slice0 (`XeCore0-3`) and slice1 (`XeCore4-7`) with mirrored equations and shifted mux programming.
- For validation, trace one metric end-to-end:
  - counter equation slot (`B/C index`) -> NOA `0x9888` programming lines -> OA mask block.
- Pay attention to `OA` mask differences between RT-focused sets and XVE-focused sets; those indicate different multiplexing layouts.

### Chunk 9: `chunk-10fe78dfb9d4-00009-of-00012`

## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (CHUNK: `chunk-10fe78dfb9d4-00009-of-00012`)

### Purpose
This chunk defines many **ARLGT2 OA metric sets** (`<set name="Ext186"...>` through `Ext216`, and start of `Ext220`) for Intel GPU performance telemetry.  
Each set combines:
- metric metadata (`symbol_name`, `hw_config_guid`, `oa_format`)
- counter formulas (`equation`, `availability`, units/types)
- low-level programming sequences (`register_config type="NOA"` and `"OA"`).

### Important symbols and configuration patterns
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME` scaled by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Metric families in this chunk:
  - RT load/store message counters (read/write) per XeCore
  - Pixel post-process input availability (Cpipe0..3)
  - RT input/traversal/internal/instance/procedural/quad-leaf node ray counts
  - XVE execution/dispatch metrics (`XVE_MULTIPLE_PIPE_ACTIVE`, `GPGPU_DISPATCH`)
  - SLM access counters by bank (`BANK0`/`BANK1`) and XeCore
  - GPU memory L3 write counters (`SQIDI0`, `SQIDI1`)
- Availability gating is explicit and granular:
  - `$GtSlice0XeCore0..3`, `$GtSlice1XeCore0..3`, `$GtSlice0/$GtSlice1`
- Equation DSL patterns:
  - `B n READ`, `C n READ`, `UADD`, `USUB`, `FDIV`, `UMUL`
  - Percent metrics normalize by `$GpuCoreClocks` and scale by `100`.
- Register programming patterns:
  - NOA mux programming heavily uses `0x00009884`/`0x00009888` plus control writes.
  - OA layout setup uses `0x0000D900+` block (`D904`, `D914`, `D940...D97C` masks/selectors).
  - `oa_format` is consistently `256B_GENERIC_NOA16`.

### Dependencies and integration role
- Depends on Mesa Intel perf infrastructure that parses OA XML and materializes metric sets for OA collection/reporting.
- Tied to ARLGT2 hardware topology and muxing; `hw_config_guid` identifies each set for selection/compatibility.
- `mdapi_*` metadata indicates intended grouping/usage/API exposure for tooling layers.

### Risks and correctness concerns
- High copy/paste risk across near-duplicate per-slice/per-xecore sets (wrong `availability`, swapped B/C lanes, wrong register values).
- Counter lane ordering is non-uniform in places (e.g., some XeCore mappings reverse or reorder channels); may be intentional but easy to regress.
- NOA/OA register sequences are opaque and fragile; a single hex typo can silently misprogram a set.
- This chunk is partial (starts mid-element, ends mid-`Ext220`), so full-set validation requires adjacent chunks.

### Study notes
- Treat each `Ext###` as an independent metric-programming bundle keyed by `hw_config_guid`.
- For review, compare paired slice variants (`slice0` vs `slice1`) to confirm only expected lane/address deltas.
- Prioritize verifying:
  - `equation` channel mapping vs `availability`
  - OA mask/select registers (`D940..D97C`) vs number/type of counters
  - consistency of shared baseline counters across all sets.

### Chunk 10: `chunk-10fe78dfb9d4-00010-of-00012`

### Chunk `chunk-10fe78dfb9d4-00010-of-00012` (`sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml`)

**Purpose**
This chunk defines many ARLGT2 OA metric `set`s (`Ext223` through `Ext511`, partial) for Intel Mesa perf queries. Each set packages counters plus low-level `NOA`/`OA` register programming so the driver can collect a specific metric family.

**Important symbols/configuration**
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`, capped by `$GpuMaxFrequency`)
- Per-set identity/config:
  - `chipset="ARLGT2"`, unique `symbol_name`/`underscore_name` (`Ext###`), `hw_config_guid`.
  - `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter families present in this chunk:
  - Ray tracing BVH cache misses per XE core.
  - Load/store cache bank access counts.
  - Pixel 2x2 lit post-rasterizer (early/late depth, slice0/slice1).
  - SLM bank conflict counts.
  - L3 miss per bank (`L3bank0..7`) with `$SliceMask` availability gating.
  - AMFS L3 writes and XVE dataport fence message counts.
  - GPU memory L3 read SQIDI counters.
  - Async GPGPU threadgroup counts.
  - ICache hit/miss counters for bank0..bank3 across XE cores.
  - SLM byte read counters (bank0/bank1 variants).
- Register programming structure:
  - Large `register_config type="NOA"` sequences centered on `0x00009884/0x00009888`.
  - `register_config type="OA"` block per set, usually common base registers; some sets add extra OA mux/mask registers (`0xD940+`, `0xD90C/0xD908`, etc.).

**Dependencies**
- Depends on Mesa OA equation interpreter tokens (`READ`, `UADD`, `UMUL`, `UDIV`, shifts/bit ops).
- Depends on runtime variables/macros like `$GtSlice*`, `$GtSlice*XeCore*`, `$SliceMask`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
- Depends on ARLGT2 hardware register interface and MDAPI grouping metadata.

**Integration role**
These sets are declarative inputs consumed by Intel perf infrastructure to expose selectable metric sets to profiling tools/APIs. They map high-level counter names to exact hardware mux/select/register setups and derived equations.

**Risks**
- High fragility: tiny register-value mistakes can silently produce wrong metrics.
- Many near-duplicate sets (bank/slice/core variants) increase copy/paste drift risk.
- Availability gating must match hardware topology; wrong predicates can expose invalid counters.
- Counter equations that bit-pack values (weighted sums) are hard to audit and easy to misread.

**Study notes**
- Treat sets in pairs/groups (e.g., slice0 vs slice1, bank0..bank3) and diff only selector deltas.
- Verify invariants first: baseline GPU counters/equations and OA base registers.
- For audit/debug, trace one full family end-to-end (counter equation -> NOA writes -> OA masks) before checking sibling sets.
- Chunk starts/ends mid-file (begins after prior set, ends inside `Ext511`), so complete validation needs adjacent chunks.

### Chunk 11: `chunk-10fe78dfb9d4-00011-of-00012`

## CHUNK `chunk-10fe78dfb9d4-00011-of-00012` — `oa-arlgt2.xml` (partial)

### Purpose
This chunk defines many ARLGT2 OA metric `set`s (`Ext512` onward, ending mid-`Ext581`) for Intel Mesa performance queries.  
Each set packages:
- counter metadata and equations
- NOA register programming
- OA register mux/config state

### Important symbols and configuration
- Common set metadata repeats: `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter families in this chunk:
  - `SLM_BYTE_READ_*` / `SLM_BYTE_WRITE_*` per bank and XeCore
  - `LOAD_STORE_CACHE_BYTE_READ_*` / `...WRITE_*` (excluding SLM)
  - `XVE_INST_EXECUTED_*` (predication, nondivergent, barrier, bitconv) for slice0 and slice1 XeCores
  - `EARLY_DEPTH_STENCIL_TEST_FAIL_NP_ZPIPE0` (`Ext580`)
- Availability gating is explicit via symbols like `$GtSlice0XeCore0`, `$GtSlice1XeCore3`, `$GtSlice0`.
- Equation DSL uses weighted bitfield accumulation (`READ`, `UMUL`, `UADD`) over `B`/`C` lanes.
- NOA programming pattern is consistent:
  - setup via `0x00000D04`, selector writes to `0x00009884`, payload stream through `0x00009888`
  - teardown/commit style tail includes `... 0x76010002`
- OA config mostly stable (`D900/D904/D910/D914/D920/DC40/DD40/2B2C`), with notable per-set overrides:
  - `Ext580` uses distinct OA masks (`D904=0xF0800000`, `D914=0x10800000`) and extra `D940..D964` entries.

### Dependencies and integration role
- Depends on Mesa Intel perf metric infrastructure that parses this XML into runtime query configurations.
- Depends on MDAPI naming/schema fields (`mdapi_group`, `mdapi_usage_flags`, units/types).
- Hardware-coupled to ARLGT2 register layouts and mux semantics; these sets are integration points between user-facing counters and low-level OA/NOA programming.

### Risks
- High copy/paste density across XeCore/bank variants increases risk of lane/mask misalignment.
- Small mask/value differences (`AAAA` vs `FFFF`, `FFF0`, etc.) are easy to regress and hard to review manually.
- Partial chunk boundaries (starts/ends mid-content) limit validation of cross-set consistency.
- Specialized OA overrides (e.g., `Ext580`) are outliers and likely fragile if generalized tooling assumes uniform OA layout.

### Study notes
- Structure is highly templated: same logical metric repeated across XeCore indices and slices with lane remapping.
- `Ext572` and `Ext573` look like paired slice0/slice1 VectorEngine instruction metrics with mirrored availability and channel mapping.
- `Ext580` is a different class (depth/stencil pipeline) and is useful as a reference for non-templated OA register programming.
- Chunk ends inside `Ext581`, so full definition and follow-on sets must be checked in the next chunk.

### Chunk 12: `chunk-10fe78dfb9d4-00012-of-00012`

## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk `10fe78dfb9d4-00012-of-00012`)

### Purpose
- Tail of the ARLGT2 OA metric definition file, mostly adding late-stage metric `set`s (`Ext582`…`Ext1010`, `MediaSet1`, `MediaSet2`, `TestOam`).
- Defines counter schemas and hardware programming blobs (`register_config`) for graphics, vector engine, media engines, and test validation paths.

### Important symbols/configuration
- Repeated baseline counters in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Metric set metadata drives runtime selection: `chipset="ARLGT2"`, `oa_format` (`256B_GENERIC_NOA16` vs `128B_MPEC8_NOA16`), and unique `hw_config_guid`.
- Counter equations use a stack/RPN-style DSL (`READ`, `UMUL`, `UDIV`, `FDIV`) over OA slots (`A/B/C` indices) and shared variables (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`).
- Availability gating appears in places (`$GtSlice*`, `$GtSlice*XeCore*`) to bind counters to specific slices/Xe cores.
- Register programming types used:
- `OA`: OA mux/select programming.
- `NOA`: additional observability routing (heavy in some sets like `Ext604`, `TestOam`).
- `FLEX`: extra programmable counter routing for specialized sets (`Ext1000+`).

### Integration role
- Supplies the declarative source consumed by Intel/Mesa perf metric tooling to generate runtime metric catalogs for ARLGT2.
- `mdapi_*` fields (`group`, `usage_flags`, `supported_apis`) map counters to API-visible metric groups and expected usage tiers.
- Media-specific sets (`MediaSet1/2`) switch to media OA format and program media register space (`0x00393xxx`) for VDBOX/VEBOX/GSC visibility.

### Dependencies
- Depends on upstream/shared symbol definitions not in this chunk (`$GpuMaxFrequency`, `$GpuTimestampFrequency`, availability macros).
- Depends on hardware-specific OA/NOA/FLEX register semantics and stable counter-slot mapping.
- Depends on MDAPI/Mesa parser compatibility with equation DSL and metadata fields.

### Risks and correctness hotspots
- High copy/paste density across `Ext1000+` sets increases risk of slot miswiring (same `A n READ` reused across different semantic names).
- Alias naming mismatch is intentional but easy to misread (e.g., `FS` descriptions mapped to `*_PS` symbols).
- Mixed data semantics need care: percent metrics derive from cycle counters normalized by `$GpuCoreClocks`; wrong denominator silently skews results.
- One suspicious entry in this chunk: `XVE_ACTIVE_CYCLES_HS` has `data_type="uint64"`/`units="events"` but `max_equation="100"` (likely inconsistent with neighboring cycle counters).
- `TestOam` includes synthetic/test counters and mixed VISA/MPEC paths; accidental exposure in production workflows could confuse analysis.
- Media and render sets use different OA formats/register spaces; wrong set selection would produce invalid readings.

### Study notes
- Read this region as families:
- `Ext582/583`: depth-stencil fail per ZPIPE slice variants.
- `Ext604`: per-XeCore threadgroup dispatch queue activity with extensive NOA programming.
- `Ext1000–1007`: VectorEngine breakdowns by pipeline, shader stage, RT subtype, stall/active/send, and datatype utilization.
- `Ext1010`: raster/sampler/output-merger pixel flow counters.
- `MediaSet1/2`: media request/busy counters.
- `TestOam`: validation harness set.
- For auditing, validate triplets per metric family: raw event counter, utilization/percent form, and matching FLEX/OA programming in the same set.
