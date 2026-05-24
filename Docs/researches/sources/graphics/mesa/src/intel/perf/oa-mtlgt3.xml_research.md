# Research: sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml`
Chunk count: 11

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00001-of-00011_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00002-of-00011_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00003-of-00011_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00004-of-00011_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00005-of-00011_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00006-of-00011_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00007-of-00011_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00008-of-00011_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00009-of-00011_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00010-of-00011_research.md` |
| 11 | 2621440-2786375 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml/chunk-8a055b81cb26-00011-of-00011_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8a055b81cb26-00001-of-00011`

## `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk 1/11)

### Purpose
- Defines Intel MTLGT3 OA (Observability Architecture) metric sets used by Mesa/Intel perf tooling.
- Encodes counter metadata (`name`, `symbol_name`, units, semantic type), counter formulas (`equation`), and hardware programming blocks (`register_config` for `NOA`, `OA`, `FLEX`).
- Maps metrics to MDAPI-style groupings/usages (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `hw_config_guid`).

### Important symbols/configuration
- Top-level schema: `<metrics>` containing many `<set>` blocks, each a metric profile.
- Repeated foundational counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
- Formula language is stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`) and references platform constants (examples: `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$VectorEngineThreadsCount`).
- Hardware-availability gating appears frequently (`availability="$GtSlice*..."`, `$XeCoreMask`, `$SliceMask ...`), so counters are topology-conditional.
- Register programming is explicit and set-specific:
  - `NOA` blocks are large and differ heavily per set (signal mux/select programming).
  - `OA` blocks often share baseline addresses (`0xD900`..`0xDD40`, `0x2B2C`), with some sets adding mask windows (`0xD940+`).
  - `FLEX` blocks are short selector lists for additional counters.

### Metric sets visible in this chunk
- Broad/basic: `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `GpuBusyness`.
- Functional deep dives: `XveActivity`, `L3`, `Sampler` (`Sampler_Slice0` naming), `TDL1`, `TDL2`, start of `TDL3`.
- Pipeline diagnostics: `HDCAndSF1/2`, `RasterizerAndPixelBackend1/2`, `RenderPipeProfile1/2`.
- Emphasis areas include:
  - Shader stage thread dispatch/activity (VS/HS/DS/GS/FS/CS, async CS variants).
  - EU/XVE pipe utilization and stalls (FPU/EM/XMX/Send).
  - Raster/depth/output-merger flow health.
  - L3 bank input/output readiness per bank.
  - Thread dispatcher readiness per slice/Xe core/port.
  - Throughput/event counters (GTI bytes, texels, SLM/data-port traffic).

### Dependencies and integration role
- Depends on Mesa Intel perf metric parser/codegen consuming this XML schema and equation VM semantics.
- Depends on runtime/hardware constants and topology discovery for `$...` symbols and `availability` expressions.
- `hw_config_guid` + `symbol_name` likely provide stable identifiers for userspace metric selection and MDAPI interoperability.
- This file is a chipset-specific catalog (`chipset="MTLGT3"`), so other platforms require separate XMLs.

### Risks / caveats
- High fragility: wrong register sequences or equation indices (`A/B/C n READ`) can silently produce invalid metrics.
- Portability risk: many counters are slice/Xe-core conditional; missing availability checks can expose nonsense on reduced SKUs.
- Naming inconsistency risk: UI/API consumers may rely on `symbol_name` stability across sets/chips.
- Chunk is partial: `TDL3` is truncated mid-set, so completeness and cross-set consistency cannot be fully verified here.

### Study notes
- Treat this as declarative hardware-contract data, not hand-edited logic.
- When reviewing future chunks, verify:
  - Continuity/completeness of truncated sets (`TDL3` onward).
  - Reuse vs divergence of OA/NOA/FLEX blocks across similarly named profiles.
  - Consistency of shared base counters and equation denominator usage (`$GpuCoreClocks`/`$GpuTime`) to avoid divide-by-zero edge cases in consumers.

### Chunk 2: `chunk-8a055b81cb26-00002-of-00011`

## Chunk `chunk-8a055b81cb26-00002-of-00011` — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml`

### Purpose
Defines a large block of Intel MTLGT3 OA metric sets and their hardware programming sequences. This chunk is mainly about:
- Thread-dispatch readiness metrics (`TDL4` area),
- Validation/test counters (`Metric set TestOa`),
- Extended diagnostic sets (`Ext1`..`Ext16`) focused on memory and L3 behavior.

### Important symbols and configuration
- Repeated baseline counters in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Set identity and routing fields:
  - `set name`, `symbol_name`, `underscore_name`, `chipset="MTLGT3"`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter definition shape:
  - `symbol_name`, `equation` (e.g. `B 0 READ`, `C 7 READ`, arithmetic ops like `UADD`, `UMUL`, `FDIV`),
  - `availability` guards (e.g. `$GtSlice*XeCore*`, `$SliceMask ...`),
  - `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.
- Hardware programming blocks per set:
  - `<register_config type="NOA">` with many writes to `0x00009884/0x00009888` plus setup/teardown-like values (`0x00000D04`, trailing `0x72010002`),
  - `<register_config type="OA">` with mux/filter-style writes (`0x0000D9xx`, `0x0000DC40`, `0x0000DD40`, etc.).

### Dependencies
- Depends on OA expression engine tokens and variables:
  - counters refer to `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$SliceMask`, `$GtSlice*XeCore*`.
- Depends on MTLGT3-specific register layouts and counter slots (A/B/C lanes).
- Depends on MDAPI metadata fields for external metric grouping/API exposure.

### Integration role
- Acts as declarative input for Intel perf/OA metric ingestion.
- Bridges raw OA/NOA counter slots to named metrics surfaced to tooling/profilers.
- Extended sets (`Ext*`) segment diagnostics by subsystem source:
  - Memory traffic (`Ext1`, `Ext3`),
  - L3 reads/writes/hits/access/full/busy/stall (`Ext4`..`Ext16`),
  - Producer-specific L3 traffic (Dataport/Sampler/ICache/Color/Z),
  - Per-bank and per-XeCore visibility.

### Risks and pitfalls
- High fragility: incorrect register value or lane mapping silently corrupts metrics.
- Availability-gated counters can appear missing/zero on unsupported slices/cores.
- Similar metric names across sets increase mis-selection risk in consumers.
- Unit semantics can be subtle:
  - byte counters use fixed factors (often `128 UMUL`),
  - bandwidth counters divide by `GpuTime`; interpretation depends on time-unit conventions upstream.
- Partial chunk boundary: some sets appear split (start/end not fully visible), so full cross-check requires adjacent chunks.

### Study notes
- Useful reading strategy:
  1. Track per-set `hw_config_guid` + `symbol_name`.
  2. Map each `equation` lane (`A/B/C index`) to its NOA/OA mux programming.
  3. Validate `availability` predicates before comparing counters across SKUs.
- For this chunk, most actionable diagnostics are in `Ext1`..`Ext16` where one theme is measured with per-bank granularity and often duplicated for slice/bank halves.

### Chunk 3: `chunk-8a055b81cb26-00003-of-00011`

### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00003-of-00011)

**Purpose**
- This chunk defines many MTLGT3 OA metric `set`s (`Ext17` through `Ext58`, partial) for Intel GPU performance collection.
- Each set bundles:
  - high-level timing counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)
  - workload-specific counters (L3/LSC/XVE/SLM behavior)
  - low-level `register_config` blocks (`NOA` + `OA`) that program hardware mux/counter routing.

**Important symbols / configuration**
- Repeated metadata fields: `chipset="MTLGT3"`, `mdapi_supported_apis="VK OGL OCL IO"`, per-set `hw_config_guid`.
- Counter equation DSL patterns:
  - `READ`, `UADD` for event-count aggregation across lanes.
  - `UMUL/FDIV` normalization to percentages or rates.
  - Core timing derived from `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuTime`.
- Availability gating is central:
  - `$GtSlice0XeCore{0..3}` and `$GtSlice1XeCore{0..3}`
  - earlier L3-bank availability uses `$SliceMask` bit logic.
- Metric families visible in this chunk:
  - LSC input/output readiness (%), accesses, L3 reads/writes, partial writes, hits.
  - XVE message classes: read/write/fence/atomic/register request/register response.
  - SLM read/write message counts.
- `NOA` programming heavily targets `0x9884/0x9888` sequences; `OA` programming uses `0xD900+` control/mask registers.

**Dependencies**
- Depends on Mesa Intel perf metric infrastructure that parses this XML and emits runtime metric sets.
- Depends on MDAPI-compatible schema fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`, GUIDs).
- Depends on platform symbols/macros (`$GtSlice*`, `$Gpu*`) provided by surrounding metric system/context.

**Integration role**
- Acts as declarative hardware/perf wiring for Meteor Lake GT3 in Mesa’s Intel perf pipeline.
- Provides a large catalog of selectable OA sets for profiling tools and driver query interfaces.
- Pairing pattern indicates mirrored instrumentation for slice0 vs slice1 to cover all XE cores.

**Risks / correctness concerns**
- High copy-paste risk: many near-identical sets with index remapping (`B/C` lane swaps per XE core).
- Misaligned `availability` vs equation lane mapping would silently attribute counters to wrong core/slice.
- `register_config` mistakes (wrong value order/address) can invalidate entire set behavior.
- GUID uniqueness and set-name consistency are critical for tooling interoperability.
- Normalization counters dividing by clocks/time require upstream safeguards for zero/invalid samples.

**Study notes**
- Strong mirrored-pair structure: e.g., `Ext17/18`, `23/24`, `31/32`, `35/36`, `39/40`, `53/54`, `57/58` map slice0 to slice1 variants.
- Some sets are intentionally partial/core-subset focused (e.g., `Ext43/44`, `Ext45/46` cover specific XECore ranges).
- Chunk ends mid-`Ext58` `NOA` table, so full closure/validation of that set is outside this partial view.

### Chunk 4: `chunk-8a055b81cb26-00004-of-00011`

### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (`chunk-8a055b81cb26-00004-of-00011`)

**Purpose**
- This chunk defines many MTLGT3 OA metric `set`s (`Ext61` through `Ext96`, partial), each bundling:
  - logical counters (name, equation, units, availability)
  - low-level `register_config` programming for `NOA` and `OA`.
- It maps hardware counter wiring into user-facing metrics for GPU profiling.

**Important symbols / configuration**
- Repeated base counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Per-set identity/metadata:
  - `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter equation language uses ops like:
  - `READ`, `UADD`, `FADD`, `UMUL`, `FDIV`, `UDIV`.
- Hardware mux programming is dominated by:
  - `NOA` writes to `0x00009884` / `0x00009888` (+ `0x00000D04` setup),
  - `OA` control/mask writes to `0x0000D9xx`, `0x0000DC40`, `0x0000DD40`, `0x00002B2C`.
- Availability gates partition counters by XeCore topology:
  - `$GtSlice0XeCore[0-3]`, `$GtSlice1XeCore[0-3]`.

**Metric families appearing in this chunk**
- XVE SLM fence / atomic message counts.
- Dataport input-available and output-ready percentages.
- Dataport byte read / byte write volumes.
- Dataport texture cache access / hit counts.
- XVE Dataport read/write/atomic message counts.
- Dataport register response counts.

**Dependencies**
- Depends on Mesa Intel perf metric ingestion/generation pipeline (XML parser + OA metric compiler).
- Depends on MDAPI naming/metadata conventions (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`).
- Depends on correct MTLGT3 hardware register semantics for OA/NOA mux programming.

**Integration role**
- Serves as a chipset-specific metric catalog used by runtime profiling tools.
- `ExtNN` sets appear to split a larger metric space into selectable hardware-programmable bundles, often separating slice0 vs slice1 and XeCore subsets.

**Risks / review hotspots**
- High copy/paste risk in large hex register sequences; subtle lane/slice swaps are easy to introduce.
- Mixed numeric semantics across similar counters (`uint64` vs `float`, `U*` vs `F*`) can cause consistency bugs.
- OA masks differ across sets; incorrect mask bits can silently zero or alias counters.
- Availability predicates must match equation channel mapping (`B`/`C` lanes), otherwise counters can report wrong-core data.
- This is a partial chunk (ends mid-`Ext96` `register_config`), so structural completeness cannot be validated here.

**Study notes**
- Read sets in pairs/groups: many are mirrored between slice0 and slice1 with channel remaps.
- Validate each counter family by tracing:
  1. equation lanes (`B n`/`C n`)
  2. availability gate
  3. corresponding NOA mux writes.
- Treat `hw_config_guid` as stable external contract IDs when comparing revisions.

### Chunk 5: `chunk-8a055b81cb26-00005-of-00011`

### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk `00005/00011`)

**Purpose**
- Defines many MTLGT3 OA metric sets (`Ext97` through at least `Ext120`) for Intel GPU performance collection.
- Each `<set>` bundles user-facing counters plus low-level `NOA` and `OA` register programming needed to emit those counters.

**Important symbols / configuration**
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Metric equations use the OA expression DSL (`B/C <idx> READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`), mapping hardware counter lanes to derived metrics.
- Per-set routing/scope is controlled via `availability` guards such as:
  - `$GtSlice0XeCoreN`, `$GtSlice1XeCoreN`, `$GtSlice0`, `$GtSlice1`
  - `$SliceMask ... AND` for L3 node-specific counters.
- `mdapi_*` metadata is present for tooling/API grouping (`VK OGL OCL IO`, usage flags, hw unit types).
- Hardware programming pattern:
  - `register_config type="NOA"` writes many `0x9884/0x9888` selector/data sequences.
  - `register_config type="OA"` programs OA mux/flex registers (`0xD900+`, `0xD940+` masks).

**Observed metric themes in this chunk**
- Dataport request counts (`XVE_DATAPORT_*`).
- Sampler readiness / stall / cache access-miss.
- Thread dispatch stall/input/queue activity.
- Async GPGPU + task shader exit/threadgroup counts.
- Threadgroup dispatch resource stall.
- AMFS and render cache (L3 node) hit/read/write + readiness.
- Pixel post-process input availability.

**Dependencies**
- Depends on Mesa Intel perf/OA metric parser and expression evaluator understanding this XML schema and DSL tokens.
- Depends on MDAPI consumer conventions (`symbol_name`, `hw_config_guid`, `mdapi_group`, `mdapi_usage_flags`).
- Hardware/driver dependence is strict: addresses, bitfields, and mux masks are MTLGT3-specific.

**Integration role**
- Acts as a declarative metric catalog consumed by Intel perf query infrastructure to expose selectable counter sets to profiling tools.
- `hw_config_guid` likely identifies set configurations externally (tooling/driver matching).

**Risks / correctness concerns**
- Very high fragility: small mistakes in register sequences or OA masks can silently corrupt metrics.
- Cross-slice/core aliasing risk: many near-duplicate sets differ only by lane/index mapping.
- Partial-chunk caveat: chunk begins/ends mid-XML, so some set boundaries and surrounding validation context are not visible.
- Potential typo-like naming inconsistencies (e.g., extra spaces/underscores in a few counter names) may affect downstream expectations if strict matching is used.

**Study notes**
- Best reading strategy: treat each `ExtNN` as a template instance and diff by:
  1. `availability` scope,
  2. equation lane mapping (`B/C idx`),
  3. OA mux mask block (`0xD940+`).
- Build a quick table: `set -> metric family -> slice/core coverage -> counter lanes` to catch mapping mistakes.
- Validate repeated baseline counters are identical across sets; focus review effort on `NOA` programming and OA mask deltas.

### Chunk 6: `chunk-8a055b81cb26-00006-of-00011`

### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00006-of-00011)

**Purpose**
- This chunk defines many MTLGT3 OA metric sets (`Ext121` through `Ext153`, plus tail of prior set), each bundling:
  - Public counter metadata (`name`, `description`, `units`, `equation`, `availability`, MDAPI tags).
  - Hardware programming blocks (`register_config type="NOA"` and `type="OA"`).
- It is a declarative mapping from low-level OA/NOA mux programming to high-level GPU performance metrics consumed by Mesa/MDAPI tooling.

**Important symbols and configuration**
- Common baseline counters repeated in every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Equation DSL patterns used heavily:
  - `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `USUB`.
  - Counter lanes `B n` / `C n` compose final metrics.
- Availability gating is central:
  - `$GtSlice0`, `$GtSlice1`, `$GtSlice1XeCore*`, and `$SliceMask ... AND`.
- Register programming pattern:
  - NOA writes mostly through `0x00009884` (selector/control) and `0x00009888` (payload stream), seeded by `0x00000D04`.
  - OA programming uses `0x0000D900+` range (`D904`, `D914`, `D940+`) to set report format/mux masks.
- Metric families in this chunk:
  - `Ext121`: pixel post-process input availability per XeCore.
  - `Ext122`: AMFS shading requests + color-pipe cache-latency/output-ready.
  - `Ext123`: AMFS L3 access/atomic + clipper + pixel backend L3 node readiness/stalls.
  - `Ext124`/`Ext125`: vertex-fetch/clipper/VS/PS readiness per slice.
  - `Ext126`/`Ext127`: stripsfan/clipper/rasterizer activity per slice.
  - `Ext128`/`Ext129`: URB read/write/cross-slice reads.
  - `Ext130`-`Ext133`: early depth/stencil fail (promoted vs non-promoted) per ZPIPE.
  - `Ext134`-`Ext141`: HiZ depth-test ambiguous (NP/P) per ZPIPE.
  - `Ext142`-`Ext149`: HiZ depth-test fail (NP/P) per ZPIPE.
  - `Ext150`-`Ext153`: HiZ depth-test pass (P) per ZPIPE (last set truncated in this chunk).

**Dependencies and integration role**
- Depends on Mesa Intel perf equation evaluator and OA report decoder understanding this XML schema and equation DSL.
- Depends on platform symbols (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice masks) resolved at runtime.
- Integrates as one segment of the MTLGT3 metric database used by Vulkan/OpenGL/OpenCL/IO perf consumers (`mdapi_supported_apis`).

**Risks / correctness concerns**
- High risk of silent metric corruption if any NOA/OA hex value or lane index is wrong.
- Repeated per-slice/per-zpipe sets are copy-variant heavy; prone to off-by-one lane or wrong availability mask.
- Units/semantics are not always intuitive (`bytes` used for bitfield-style weighted sums), so downstream interpretation can be wrong.
- Partial chunk ends mid-`Ext153`; full validation needs adjacent chunks.

**Study notes**
- Read these sets as templated variants: same conceptual metric replicated across slice/ZPIPE with changed lane wiring.
- When reviewing, diff paired sets (`Slice0` vs `Slice1`, `ZPIPE0..3`) to spot accidental lane/mask drift.
- For debugging runtime values, verify both layers:
  - OA report field selection (`D94x/D95x...` masks).
  - NOA mux routing stream (`0x9888` sequence).

### Chunk 7: `chunk-8a055b81cb26-00007-of-00011`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk `00007/00011`)

### Purpose
This chunk defines multiple **MTLGT3 OA metric sets** (`Ext154` through partial `Ext176`) for Intel GPU performance telemetry.  
Each `<set>` packages:
- human/API metadata (`name`, `symbol_name`, `mdapi_supported_apis`, `hw_config_guid`)
- counter formulas (`equation`, `units`, `semantic_type`, `availability`)
- low-level programming payloads (`register_config type="NOA"` and `type="OA"`)

### Important symbols/configuration seen
- Common baseline counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - `GPU_TIME 0 READ ... UDIV`, `GPU_CLOCK 0 READ`
  - `B/C <idx> READ` with `UADD`, `UMUL`, `FDIV`
- Availability gating:
  - `$GtSlice0`, `$GtSlice1`, `$GtSlice*XeCore*` controls per-slice/per-XeCore exposure.
- Register programming structure:
  - Heavy NOA mux programming via `0x00009884`/`0x00009888` sequences
  - OA control/mask registers at `0x0000D900+` (including `D940..D97C` masks in many RT/XVE sets)
- API-facing metadata:
  - `mdapi_supported_apis="VK OGL OCL IO"` across sets
  - unique `hw_config_guid` per set for selection/lookup

### Thematic groups in this chunk
- `Ext154`: HiZ/IZ subspan latency + IZ output readiness (slice0/1 split).
- `Ext155–156`: command parser busy/dispatch/flush (compute/render/copy engines).
- `Ext158–170`: ray tracing metrics, often split into slice0 variants then slice1 variants:
  - input ray count
  - closest-hit / miss / any-hit / callable / intersection thread dispatch
  - traversal output ray count
- `Ext171–172`: RT pipeline detail counters:
  - quad-test count, transform count, request collision, message stall
- `Ext173–176` (partial): XVE stall diagnostics by reason (ALU writeback, barrier, inst fetch, SBID, control, shared-function hold) per XeCore.

### Dependencies and integration role
- Depends on Intel OA/NOA hardware counter routing semantics and Mesa’s metric equation interpreter.
- Acts as a **declarative source** for runtime metric-set selection/programming in Intel perf tooling (and MDAPI-facing integrations).
- `hw_config_guid` + set name/symbol are key integration anchors for external profiler/UI mapping.

### Risks / quality concerns in this chunk
- Very high copy/paste density across near-duplicate sets (slice0 vs slice1) increases risk of:
  - wrong `availability` guard
  - wrong register lane/index pairing (`B/C` index mismatch)
  - stale GUID or symbol drift
- Semantic consistency risk:
  - some counters described as “Percentage of time” but stored as `uint64`/`events` (e.g., RT request collision), while others use `float`/`percent`; this may be intentional but is easy to misinterpret downstream.
- OA mask blocks (`D940..D97C`) vary by set; incorrect bitmask would silently corrupt readings.
- Chunk is truncated at `Ext176` NOA block end, so full set integrity cannot be verified from this slice alone.

### Study notes
- Treat each `Ext###` as a hardware-programming profile + formula bundle, not just formulas.
- For review/debug, diff adjacent slice-paired sets (`Ext159` vs `Ext160`, `Ext171` vs `Ext172`, etc.) to verify only expected lane/slice remapping changed.
- Build a quick cross-check matrix: `{counter symbol -> equation source index -> availability -> NOA mux pattern}` to catch silent mapping errors.

### Chunk 8: `chunk-8a055b81cb26-00008-of-00011`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (bytes 1835008–2097152)

### Purpose
This chunk defines many `MTLGT3` OA metric sets (`Ext177`…`Ext203`) for Intel GPU performance telemetry.  
It maps human-readable counters to low-level OA/NOA mux programming and counter equations.

### Important symbols/configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME` scaled by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks / GpuTime`)
- Set metadata fields:
  - `chipset="MTLGT3"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - unique `hw_config_guid` per set
- Counter gating and topology:
  - `availability` guards like `$GtSlice0XeCore*`, `$GtSlice1XeCore*`, `$GtSlice0/$GtSlice1`
- Equations use OA DSL ops (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`), with `B`/`C` lane selections.
- Two register blocks per set:
  - `register_config type="NOA"`: mux/select programming via `0x00009884/0x00009888` and related control writes.
  - `register_config type="OA"`: OA report format/select masks (`0xD900+` range).

### Metric families visible in this chunk
- `Ext177–180`: XVE stall reason percentages per XeCore/thread (ALUWR, BARRIER, INSTFETCH, SBID, CONTROL, etc.).
- `Ext181–184`: XVE instruction issue + PIPESTALL + render cache alloc (`L3NODE0/1`) variants.
- `Ext185–189`: Ray Tracing load/store cache read/write message counts by XeCore.
- `Ext190–191`: Pixel post-process input availability (`CPIPE0..3`) split by slice.
- `Ext192–193`: RT input availability + RT traversal step ray counts by XeCore.
- `Ext195–196`: XVE multiple-pipe-active % + GPGPU dispatch clocks.
- `Ext198–201`: SLM access counters by bank (`BANK0/1`) and slice/XeCore split.
- `Ext202–203`: GPU memory L3 write invalidation counters (`SQIDI0/1`).

### Dependencies / integration role
- Depends on Mesa Intel perf OA infrastructure that parses this XML and emits query configs.
- Hardware-coupled to Meteor Lake GT3 OA/NOA register semantics.
- Integrates with MDAPI-facing metric exposure (names/usages/APIs) for tools/profilers.

### Risks / review points
- High copy-edit risk: many near-identical sets with subtle lane/register differences.
- Lane mapping consistency should be validated (some XeCore mappings are non-sequential and may be intentional).
- OA mask blocks (`0xD940+`) vary by set; wrong masks can silently misdecode reports.
- Availability predicates must match actual topology; otherwise counters may appear on unsupported cores.
- Chunk is partial and ends mid-`Ext203`, so full-set correctness cannot be confirmed here.

### Study notes
- Strong mirror pattern between Slice0 and Slice1 sets: core-index nibble shifts in NOA writes (`0x00x...` vs `0x00Ax/0x00Cx/0x00Ex...` style families).
- To understand one set quickly, trace:
  1. `counter equation` lane usage (`B/C slot`)
  2. corresponding NOA mux writes in `0x9888`
  3. OA `0xD94x` masks defining report packing/unpacking.

### Chunk 9: `chunk-8a055b81cb26-00009-of-00011`

## CHUNK Research Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00009-of-00011)

### Purpose
This chunk defines many **MTLGT3 OA metric sets** (`<set name="Ext...">`) for Intel GPU performance profiling. Each set combines:
- high-level counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`),
- domain-specific counters (RT traversal/cache, pixel depth paths, SLM conflicts, L3/ICache/AMFS/XVE traffic),
- hardware programming blocks (`register_config type="NOA"` and `type="OA"`).

### Important symbols and configuration
- Repeated baseline counters:
  - `GpuTime` from `GPU_TIME` + `$GpuTimestampFrequency`.
  - `GpuCoreClocks` from `GPU_CLOCK`.
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`.
- Heavy use of **availability guards**:
  - `$GtSlice0XeCore*`, `$GtSlice1XeCore*`, `$GtSlice0`, `$GtSlice1`, `$SliceMask ...`.
- Equation DSL primitives seen: `READ`, `UADD`, `UMUL`, `UDIV`, `AND`, `<<`.
- Register programming pattern:
  - `0x00000D04` initialization (`0x00000200`) appears consistently.
  - `0x00009884` acts like selector/page control.
  - `0x00009888` carries long NOA command/value streams.
  - OA control/mux registers around `0x0000D900..0x0000D97C` (+ occasional `0xD90C`, `0xD908`).

### Metric families present in this chunk
- **RT metrics**:
  - internal node ray count (`Ext204`, `Ext206`),
  - instance node ray count (`Ext205`, `Ext207`),
  - quad leaf/procedural node ray count (`Ext212`–`Ext215`),
  - BVH cache miss (RayQuery-only) (`Ext220`).
- **Raster/pixel depth path metrics**:
  - post-rasterizer lit 2x2 early-depth (`Ext225`, `Ext226`),
  - post-rasterizer lit 2x2 late-depth (`Ext227`, `Ext228`).
- **Memory/locality/conflict metrics**:
  - SLM bank conflicts (`Ext229`–`Ext232`),
  - L3 misses per bank (`Ext236`),
  - AMFS L3 writes + XVE dataport fence messages (`Ext237`),
  - GPU memory L3 reads (SQIDI0/1) (`Ext239`, `Ext240`).
- **Instruction cache metrics**:
  - ICache hit/miss bank0 (`Ext500`), bank1 (`Ext501`), bank2 (`Ext502`, partial).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA infrastructure that parses this XML and emits metric set definitions for runtime OA programming.
- `hw_config_guid` per set is key for MDAPI/tooling compatibility.
- Intended consumers include profiling paths for `VK OGL OCL IO` (from `mdapi_supported_apis`).

### Risks and fragility
- Very high **copy/paste sensitivity**: many near-identical sets differ by tiny constants (example patterns like `...0E35` vs `...0E37`, altered OA masks).
- **Core/slice remapping complexity**: some sets switch `B` vs `C` channels and reverse lane ordering between slices.
- **Magic constants** dominate NOA/OA config; semantic intent is not self-describing.
- Chunk is partial (starts/ends mid-stream), so full set validity and surrounding context are not verifiable from this view alone.

### Study notes
- Build a diff matrix by set ID (`Ext204...Ext502`) to isolate only changing fields (counter equations, availability, NOA words, OA masks).
- Treat NOA streams as structured packets grouped by `0x00009884` mode changes; this helps avoid misreading long hex runs.
- Validate per-slice/per-core symmetry explicitly; several sets intentionally mirror with reordered channels.

### Chunk 10: `chunk-8a055b81cb26-00010-of-00011`

### `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00010-of-00011)

- **Purpose in this chunk:** Defines many MTLGT3 OA metric sets (`Ext503` through at least `Ext547`) with per-set counters plus low-level `NOA`/`OA` register programming used to collect those counters.
- **What this partial region contains:**  
  - Tail of a previous set’s register config, then full/repeating set blocks.  
  - Sets for multiple metric families: `ICACHE_*`, `SLM_BYTE_READ_*`, `SLM_BYTE_WRITE_*`, `LOAD_STORE_CACHE_BYTE_READ_*`, `LOAD_STORE_CACHE_BYTE_WRITE_*`.
- **Core symbols repeated across nearly all sets:**  
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.  
  - Equations use `GPU_TIME`, `GPU_CLOCK`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
- **Important counter expression model:**  
  - Metric equations combine raw mux outputs (`B n READ`, `C n READ`) with `UMUL`/`UADD` to reconstruct byte totals from bucketed/encoded hardware counts.
- **Availability gating:**  
  - Many counters are guarded by topology predicates like `$GtSlice0XeCore0` … `$GtSlice1XeCore3`, indicating per-XeCore exposure depends on hardware slice/core presence.
- **Configuration primitives:**  
  - `register_config type="NOA"` writes mostly to `0x00009884`/`0x00009888` (mux/select programming) plus `0x00000D04` init.  
  - `register_config type="OA"` writes OA control registers (`0xD900`..`0xD97C`, `0xDC40`, `0xDD40`, `0x2B2C`), with per-set differences in masks (for example `0xF0800000` vs `0x00800000` in `D904/D914`).
- **Metadata/integration hooks:**  
  - Each set has unique `hw_config_guid`, `symbol_name`, `underscore_name`, and `mdapi_supported_apis="VK OGL OCL IO"`.  
  - Intended for Mesa Intel perf/MDAPI metric-set registration and runtime OA configuration selection.
- **Dependency notes:**  
  - Depends on the OA equation interpreter semantics (`READ`, `UMUL`, `UADD`, `UDIV`) and external symbol definitions (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, topology booleans).  
  - Strongly coupled to MTLGT3 hardware register layout and mux programming contract.
- **Observed structure pattern:**  
  - High symmetry across XeCore indices: same formula families repeated with shifted `B/C` lane selections and matching NOA sequences.  
  - Suggests semi-generated content where per-core variants are expanded mechanically.
- **Risks / review hotspots:**  
  - Large volumes of magic register constants are brittle; single-bit mistakes can silently corrupt metrics.  
  - Copy/paste drift risk across near-duplicate sets (lane swaps, wrong availability tag, wrong GUID).  
  - Partial-chunk boundary risk: this chunk ends mid-`Ext547` NOA block, so completeness/valid XML cannot be verified from this slice alone.
- **Study notes:**  
  - Best way to validate is diffing sibling sets by family (`Ext516/517`, `Ext518/519`, etc.) to confirm only expected lane/core permutations change.  
  - Track mapping between metric names (“BANK0/BANK1”, “READ/WRITE”, XeCore id) and their `B/C` lane formulas to catch semantic mismatches quickly.

### Chunk 11: `chunk-8a055b81cb26-00011-of-00011`

## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00011-of-00011)

### Purpose
- This tail chunk defines multiple **MTLGT3 OA metric sets** (`Ext604`, `Ext1000`–`Ext1007`, `Ext1010`) used for Intel GPU performance collection.
- It focuses on **Xe Vector Engine (XVE)** activity/stall/instruction breakdowns, plus one 3D/sampler/output-merger set (`Ext1010`).
- It also contains hardware programming blocks (`register_config`) for `OA`, `NOA`, and `FLEX` to mux the right counters into OA reports.

### Important symbols and configuration
- Common baseline counters repeated in each set:
  - `GpuTime` from `GPU_TIME`
  - `GpuCoreClocks` from `GPU_CLOCK`
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`
- Set IDs and binding:
  - Each set has `chipset="MTLGT3"` and unique `hw_config_guid`.
  - `mdapi_supported_apis="VK OGL OCL IO"` signals intended cross-API exposure.
- Equation style:
  - Stack/RPN-like equations (`READ`, `UMUL`, `UDIV`, `FDIV`) convert raw OA slots (`A n`, `B n`, `C n`) into events/percentages.
- Notable set themes:
  - `Ext604`: threadgroup dispatch queue active cycles by per-XE-core lanes (`B`/`C` slots), with slice/core availability gates.
  - `Ext1000`: aggregate XVE activity/stall/threads occupancy and ALU0/ALU1/XMX/SEND/CONTROL utilization.
  - `Ext1001`: ALU0/ALU1 instruction execution split by shader stage (VS/HS/DS/FS/CS/async CS).
  - `Ext1002`: ray-tracing shader class split (AHS/CHS/MS) for ALU0/ALU1/SEND.
  - `Ext1003`: XVE active cycles split by stage families (VS/HS/DS/PS/CS/async/MS/TS/RT).
  - `Ext1004`: XVE stall cycles split by same stage families.
  - `Ext1005`: numeric datatype mix (FP16/FP32/FP64/INT16/INT32/MATH, XMX BF16/FP16/INT8).
  - `Ext1006`: SEND instruction split by stage (VS/PS/GS/HS/DS/CS/async/MS/TS + total).
  - `Ext1007`: GS/MS/TS-focused active/stall and ALU0/ALU1 execution.
  - `Ext1010`: sampler/raster/output counters (`SAMPLER_2X2_READ`, `PIXEL_WRITE`, `PIXEL_BLEND`, raster sample output, post-PS fail).

### Dependencies
- Relies on globally defined metric variables/macros from the full XML context:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`.
- Depends on OA/NOA/FLEX register programming support in Intel perf infrastructure and kernel driver interfaces.
- Availability guards (example: `$GtSlice0XeCore*`) depend on platform topology detection.

### Integration role
- This chunk is effectively a **catalog of selectable metric sets** consumed by Mesa Intel perf tooling and MDAPI-compatible clients.
- `hw_config_guid` + register programming define the hardware mux state; counter equations define how user tools interpret report fields.
- Repeated OA config blocks imply consistent report format while FLEX/NOA blocks specialize the measured signal group per set.

### Risks and gotchas
- Wrong FLEX/NOA programming can silently remap signals, yielding plausible-but-wrong metrics.
- Stage naming aliases (`FS` symbol uses `PS` in some symbols/underscore names) can confuse downstream mapping.
- Percent metrics normalized by `$GpuCoreClocks` and `$EuCoresTotalCount` require correct device constants; bad constants distort utilization.
- Some sets omit NOA/FLEX (or only OA), so expected depth varies by set.
- This is a partial chunk; full-file cross-check is needed before changing slot indices (`A/B/C n`) or GUID associations.

### Study notes
- Pattern to learn: most sets provide both **raw event counters** and corresponding **utilization percentages** from the same OA slot.
- Useful mental map:
  - `A` slots: main programmable signals (XVE/stage/datatype focus).
  - `B/C` slots in this chunk: per-core dispatch detail (`Ext604`).
  - `OA` block: stable report control/reset-style config across sets.
- For debugging, compare pairs like `XVE_*` event vs `XVE_*_UTILIZATION`; mismatches often indicate normalization/config issues rather than workload behavior.
