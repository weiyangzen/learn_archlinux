# Research: sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00016-of-00017_research.md` |
| 17 | 4194304-4281102 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml/chunk-63924497fb1c-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-63924497fb1c-00001-of-00017`

## `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00001/00017`, bytes `0-262144`)

### Purpose
Defines Intel OA performance metric sets for chipset `ACMGT1` in Mesa.  
Each `<set>` packages:
- human-facing counters (`name`, `description`, units, usage tiers),
- counter math (`equation` DSL),
- hardware programming blobs (`register_config` for `NOA`, `OA`, `FLEX`),
so tools/drivers can configure OA streams and compute derived metrics.

### Important Symbols / Configuration
- Top-level: `metrics version="1664349503"`.
- Set identity fields: `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`.
- Equation DSL primitives observed:
  - sources: `GPU_TIME`, `GPU_CLOCK`, `A/B/C <idx> READ`
  - ops: `UADD`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, `FMUL`
  - variable refs: `$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineThreadsCount`, etc.
- Availability gating:
  - per-subslice flags like `$GtSlice2XeCore0`, `$GtSlice3XeCore3` for conditional counters.
- Diagnostic metadata:
  - `mdapi_group`, `mdapi_usage_flags` (Tier1..Tier4), optional `low_watermark` / `high_watermark`.

### Metric Sets Seen In This Chunk
- `RenderBasic` (render overview, sampler/memory throughput, bottleneck indicators)
- `ComputeBasic` (compute-focused EU pipeline and IPC style counters)
- `ThreadsAndRast1..4` (thread dispatch + raster/depth fail variants)
- `AsyncCompute` (separates sync/async CS activity)
- `XveActivity1` (stage-specific XVE FPU/EM/Send activity)
- `GpuBusyness` (engine/ring busy breakdown: render, compute engines, blitter, media)
- `RenderPipeProfile1` / `RenderPipeProfile2` (3D pipeline bottleneck/stall profiling)
- `L3` (per-bank input/output readiness)
- `Sampler` (`Sampler_Slice23`, per Xe-core sampler input/output readiness)
- `HDCAndSF1` (non-sampler shader/L3 stall counters; chunk ends mid-definition)

### Dependencies / Consumers
- Consumed by Mesa Intel perf/OA infrastructure and MDAPI-style tooling.
- Depends on chipset-specific OA/NOA/FLEX register semantics and counter slot mappings (`A/B/C` indices).
- Depends on runtime platform constants (`$GpuMaxFrequency`, core/thread counts, slice/core availability flags).

### Integration Role
Acts as declarative hardware-performance schema:
1. Driver programs OA/NOA/FLEX registers per set.
2. OA reports raw counter streams.
3. Equations translate raw slots into stable named metrics for profilers/telemetry.

### Risks / Maintenance Concerns
- Very high manual-edit risk: long hex register sequences and repeated near-duplicate blocks.
- Counter-slot drift risk: wrong `A/B/C idx` silently corrupts derived metrics.
- Duplicate set names (`Render Metrics for 3D Pipeline Profile`) with different symbols require consumer disambiguation by `symbol_name`/GUID.
- Availability-gated counters can produce sparse/absent data if platform flags mismatch.
- This chunk is partial (cuts off inside `HDCAndSF1` `NOA` config), so set completeness cannot be validated here.

### Study Notes
- Best mental model: this is a generated spec, not hand-authored logic.
- Read per set in this order: identity → counters/equations → `register_config` payload.
- When validating, cross-check:
  - equation operands vs. configured slots,
  - `hw_config_guid` uniqueness,
  - `mdapi_usage_flags`/groups consistency across related sets.

### Chunk 2: `chunk-63924497fb1c-00002-of-00017`

## `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00002/00017`)

### Purpose
This chunk defines multiple **ACMGT1 OA metric sets** and their programming payloads (`register_config`), mapping raw OA/NOA/FLEX counters into named performance metrics for Intel GPU profiling.

### Important symbols and configuration
- Repeated baseline counters in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, often `GpuBusy`.
- Metric-set families visible here:
  - `HDCAndSF2`: geometry/data-ready + GT request queue fullness (`SQ20/SQ30`).
  - `RasterizerAndPixelBackend1/2`: slice-specific rasterizer/depth/color-pipe readiness.
  - `TDL1`–`TDL4`: thread-dispatcher readiness breakdowns (PS vs non-PS, per slice/XeCore/port).
  - `TestOa`: validation/test counters (`Counter0..9`) for query/stream correctness checks.
  - `ComputeOverview`: high-level compute/memory/vector-engine utilization and throughput.
  - `L1ProfileReads_*`, `L1ProfileSlmBankConflicts_*`, start of `L1ProfileWrites_*`: per-XeCore L1/SLM profiling variants.
- Equations use a stack/RPN-style expression language (`READ`, `UADD`, `UMUL`, `FDIV`, `UGT`) with derived variables (`$GpuCoreClocks`, `$EuCoresTotalCount`, `$GtSlice*XeCore*`, etc.).
- Hardware programming blocks:
  - `NOA` writes heavily use `0x00009884` (selector/context) + `0x00009888` (payload stream).
  - `OA` config writes to `0xD900+`, `0xDCxx`, `0xDD40`, `0x2B2C` (counter routing/masks).
  - Some sets include `FLEX` registers (`0xE458`, `0xE558`, etc.) for extra muxing.

### Dependencies and integration role
- Depends on Intel OA/NOA hardware counter infrastructure and ACMGT1-specific register layouts.
- Consumed by Mesa Intel perf metric plumbing (XML-driven metric definitions), and exposed to MDAPI-capable tooling (`mdapi_supported_apis` includes `VK/OGL/OCL/MEDIA/IO` depending on set).
- Availability guards (e.g., `$GtSlice3`, `$GtSlice2XeCore0`) tie metric validity to SKU topology.

### Risks
- Very high risk of silent misconfiguration from single-bit hex/register mistakes in long NOA streams.
- Large duplicated per-core/per-slice blocks can drift across variants (`XeCore0` vs `XeCore3`).
- Interpretation risk if availability predicates don’t match actual enabled slices/XeCores.
- This chunk is truncated (ends mid-`L1ProfileWrites_XeCore0`), so complete set semantics require adjacent chunks.

### Study notes
- Best read flow: `set` metadata → counters/equations → `register_config` (NOA/OA/FLEX) to understand mapping.
- Compare paired variants (`Rasterizer...1` vs `...2`, `L1Profile*XeCore0` vs `*XeCore3`) to isolate only topology-specific deltas.
- `TestOa` is useful as a sanity anchor before trusting complex production sets.

### Chunk 3: `chunk-63924497fb1c-00003-of-00017`

## `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00003/00017`)  

### Purpose
Defines ACMGT1 OA metric sets for Intel GPU performance telemetry, mapping raw OA/NOA/FLEX register streams to derived counters (time, frequency, memory traffic, L3 activity, sampler/XVE activity).

### Important symbols and configuration
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Major sets visible in this chunk:
  - `L1ProfileWrites_XeCore3`
  - `DataportReads`
  - `DataportWrites`
  - `Ext1` ... `Ext11` (ends mid-`Ext11`)
- Vector engine counters repeated across sets:
  - `XVE_ACTIVE`, `XVE_STALL`, `XVE_BUSY`, `XVE_THREADS_OCCUPANCY_ALL`, sometimes `XVE_COMPUTE_THREAD_COUNT`
- Memory/dataport counters:
  - `GPU_MEMORY_BYTE_READ/WRITE`, host↔GPU mem bytes, dataport byte read/write, sysmem byte read/write
- L3 bank-resolved counters (`L3BANK0..7`) for read/write/hit traffic, split by source (generic, sampler, dataport, icache, color, Z).
- Register programming blocks:
  - `register_config type="NOA"`: very large mux programming sequences via `0x00009884/0x00009888`, plus enable-like writes to `0x00000D04`.
  - `register_config type="OA"`: OA control/select programming (`0xD900..`, `0xDC00..0xDC40`, `0xDD40`, `0x2B2C`).
  - `register_config type="FLEX"` often at `0x0000E458` and `0x0000E558`.
- Availability gating present on some counters via expressions like `$SliceMask ... << AND` and per-XeCore flags (`$GtSlice*XeCore*`).

### Dependencies
- Depends on Mesa Intel perf equation evaluator/opcode VM (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `UGT`, etc.).
- Depends on runtime device topology/constants injected as variables (`$EuCoresTotalCount`, `$XeCoreTotalCount`, `$SliceTotalCount`, `$VectorEngineThreadsCount`, `$GpuMaxFrequency`, slice/core masks).
- Depends on OA/NOA hardware register interface and ACMGT1-specific mux encodings.

### Integration role
- Acts as declarative input for Intel perf metric discovery and collection tooling (Mesa perf + MDAPI-compatible groupings/flags in XML).
- Bridges low-level register mux setup to user-facing metric sets used in frame/batch/draw/system analysis tiers.

### Risks / caveats
- High fragility: long NOA mux tables are hard to audit; single wrong value can invalidate a whole metric set.
- Partial/chunked context: this view starts/ends mid-XML; cross-set reuse and schema constraints may be elsewhere.
- Metric interpretation risk:
  - Mixed `event`, `duration`, `throughput` semantics.
  - “gbps” counters are direct byte/time divisions; unit meaning depends on assumed time base.
- Duplicated/near-duplicated register sequences (with lane/index offsets) increase maintenance error likelihood.
- Availability masks must match actual SKU topology; wrong mask can expose invalid counters.

### Study notes
- First map each set to its analysis intent (L1 writes, dataport read/write, L3 source-specific diagnostics, sampler busy).
- Track equation input slots (`A/B/C n READ`) together with NOA mux programming in the same set; they are tightly coupled.
- Compare sibling `Ext*` sets to identify a reusable pattern: same OA/FLEX skeleton, different NOA mux and counter naming.
- For validation, prioritize sanity checks on:
  - monotonic counters (`GpuTime`, `GpuCoreClocks`)
  - percent bounds (`<=100`)
  - per-bank sums vs aggregate metrics (when both exist).

### Chunk 4: `chunk-63924497fb1c-00004-of-00017`

### `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00004/00017`)

- **Purpose**
  - Defines many ACMGT1 OA metric sets (`Ext12`…`Ext31`) for Intel GPU performance collection.
  - Encodes both metric formulas (`<counter equation=...>`) and the required hardware programming (`<register_config type="NOA|OA">`) for each set.

- **Important symbols/configuration in this chunk**
  - Repeated base counters in almost every set:
    - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - L3-focused sets:
    - Bank-level metrics (e.g., `L3_INPUT_AVAILABLE_L3BANK*`, `L3_OUTPUT_READY_L3BANK*`, `L3_STALL_L3BANK*`, `L3_SUPERQ_FULL_L3BANK*`, atomic access counters).
    - Availability gating uses `$SliceMask ... AND`.
  - L1/Load-Store-focused sets:
    - XeCore-scoped counters (`XECORE0..7`) for input/output ready, accesses, hits, L3 read/write traffic, partial writes, XVE read messages.
    - Availability gating uses topology symbols like `$GtSlice2XeCore*` / `$GtSlice3XeCore*`.
  - Formula DSL patterns:
    - `READ`, `UADD` (integer aggregation), `FADD/FDIV` (float ops), normalization by `$GpuCoreClocks`, unit scaling (`100 UMUL`).
  - Register programming:
    - Large NOA sequences via `0x00009884/0x00009888` and OA mux/filter registers (`0x0000D9xx`, `0x0000DC40`, `0x0000DD40`, etc.).
    - OA masks differ by set (`0x00800000` vs `0xF0800000` patterns), indicating different counter routing/filter behavior.

- **Dependencies**
  - Depends on runtime symbols/constants: `$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/xe-core availability masks.
  - Depends on OA/NOA register semantics for ACMGT1 hardware.
  - Depends on consumer code that parses this XML and evaluates the equation DSL.

- **Integration role**
  - This chunk is the hardware metric specification layer for Mesa Intel perf on ACMGT1.
  - Tools/drivers select a `set` by GUID/name, program listed registers, then compute exposed metrics from raw OA reports using the equations.

- **Risks / maintenance concerns**
  - **High duplication** across sets and slice variants increases copy/paste drift risk.
  - **Topology-gating correctness** is critical: wrong `$GtSlice*XeCore*` or `$SliceMask` silently yields invalid/empty counters.
  - **Register-sequence fragility**: one wrong value/address in long NOA blocks can invalidate a whole set.
  - **Chunk truncation risk for review**: this excerpt ends mid-`Ext31` NOA list, so full-set validation must use adjacent chunks.

- **Study notes**
  - Treat each `Ext*` as a focused experiment profile (L3 queue state, L1 hit/access, L3 traffic direction, partial write behavior, XVE message behavior).
  - Read counters together with their NOA/OA blocks; formulas alone are insufficient.
  - For analysis, first group by metric family (`L3Cache` vs `L1Cache`) and by scope (`L3BANK*` vs `XECORE*`), then compare only changed register blocks between neighboring `Ext*` sets.

### Chunk 5: `chunk-63924497fb1c-00005-of-00017`

## CHUNK `oa-acmgt1.xml` (bytes `1048576-1310720`) Research Notes

### Purpose
This chunk defines a large run of ACMGT1 OA metric `set` blocks (`Ext32` through start of `Ext56`) for Intel Mesa performance monitoring.  
Each `set` packages counters plus hardware programming sequences (`register_config` for `NOA` and `OA`) to collect a specific traffic family per XeCore group.

### Important symbols and configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Core metric families covered in this chunk:
  - `XVE_LOAD_STORE_CACHE_READ_MESSAGE_COUNT_*` (Ext32-34)
  - `...WRITE_MESSAGE_COUNT_*` (Ext35-38)
  - `...FENCE_MESSAGE_COUNT_*` (Ext39-42)
  - `...ATOMIC_MESSAGE_COUNT_*` + `...REGISTER_REQUEST_COUNT_*` (Ext43-50)
  - `...REGISTER_RESPONSE_COUNT_*` (Ext51-52)
  - `XVE_SLM_READ_MESSAGE_COUNT_*` (Ext53-55; Ext56 begins)
- Availability gating uses topology symbols like:
  - `$GtSlice2XeCore0..3`
  - `$GtSlice3XeCore0..3`
- Key per-set identity fields:
  - `name="ExtNN"`, `symbol_name`, `underscore_name`
  - `chipset="ACMGT1"`
  - unique `hw_config_guid`
- Register programming pattern:
  - `NOA` writes are dominated by `0x00009884` selector and `0x00009888` payload stream.
  - `OA` writes commonly touch `0x0000D900..0x0000D97C` and related addresses; some sets use different OA masks (not all share identical OA templates).

### Dependencies
- Depends on Mesa OA metric parser/codegen consuming this XML schema.
- Depends on Intel OA/NOA hardware register interface and exact address/value semantics.
- Depends on availability variables (`$GtSlice*XeCore*`) and expression evaluator for equations (`READ`, `UADD`, `UMUL`, `UDIV`).

### Integration role
This chunk is part of the chipset-specific metric catalog that higher-level tools (MDAPI/driver perf interfaces) expose to Vulkan/OpenGL/OpenCL/IO profiling paths.  
It maps logical counters to concrete hardware mux/select programming for specific XeCore slices.

### Risks
- High copy/paste risk in repetitive hex sequences (`NOA` streams, OA masks, GUIDs).
- Small register-value mistakes can silently produce invalid/aliased counters.
- Inconsistent OA templates across sets can create cross-set comparability issues if intentional differences are not documented.
- Chunk is partial (starts mid-sequence, ends mid-`Ext56`), so full set completeness/closure cannot be verified here.

### Study notes
- Verify each `ExtNN` as a “metric family × XeCore pair” matrix entry.
- Compare `NOA 0x9888` payload differences between READ/WRITE/FENCE/ATOMIC/SLM families to understand selector encoding.
- Cross-check `REGISTER_REQUEST` vs `REGISTER_RESPONSE` equations (`C`/`B` lanes and ordering) for potential channel inversion mistakes.
- When validating, prioritize end-to-end capture sanity on one set per family before trusting all replicated siblings.

### Chunk 6: `chunk-63924497fb1c-00006-of-00017`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (Ext57–Ext82, partial)

### Purpose
This chunk defines a sequence of Intel OA metric sets (`<set name="Ext57"...` through `Ext82`, with start/end truncated) for `chipset="ACMGT1"`.  
Each set combines:
- common GPU timing/frequency counters, and
- a focused subgroup of per-XeCore counters (SLM or Dataport),
plus hardware programming blocks (`register_config` for `NOA` and `OA`) needed to collect those counters.

### Important symbols / configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME` normalized by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`, capped by `$GpuMaxFrequency`)
- Metric families seen in this chunk:
  - `XVE_SLM_WRITE_MESSAGE_COUNT_XECORE*` (Ext57–60)
  - `XVE_SLM_FENCE_MESSAGE_COUNT_XECORE*` (Ext61–64)
  - `XVE_SLM_ATOMIC_MESSAGE_COUNT_XECORE*` (Ext65–72)
  - `DATAPORT_INPUT_AVAILABLE_XECORE*` (Ext73–76, percent of clock time)
  - `DATAPORT_OUTPUT_READY_XECORE*` (Ext77–78, percent of clock time)
  - `DATAPORT_BYTE_READ_XECORE*` (Ext79–82, throughput via summed `B n READ` lanes × 64 bytes)
- Per-core gating uses `availability` expressions like:
  - `$GtSlice2XeCore0..3`
  - `$GtSlice3XeCore0..3`
- `mdapi_supported_apis="VK OGL OCL IO"` and per-counter MDAPI grouping/usage flags are explicitly annotated.
- `hw_config_guid` is unique per set and likely acts as external identity for tooling.

### Dependencies
- Expression DSL tokens: `B n READ`, `GPU_TIME`, `GPU_CLOCK`, `UADD`, `UMUL`, `UDIV`, `FDIV`.
- Global variables/macros referenced by equations: `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuTime`, `$GpuMaxFrequency`.
- Hardware register mux programming via dense `NOA` writes (notably `0x9884/0x9888`) plus `OA` register layout (`0xD900+` range).

### Integration role
- These sets are configuration payloads for Mesa Intel perf/OA collection on ACMGT1.
- Runtime/perf tooling selects a set (via symbol/GUID), programs NOA/OA registers, samples OA reports, and evaluates equations into user-facing counters.
- The design splits observability by metric family and XeCore slice, likely to fit limited OA mux/report capacity.

### Risks / fragility
- High duplication with minor per-core deltas increases copy/paste error risk (wrong `availability`, symbol suffix, or register values).
- Hex register sequences are opaque and brittle; a single wrong value can silently corrupt metric meaning.
- Derived frequency equation divides by `$GpuTime`; zero/near-zero windows need guarding in consumers.
- Chunk is partial (starts/ends mid-file), so cross-set consistency cannot be fully validated here.

### Study notes
- Useful mental map from this chunk:
  - Ext57–60: SLM write
  - Ext61–64: SLM fence
  - Ext65–72: SLM atomic
  - Ext73–76: Dataport input available
  - Ext77–78: Dataport output ready
  - Ext79–82: Dataport byte read
- The repeated OA templates suggest a small number of report formats reused across multiple logical metric sets, while NOA mux values carry most family-specific complexity.

### Chunk 7: `chunk-63924497fb1c-00007-of-00017`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00007/00017`)

### Purpose
This chunk defines a large block of **ACMGT1 OA metric sets** (`Ext83` through `Ext102`, partially), combining:
- human-facing counter metadata (`name`, `description`, units, equations),
- per-set hardware programming (`register_config` for `NOA`/`OA`) needed to capture those counters.

It is a data-driven metric catalog, not executable logic.

### Important Symbols / Configuration
- Repeated baseline counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Set identity fields:
  - `set name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ACMGT1"`, `mdapi_supported_apis`.
- Counter equation DSL usage:
  - tokens like `READ`, `UMUL`, `UDIV`, `FADD`, `FDIV`, `UADD`.
- Topology gating:
  - `availability="$GtSlice{2|3}XeCore{0..3}"` controls per-XeCore exposure.
- Register programming pattern:
  - frequent writes to `0x00009884`/`0x00009888` (`NOA` mux/select programming),
  - OA control registers at `0x0000D900+` and mask/select blocks at `0x0000D940+`,
  - many sets end NOA programming with `0x64030002`.

### What This Chunk Covers Functionally
- **Dataport metrics**:
  - byte writes, texture cache access/hit, XVE read/write/atomic message counts,
  - dataport register request/response counters.
- **Sampler metrics**:
  - output-ready %, memory-latency-stall %, texture-cache access/miss.
- **Thread Dispatcher metrics**:
  - dispatch stall %, input available %.

Most are emitted per XeCore lane (`XECORE0..XECORE7`) via B/C counter lanes.

### Dependencies / Integration Role
- Depends on Mesa’s Intel perf XML ingestion path (genxml/perf metric generation) and OA collection stack.
- Designed to integrate with MDAPI-style metric exposure (`mdapi_*` metadata fields).
- Availability macros imply dependency on runtime/topology detection for slice/XeCore presence.

### Risks / Review Flags
- Highly repetitive hex programming blocks are error-prone (lane swaps, mask mistakes, wrong OA selector values).
- Inconsistent numeric types across similar formulas (some response counters `uint64`, some `float`) may create downstream interpretation differences.
- Strong coupling between equation lane references (`B n`, `C n`) and NOA mux programming; drift between them would silently corrupt metrics.
- This chunk starts/ends mid-structure, so full XML/set closure and cross-set consistency cannot be validated here.

### Study Notes
- Best way to reason: map each `ExtNN` set to a theme (Dataport/Sampler/ThreadDispatcher), then verify:
  1. equation lane indices,
  2. availability macro,
  3. NOA lane programming sequence,
  4. OA register mask block (`D940..D97C`) where present.
- The repeating template suggests these sets are generated from a higher-level metric spec with per-core remapping.

### Chunk 8: `chunk-63924497fb1c-00008-of-00017`

## CHUNK: `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (bytes `1835008-2097152`)

### Purpose
This chunk defines multiple **ACMGT1 OA metric sets** (`Ext103` through at least `Ext119`) used for Intel GPU performance collection.  
Each set combines:
- human-visible metric metadata (`<counter ...>`)
- low-level hardware programming (`<register_config type="NOA">`, `<register_config type="OA">`)

### Important symbols/configuration
- Set-level identifiers: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ACMGT1"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Common baseline counters in every set:
  - `GpuTime` (`GPU_TIME ...`)
  - `GpuCoreClocks` (`GPU_CLOCK ...`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Counter equations use `B n READ` / `C n READ` slots plus arithmetic (`UMUL`, `UDIV`, `FDIV`), with availability gates like:
  - `$GtSlice2XeCoreN`, `$GtSlice3XeCoreN`
  - `$GtSlice2`, `$GtSlice3`
  - `$SliceMask ... AND`
- NOA programming pattern repeatedly targets:
  - `0x00000D04` (enable/setup)
  - `0x00009884` / `0x00009888` (mux/select streams)
- OA programming pattern uses:
  - `0x0000D900`..`0x0000D920` (report/control)
  - often `0x0000D940`..`0x0000D97C` (counter routing/masks)

### Metric themes in this chunk
- `Ext103`: sampler input-available percentages across XeCore0-7.
- `Ext104`-`Ext111`: thread-dispatcher event counts (async GPGPU exits, task exits, threadgroup counts) rotated across core groups.
- `Ext112`: threadgroup dispatch queue input availability (queue0/queue1) across XeCore0-7.
- `Ext113`: pixel-shader thread dispatch active%.
- `Ext114`: queue0 non-PS thread dispatch active%.
- `Ext115`: queue1 async-GPGPU dispatch active%.
- `Ext116`/`Ext117`: threadgroup dispatch resource-stall%.
- `Ext118`/`Ext119`: AMFS and render-cache/L3-node metrics split by slice/node.

### Dependencies and integration role
- Depends on Mesa Intel perf/OA infrastructure that:
  - parses this XML
  - maps `B/C` logical slots to OA reports
  - applies `availability` expressions per SKU/topology
  - exposes MDAPI-compatible metric sets to Vulkan/OpenGL/OpenCL tooling.
- This file is a data source, not algorithmic code; correctness depends on exact register values and equation-slot alignment.

### Risks / review flags
- **High fragility**: hex register sequences are easy to break with small edits.
- **Copy/paste drift risk** across near-duplicate sets (core permutations).
- **Equation/register mismatch risk**: wrong `B n`/`C n` slot silently misreports metrics.
- **Availability gating risk**: incorrect `$GtSlice*XeCore*` or `$SliceMask` conditions can expose invalid counters.
- Chunk starts/ends mid-structure (truncated at `Ext119` OA config), so full validation requires neighboring chunks.
- Minor naming oddities (e.g., extra space in some counter names like `RENDER_CACHE_INPUT_AVAILABLE _L3NODE0`) may affect downstream name matching.

### Study notes
- Read these sets as templated permutations: same metric family, different core/slice routing.
- Build a quick mapping table: `set -> counter -> equation slot (B/C index) -> availability`.
- Compare paired sets (`Ext114` vs `Ext115`, `Ext116` vs `Ext117`, `Ext118` vs `Ext119`) to detect intended symmetry.
- Verify each `hw_config_guid` is unique and stable across revisions.

### Chunk 9: `chunk-63924497fb1c-00009-of-00017`

## Chunk `chunk-63924497fb1c-00009-of-00017` (`sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml`)

### Purpose
- This chunk defines many Intel OA metric `set` blocks (`Ext120` through partial `Ext144`) for chipset `ACMGT1`.
- Each `set` bundles:
  - Human/MDAPI metadata (`name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`).
  - Counter formulas (`equation`) for GPU/pipe metrics.
  - Low-level `register_config` programming for `NOA` and `OA` registers needed to collect those counters.

### Important Symbols and Configuration
- Common baseline counters repeated in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Availability gating is pervasive:
  - `$GtSlice2`, `$GtSlice3`, `$GtSlice2XeCore*`, `$GtSlice3XeCore*` control whether counters apply on specific slices/XeCores.
- Metric families visible in this chunk:
  - `ColorPipe` (`PIXEL POST PROCESS INPUT AVAILABLE`, `PS OUTPUT AVAILABLE`, `CACHE LATENCY STALL`).
  - `AMFS` (`AMFS 4X4 SHADING REQUEST`, `AMFS L3 ACCESS/ATOMIC`).
  - `Geometry` (`VERTEX FETCH`, `CLIPPER`, `STRIPSFAN`, `STREAMOUT`, `VS OUTPUT`).
  - `Rasterizer` (`RASTERIZER INPUT/OUTPUT`, transaction counters).
  - `URB` (`URB READ/WRITE/CROSS SLICE READ`).
  - `DepthPipe` (HiZ ambiguity/fail and early depth/stencil fail, promoted/non-promoted, per ZPIPE).
- Equation language is RPN-like (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`), with weighted bitfield reconstruction for several depth metrics.
- Register programming patterns:
  - Repeated writes to `0x00009884`/`0x00009888` (NOA mux programming).
  - OA control/mask writes around `0x0000D900`..`0x0000D97C`, plus `0x00002B2C`, `0x0000DC40`, `0x0000DD40`.
  - Distinct OA masks per set indicate different signal routing/packing.

### Dependencies
- Depends on Intel OA hardware counter infrastructure for ACMGT1.
- Consumed by Mesa Intel perf metric loading/generation pipeline (XML-driven metric database).
- Tied to MDAPI naming/grouping conventions (`mdapi_group`, `mdapi_usage_flags`, `hw_config_guid`).

### Integration Role
- These `Ext*` sets are selectable metric configurations for profiling tools/runtime.
- The GUID-backed sets likely map to externally exposed metric groups; internal formulas convert raw OA/NOA fields into usable counters and percentages.
- Per-slice/per-ZPIPE variants split similar concepts into hardware-instance-specific sets.

### Risks
- High fragility: tiny register/value mistakes can silently corrupt metric meaning.
- Heavy repetition across adjacent `Ext*` sets increases copy/paste drift risk.
- Complex depth equations (weighted sums/subtractions) are error-prone and hard to validate by inspection.
- Chunk ends mid-`Ext144` NOA config, so this view is incomplete for that set.

### Study Notes
- There is a clear progression across sets from front-end/geometry metrics toward depth/HiZ diagnostics.
- Many adjacent sets differ mainly by slice/ZPIPE targeting and slight OA mask changes; diffing neighboring sets is a good verification strategy.
- For future validation, prioritize:
  - `availability` condition correctness.
  - Consistency between metric name (e.g., `ZPIPE0..3`, `SLICE0/1`) and NOA/OA programming deltas.

### Chunk 10: `chunk-63924497fb1c-00010-of-00017`

### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk-00010/00017)

**Purpose**
- This chunk defines a run of ACMGT1 OA metric sets (`Ext145` through `Ext167`, partial at end), each packaging counters plus low-level `NOA`/`OA` register programming.
- It maps raw OA streams (`B n READ`, `C n READ`, etc.) into higher-level performance counters used by MDAPI-style consumers.

**Important symbols/configuration**
- Repeated base counters in nearly every set:
  - `GpuTime` (`GPU_TIME` scaled by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Set identity fields:
  - `chipset="ACMGT1"`, `symbol_name="ExtNNN"`, `underscore_name="extNNN"`, unique `hw_config_guid`.
  - `mdapi_supported_apis="VK OGL OCL IO"` at set level.
- Counter groups in this chunk:
  - **DepthPipe** (`Ext145`–`Ext154`): HiZ/IZ pass/fail and latency/ready percentages by `ZPIPE0..3`, gated by `$GtSlice2`/`$GtSlice3`.
  - **FrontEnd** (`Ext155`–`Ext157`): command parser busy/dispatch/draw/flush across render/compute/copy/video engines.
  - **RayTracing** (`Ext158`–`Ext167`): input/traversal ray counts and RayQuery thread dispatch classes (closest-hit, miss, any-hit, intersection, callable) across `XECORE0..7`, gated by `$GtSlice{2,3}XeCoreN`.
- Register programming pattern:
  - `NOA` writes mostly to `0x00009888` with selector changes via `0x00009884`.
  - Common prologue/epilogue patterns (`0x00000D04 = 0x200`, terminal `0x64030002`).
  - `OA` registers commonly in `0xD900..0xD97C` configure mux/mask layout per set.

**Dependencies**
- Depends on OA equation VM symbols (`GPU_TIME`, `GPU_CLOCK`, `READ`, arithmetic ops).
- Depends on runtime platform capability symbols (`$GtSlice*`, `$GtSlice*XeCore*`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`).
- Depends on Intel OA/NOA hardware register semantics for ACMGT1.

**Integration role**
- Serves as declarative metric-set input for Intel perf tooling in Mesa: each `ExtNNN` is a selectable OA configuration+counter bundle.
- `hw_config_guid` and `symbol_name` likely act as stable IDs for user-space metric discovery/selection.

**Risks / review hotspots**
- High copy/paste risk: many near-identical sets with small deltas (ZPIPE/XECORE variants).
- Name/register mismatch risk (counter label vs programmed mux source).
- Availability-gating mistakes could expose invalid counters on unsupported slice/XeCore topologies.
- Unit semantics deserve scrutiny in DepthPipe counters (`units="bytes"` with weighted lane sums may represent encoded counts, not literal bytes).
- Chunk starts/ends mid-stream (begins inside prior config, ends mid-`Ext167` NOA block), so full-set validation requires adjacent chunks.

**Study notes**
- Treat `Ext145`–`Ext167` as a pattern family: compare one “template” set then diff only changed `NOA` payloads and `availability`.
- For ray tracing sets, track two axes independently:
  - dispatch class (closest-hit/miss/any-hit/intersection/callable),
  - spatial target (`Slice2/3` + `XECORE0..7`).
- For debugging, verify equation channel indices (`B/C slot`) against the corresponding `NOA` mux programming before trusting counter meaning.

### Chunk 11: `chunk-63924497fb1c-00011-of-00017`

## Chunk Notes: `oa-acmgt1.xml` (chunk-63924497fb1c-00011-of-00017)

**Purpose**
- This chunk defines multiple Intel ACMGT1 OA metric sets (`Ext168` through at least `Ext187`) for Mesa perf collection, mainly for Ray Tracing and Vector Engine telemetry.
- Each `<set>` packages counters + `NOA`/`OA` register programming needed to expose those counters.

**Important symbols/configuration**
- Set metadata repeats with key selectors: `chipset="ACMGT1"`, unique `hw_config_guid`, `symbol_name`/`underscore_name`, and `mdapi_supported_apis="VK OGL OCL IO"`.
- Common base counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter equations use a stack-like DSL (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`) over banks (`B`, `C`) and symbolic vars.
- Availability gating is explicit per unit: `$GtSlice2XeCore*`, `$GtSlice3XeCore*`, and in one case `$SliceMask ... AND`.
- Large `register_config type="NOA"` blocks repeatedly program selector/data registers (`0x00009884`, `0x00009888`), plus control register `0x00000D04`.
- `register_config type="OA"` programs mux/layout registers (`0xD900`-`0xD97C`, plus `0xDC40`, `0xDD40`, `0x2B2C`) with per-set mask patterns.

**What this chunk specifically adds**
- `Ext168`/`Ext169`/`Ext170`: RT dispatch/traversal output ray-count metrics split across XeCore groups.
- `Ext171`/`Ext172`: RT quad-test, transform, message-stall %, and request-collision metrics.
- `Ext173`-`Ext180`: per-XeCore VectorEngine stall breakdowns (ALUWR, BARRIER, INSTFETCH, OTHER, SBID, SENDWR, SHARED FUNCTION HOLD), mostly normalized by `GpuCoreClocks`.
- `Ext181`-`Ext183`: VectorEngine instruction-issued counters + render cache allocation counters.
- `Ext184`-`Ext187`: RT load/store cache read-message counts per XeCore pairings.

**Dependencies**
- Consumed by Mesa Intel perf metric infrastructure (XML parser/codegen/runtime set loader).
- Coupled to Intel OA/NOA hardware register interfaces and MDAPI-compatible tooling conventions (`mdapi_*` fields).

**Integration role**
- Acts as declarative metric inventory for ACMGT1: tooling/drivers can select a set by `hw_config_guid`, program registers, sample OA reports, and evaluate equations into user-visible counters.

**Risks / review hotspots**
- High copy-paste risk across per-core sets: subtle mistakes in `availability`, bank index (`B/C n READ`), or register constants can silently misattribute data.
- Percentage counters dividing by `$GpuCoreClocks` need runtime guard behavior understood for near-zero/zero-clock windows.
- OA mask changes (`F0800000` vs `00800000` vs `70800000`, and `D940+` layouts) are easy to desync from equations.
- Chunk ends mid-`Ext187` OA block, so full validation of that set is not possible from this slice alone.

**Study notes**
- Validate these sets by diffing adjacent Ext blocks to confirm intended per-core remapping pattern.
- Build a quick checker that cross-verifies: `availability` core ID, equation bank indices, and NOA selector sequences.
- Track `hw_config_guid` to runtime set selection paths to ensure profiler requests map to expected register programs.

### Chunk 12: `chunk-63924497fb1c-00012-of-00017`

## CHUNK: `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (bytes `2883584-3145728`)

### Purpose
This chunk defines many ACMGT1 OA metric sets (`Ext188` through start of `Ext212`) for Intel GPU performance telemetry.  
Each `<set>` bundles counters plus `NOA`/`OA` register programming needed to expose specific hardware signals.

### Important symbols and configuration
- Common per-set metadata:
  - `chipset="ACMGT1"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Common baseline counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Counter equations use OA DSL tokens like:
  - `B n READ`, `C n READ`, `UADD`, `USUB`, `FDIV`, `UMUL`.
- Topology/availability gating is explicit:
  - `$GtSlice2XeCore0..3`, `$GtSlice3XeCore0..3`, `$GtSlice2`, `$GtSlice3`.
- Register programming pattern:
  - Large `register_config type="NOA"` scripts via `0x00009884`/`0x00009888`.
  - `register_config type="OA"` mostly at `0x0000D900..0x0000D97C` with per-set mux/mask values.

### What this chunk covers (functional grouping)
- `Ext188-191`: RT load/store cache write message counts by XeCore lanes.
- `Ext192`: RT input-available percentages across XeCore0-7.
- `Ext193-194`: Color pipeline input-available (`CPIPE0-3`).
- `Ext195-196`: XVE multiple-pipe-active metrics.
- `Ext197-199`: GPGPU dispatch metrics split across XeCores.
- `Ext200-201`: SLM access count metrics.
- `Ext202-203`: GPU memory L3 write counters (`SQIDI0/1`).
- `Ext204-211`: RT instance/internal/traversal-node ray counts, partitioned per XeCore.
- `Ext212` (partial): RT quad-leaf/procedural-node ray counts (set not fully shown).

### Dependencies and integration role
- Depends on Mesa Intel perf XML ingestion/generation pipeline and OA query runtime.
- Relies on externally defined symbols/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*`).
- Integrates into MDAPI/OA metric selection so tools can activate a set GUID and read counters from configured OA reports.

### Risks / quality concerns
- High copy-paste density in long `NOA` scripts increases risk of silent mux mistakes.
- Some semantic mismatches appear (e.g., descriptions saying “percentage” while `data_type="uint64"` and `units="events"` in GPGPU dispatch sets).
- Availability gating errors would misreport counters on unsupported XeCore/slice configs.
- `AvgGpuCoreFrequency` divides by `GpuTime`; near-zero windows can be numerically fragile.
- Chunk is partial (starts/ends mid-context), so full set validation requires adjacent chunks.

### Study notes
- Treat each `ExtNNN` as a hardware mux recipe + counter formulas pair.
- For review/debug, compare sibling sets (slice2 vs slice3) to verify only intended lane/register deltas changed.
- Build a quick map of `{set -> hw_config_guid -> counter names -> availability}` before modifying; this file is highly repetitive and easy to regress.

### Chunk 13: `chunk-63924497fb1c-00013-of-00017`

### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (bytes `3145728-3407872`)

**Scope**
- Partial view of one large ACMGT1 OA metric XML.
- This chunk spans metric sets roughly `Ext213` through start of `Ext239`, with repeated `<counter>` definitions plus `NOA`/`OA` register programming blocks.

**Purpose (from visible content)**
- Define hardware performance metric sets for Intel ACMGT1.
- Each `<set>` packages:
  - metadata (`name`, `chipset`, `symbol_name`, `underscore_name`, `hw_config_guid`, API tags),
  - human-readable counters with equations,
  - low-level register mux/config sequences (`register_config type="NOA"` and `type="OA"`).

**Important symbols/configuration**
- Common baseline counters repeated in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks / GpuTime`, capped by `$GpuMaxFrequency`)
- Counter equation DSL patterns:
  - `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`.
  - Weighted bitfield reconstruction appears in pixel counters (weights `1..1024` over `B*`/`C*` lanes).
- Availability gates are critical and frequent:
  - `$GtSlice2XeCore*`, `$GtSlice3XeCore*`, `$GtSlice2/$GtSlice3`, `$SliceMask ...`.
- Register programming patterns:
  - Repeated selector writes through `0x00009884` / `0x00009888` in NOA blocks.
  - OA control addresses frequently reused (`0xD900..0xD97C`, `0xDC40`, `0xDD40`, `0x2B2C`).
  - Different sets switch OA modes/masks (examples visible: `0xF0800000`, `0x00800000`, `0xF080FEFE`, `0x30800000`).

**Metric families visible in this chunk**
- Ray tracing traversal counts (`RT_QUAD_LEAF_*`, `RT_PROCEDURAL_NODE_*`) per XeCore (`Ext213+`).
- RT BVH cache misses per XeCore (`Ext220`, `Ext221`).
- Load/store cache bank access counts per XeCore (`Ext222`, `Ext223`).
- Color pipe stall percentages by L3 node (`Ext224`, float % counters).
- Pixel 2x2 lit post-rasterizer (early/late depth, slice0/1) (`Ext225`-`Ext228`).
- SLM bank conflict counts per XeCore (`Ext229`-`Ext236`).
- L3 miss counters by L3 bank (`Ext237`).
- AMFS L3 writes + XVE dataport fence message counts (`Ext238`).
- `Ext239` begins GPU memory L3 read counter; block is truncated in this chunk.

**Dependencies and integration role**
- Depends on shared OA equation variables/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/core availability symbols).
- Depends on hardware-specific register map semantics for ACMGT1.
- Likely consumed by Mesa Intel perf tooling/generation pipeline and exported to query interfaces/MDAPI-style groups (inference from schema fields and naming).

**Risks / review hotspots**
- High copy-paste density across per-core sets: easy to misalign `availability` vs register lane mapping.
- Tiny NOA/OA constant changes can silently break metric validity.
- Mixed `data_type` (`uint64` vs `float`) and normalized equations need careful unit validation.
- Chunk ends mid-set (`Ext239`), so completeness/correctness of that set cannot be assessed here.

**Study notes**
- Best read strategy: diff adjacent `Ext*` sets to isolate only lane/core selector deltas.
- Validate three-way consistency per counter: `equation` lanes ↔ `availability` core/slice gate ↔ NOA mux programming.
- For troubleshooting bad values, prioritize OA mask/control differences across sets before inspecting arithmetic equations.

### Chunk 14: `chunk-63924497fb1c-00014-of-00017`

## `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `00014/00017`)

### Purpose
This chunk defines many **ACMGT1 OA metric sets** (`Ext240`, `Ext500`…`Ext523`) for Intel GPU performance queries.  
Each set combines:
- Counter metadata and equations
- `NOA` register programming sequences (MUX/select setup)
- `OA` register programming (report format / counter enables / masks)

### Important symbols and configuration
- Set metadata fields repeat per set: `name`, `chipset="ACMGT1"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Common baseline counters across sets:
  - `GpuTime` (`GPU_TIME ... UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks * 1e9 / GpuTime`)
- Domain-specific counters in this chunk:
  - `Ext240`: memory/L3 read metric (`GPU_MEMORY_L3_READ_SQIDI1`)
  - `Ext500`–`Ext503`: ICACHE hit/miss by **BANK0..BANK3** and **XECORE0..7**
  - `Ext508` onward: SLM byte-read and Load/Store-cache byte-read counters by bank/core
- Counter equations use a stack-like expression language (`READ`, `UADD`, `UMUL`, `UDIV`) and availability guards like `$GtSlice2XeCore0`.

### Dependencies
- Depends on Mesa Intel perf metric parser/runtime that understands:
  - Set/counter XML schema
  - Equation DSL tokens
  - `availability` variables/macros (`$GtSlice*XeCore*`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`)
- Depends on OA/NOA programming paths that write registers such as:
  - NOA: `0x00009884`, `0x00009888`, `0x00000D04`
  - OA: `0x0000D900`–`0x0000D97C`, `0x00002B2C`, etc.

### Integration role
This is hardware-configuration data used to expose profiler metrics to APIs (`VK/OGL/OCL/IO`, MDAPI-style grouping/flags).  
At runtime, selecting a set causes driver-side OA/NOA programming and then interpretation of raw report fields (`B n READ`, `C n READ`, etc.) into named counters.

### Risks and fragility
- High risk of silent breakage from manual edits due to long magic-value sequences.
- Counter/bank/core mapping is repetitive; copy-paste errors are easy (wrong `B/C` slot or wrong availability macro).
- Register MUX conflicts can occur if values are changed without cross-checking neighboring sets.
- `hw_config_guid` uniqueness must be preserved.
- This chunk is partial (ends mid-`Ext523`), so full-set consistency cannot be validated here.

### Study notes
- Treat these sets as patterned families:
  - `Ext500`..`Ext503`: same structure, bank index changes.
  - `Ext508+`: similar equations/configs shifted by XECORE/bank.
- For maintenance, diff sets side-by-side to verify only intended fields differ (bank/core IDs, equations, selector values).
- Validate any change with tooling/tests that decode OA reports, not just XML schema checks.

### Chunk 15: `chunk-63924497fb1c-00015-of-00017`

### `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `...00015-of-00017`)

**Purpose**
- Defines many ACMGT1 OA metric sets (`Ext524` through at least `Ext549` in this chunk) for Intel GPU performance collection.
- Each `<set>` packages counters + hardware register programming (`NOA` and `OA`) for a specific XeCore/slice/bank view.

**Important symbols/configuration**
- Common baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Workload-specific counters rotate by set:
  - `SLM_BYTE_READ_*` / `LOAD_STORE_CACHE_BYTE_READ_*` (Ext524+)
  - `SLM_BYTE_WRITE_*` / `LOAD_STORE_CACHE_BYTE_WRITE_*` (Ext540+)
- Per-counter gating uses availability predicates like `$GtSlice2XeCore0`, `$GtSlice3XeCore3`.
- Each set has unique `hw_config_guid`, consistent `chipset="ACMGT1"`, and `mdapi_supported_apis="VK OGL OCL IO"`.
- Register programming pattern:
  - Large `register_config type="NOA"` blocks at `0x00009884/0x00009888` (mux/select programming).
  - Repeated `register_config type="OA"` block at `0x0000D900+` addresses (report formatting/layout).

**Dependencies**
- Depends on Mesa Intel perf metric XML ingestion/codegen pipeline and OA/MDAPI equation interpreter.
- Depends on ACMGT1 hardware register semantics and availability variables (`$GtSlice*XeCore*`) defined elsewhere in the metrics framework.

**Integration role**
- These sets are selectable metric configurations used by Intel perf tooling/profilers to program OA counters and decode reports into named metrics.
- The repeated-per-XeCore set structure indicates exhaustive coverage across cores/slices/banks.

**Risks**
- High copy/paste volume of hex register sequences is error-prone (wrong nibble/core index can silently misprogram counters).
- Mismatch risk between counter names (bank/core) and NOA mux values.
- Same equations reused for read/write families: correctness hinges entirely on register config differences.
- Chunk ends mid-set (`Ext549`), so final completeness/closure must be verified in adjacent chunks.

**Study notes**
- The equation DSL operators (`READ`, `UMUL`, `UADD`, `UDIV`) are central; understanding this DSL is key before editing.
- Compare adjacent `Ext*` sets as templates: only a small subset of NOA values changes to move between XeCore/bank/mode.

### Chunk 16: `chunk-63924497fb1c-00016-of-00017`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk-63924497fb1c-00016-of-00017)

### Purpose
This chunk defines many ACMGT1 OA metric `set`s (`Ext550` through `Ext571`, then `Ext1000` and start of `Ext1001`) used by Mesa/Intel perf tooling to program counters and expose derived GPU metrics (MDAPI-style) for VK/OGL/OCL/IO.

### Important symbols and configuration
- Repeating baseline counters in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- `Ext550`–`Ext571` focus mostly on L1/SLM write throughput variants:
  - Counters like `SLM_BYTE_WRITE_BANK{1..3}_XECORE{...}` and `LOAD_STORE_CACHE_BYTE_WRITE_BANK...`.
  - `availability` gates by topology symbols such as `$GtSlice2XeCore2`, `$GtSlice3XeCore1`, etc.
- Register programming blocks:
  - `register_config type="NOA"`: long low-level mux/select sequences (notably `0x00009884`/`0x00009888` patterns).
  - `register_config type="OA"`: recurring OA register setup (`0xD900`, `0xD904`, etc.), mostly identical across adjacent sets.
- `Ext1000` introduces Vector Engine (XVE) utilization/execution families:
  - Counters for active/stall, occupancy, ALU0/ALU1/XMX/SEND/CONTROL pipe activity.
  - Includes both raw counts and `% utilization` derived via `$EuCoresTotalCount`, `$GpuCoreClocks`, `$VectorEngine...`.
  - Uses `OA` + `FLEX` config (FLEX registers at `0xE458`...).
- `Ext1001` (partial in chunk) refines XVE execution by shader stage (VS/HS/DS/FS/CS/ASYNC CS), ALU0/ALU1, with utilization variants.

### Dependencies and integration role
- Depends on Mesa Intel perf metric parser and equation VM (tokens like `READ`, `UMUL`, `UADD`, `FDIV`).
- Depends on runtime variables/macros (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, availability symbols).
- Depends on hardware generation-specific OA/NOA/FLEX register semantics for ACMGT1.
- Integrates into MDAPI-compatible metric exposure via metadata (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`, `hw_config_guid`).

### Risks / review flags
- Heavy copy-patterned XML across many sets increases copy/paste drift risk.
- Semantic naming mismatch appears in places (example: counter name contains `FS` while symbol/underscore use `PS`), likely intentional aliasing but worth validating consistency expectations in consumers.
- Very similar NOA/OA blocks with small hex deltas are error-prone and hard to audit manually.
- Chunk ends mid-`Ext1001` FLEX block, so full register completeness cannot be confirmed from this slice alone.

### Study notes
- Treat each `ExtNNN` as a hardware mux preset + equation bundle; compare by:
  1. `availability` topology gate,
  2. NOA hex deltas,
  3. counter symbol suffixes (bank/core/stage).
- For deeper validation, cross-check generated metric IDs and register images against adjacent chunks and any generator scripts/templates that emit this XML.

### Chunk 17: `chunk-63924497fb1c-00017-of-00017`

## `sources/graphics/mesa/src/intel/perf/oa-acmgt1.xml` (chunk `...00017-of-00017`)
### Purpose
This tail chunk defines multiple ACMGT1 OA metric sets (`Ext1002`, `Ext1004`, `Ext1005`, `Ext1006`, `Ext1007`, `Ext1010`) used for Intel GPU performance telemetry. Each set packages counters plus register programming needed to collect a specific profiling view.

### Important symbols and configuration
- Common baseline counters in each set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter equation DSL patterns:
  - Raw reads: `A <index> READ`
  - Scaling/normalization: `UMUL`, `UDIV`, `FDIV`
  - Hardware constants: `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$GpuMaxFrequency`
- Metric themes by set:
  - `Ext1002`: RT shader pipe activity/utilization (AHS/CHS/MS across ALU0/ALU1/SEND).
  - `Ext1004`: XVE stall time/cycles by shader domain (VS/TS/FS/MS/HS/DS/CS/Async CS/RT).
  - `Ext1005`: instruction mix (FP16/FP32/FP64/INT16/INT32/MATH/XMX variants) with utilization mirrors.
  - `Ext1006`: SEND-pipe instruction counts/utilization by shader stage.
  - `Ext1007`: GS/TS/MS-focused ALU execution plus GS stall metrics.
  - `Ext1010`: raster/sampler/color-pipe throughput (`SAMPLER_2X2_READ`, `PIXEL_WRITE`, `PIXEL_BLEND`, etc.).
- Register programming:
  - Repeated OA register block (`0xD900`, `0xD904`, `0xD910`, `0xD914`, `0xD920`, `0xDC40`, `0xDD40`, `0x2B2C`).
  - Set-specific `FLEX` mux values at `0xE458`/`0xE558`/`0xE658`/`0xE758` (+ sometimes `0xE45C`, `0xE55C`).

### Dependencies
- Depends on Mesa Intel perf metric parser/runtime for:
  - XML schema interpretation.
  - Equation VM semantics (`READ`, arithmetic ops, symbol resolution).
  - OA/FLEX register programming before sampling.
- MDAPI metadata fields (`mdapi_*`, `hw_config_guid`, `mdapi_supported_apis`) indicate external tooling/API integration expectations.

### Integration role
This chunk is the endpoint of the ACMGT1 metrics catalog (`</metrics>`). These sets are selectable metric groups used by profiling tools/drivers to expose workload-specific counters (RT, XVE stalls, instruction mix, fixed-function pixel/sampler activity).

### Risks and caveats
- Chunk begins mid-content (starts in the middle of a register line), so preceding context for the prior set is incomplete.
- Utilization equations divide by `$GpuCoreClocks`; zero/near-zero sampling windows may need guard handling in consumers.
- Naming aliasing can confuse analysis:
  - Some counters labeled `FS` use `symbol_name`/`underscore_name` with `PS`.
- High reliance on correct FLEX mux values: wrong programming yields misleading counters without obvious runtime failure.

### Study notes
- Treat each `Ext*` set as a pre-defined “counter multiplexing profile.”
- For quick comprehension, map `A <index>` lanes to each set’s `FLEX` register values first, then interpret equations.
- Repeated baseline counters make cross-set normalization straightforward when comparing bottlenecks across profiling passes.
