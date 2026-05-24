# Research: sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00006-of-00007_research.md` |
| 7 | 1572864-1805430 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml/chunk-d7f2939c3203-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d7f2939c3203-00001-of-00007`

## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml` (chunk `00001/00007`)

- **Purpose**
  - Defines Intel ARLGT1 OA metric sets for Mesa performance queries.
  - Encodes counters, derived equations, API exposure metadata, and low-level register programming for each metric set.

- **Important symbols/configuration**
  - Top-level: `metrics version="1729000998"`.
  - Per-set identity fields: `name`, `symbol_name`, `underscore_name`, `chipset="ARLGT1"`, `oa_format="256B_GENERIC_NOA16"`, `hw_config_guid`, `mdapi_supported_apis`.
  - Equation DSL is stack-style (`READ`, `UMUL`, `UDIV`, `FADD`, `FDIV`, etc.) over raw banks (`A/B/C`) and variables like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$GpuTimestampFrequency`.
  - Reusable baseline counters appear in most sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Register programming blocks per set:
    - `register_config type="NOA"`: mux/select programming for internal signals.
    - `register_config type="OA"`: OA report/counter routing and masks.
    - `register_config type="FLEX"`: additional programmable signal routing for some sets.
  - Availability gating is explicit in many counters (`$GtSlice0XeCore*`, `$SliceMask`, `$XeCoreMask`), so counters are topology-dependent.

- **Metric sets visible in this chunk**
  - `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `XveActivity`, `GpuBusyness`
  - `HDCAndSF`, `L3`, `RasterizerAndPixelBackend1`, `RasterizerAndPixelBackend2`
  - `RenderPipeProfile`, `Sampler` (`Sampler_Slice0`)
  - `TDL1`, `TDL2`, `TestOa`, `ComputeOverview`, `DataportReads`
  - Start of `DataportWrites` (truncated in this chunk)

- **Dependencies**
  - Mesa Intel perf/OA infrastructure that parses this XML and programs OA/NOA/FLEX registers.
  - Hardware counter report layout for `256B_GENERIC_NOA16`.
  - MDAPI-compatible metadata consumers (`mdapi_*` fields).
  - Runtime device/topology info for variable substitution and `availability` masks.

- **Integration role**
  - Acts as declarative source-of-truth for ARLGT1 performance observability.
  - Bridges raw OA counters to user-facing metrics used by Vulkan/OpenGL/OpenCL tooling and performance UIs.
  - Supports both broad overview sets and narrow pipeline diagnostics (L3, sampler, raster, thread dispatcher, dataport).

- **Risks / caveats**
  - Highly hardware-specific: wrong register values or masks can invalidate counters or conflict with OA programming.
  - Equation correctness is critical; small mistakes in scaling/divisors can silently skew metrics.
  - Some counters are diagnostic/test-oriented (`TestOa`) and not representative workload metrics.
  - Cross-set symbol reuse (same counter names in many sets) requires proper set scoping in consumers.
  - Chunk is partial; `DataportWrites` and later sets/closing structure are incomplete here.

- **Study notes**
  - Read each set in three passes: identity/intent -> equations -> register configs.
  - Treat `A/B/C` reads as raw hardware slots and equations as semantic lifting.
  - Compare sibling sets (`RasterizerAndPixelBackend1/2`, `TDL1/2`) to understand per-slice/per-Xe-core partitioning strategy.
  - Use `low_watermark`/`high_watermark` bottleneck counters as heuristics, not absolute truth.

### Chunk 2: `chunk-d7f2939c3203-00002-of-00007`

## Chunk Notes — `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml` (bytes 262144–524288)

### Purpose (in this chunk)
This segment defines many **ARLGT1 OA metric sets** for Intel GPU performance profiling, including:
- `L1ProfileSlmBankConflicts`
- `LoadStoreCacheProfile_XeCore0` / `_XeCore3`
- `SLMProfile_XeCore0` / `_XeCore3`
- `Ext1`, `Ext4`, `Ext5`, `Ext7`, `Ext8`, `Ext10`, `Ext11`, `Ext12`, `Ext13`, `Ext14`, `Ext17`, `Ext21`, `Ext23`, `Ext28`, `Ext31`
- Start of `Ext35` (truncated)

It is a declarative hardware-metrics catalog: counters + equations + register programming blobs.

### Important Symbols / Configuration
- Repeated baseline counters in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Counter equation DSL uses stack-like ops:
  - `READ`, `UADD`, `UMUL`, `UDIV`, `FADD`, `FDIV`, `UGT`, etc.
- Hardware scoping / gating:
  - `availability` expressions like `$SliceMask ... << AND`
  - Xe-core-specific guards like `$GtSlice0XeCore0`, `$GtSlice0XeCore3`
- Register blocks per set:
  - `register_config type="NOA"`: large mux/select programming sequences (`0x9884`/`0x9888` heavy usage)
  - `register_config type="OA"`: OA control/mux fields (`0xD900+`)
  - Some sets include `FLEX` config (`0xE458`, `0xE558`)
- Set identity metadata:
  - `symbol_name`, `underscore_name`, `hw_config_guid`, `oa_format="256B_GENERIC_NOA16"`

### Dependencies
- Depends on Intel OA/NOA hardware counter infrastructure and ARLGT1-specific register maps.
- Depends on Mesa Intel perf query tooling that parses this XML and emits runtime metric definitions.
- Depends on MDAPI-facing metadata fields (`mdapi_group`, usage flags, supported APIs) for external tooling interoperability.

### Integration Role
- Feeds query-set creation for profiling paths (Vulkan/OpenGL/OpenCL/IO tags present).
- Splits observability by domain:
  - L1/SLM conflicts and traffic
  - Load/store cache access/hit/read/write behavior
  - L3 bank-level access/hit/stall/busy/superq metrics
  - Sampler and dataport L3 attribution
  - XVE activity/occupancy/thread counts
- Xe-core variants (`_XeCore0` vs `_XeCore3`) show per-core instrumentation layouts with mostly parallel formulas but different selectors/availability.

### Risks / Gotchas
- Chunk begins/ends mid-structure (starts inside prior content, ends in `Ext35`), so full set completeness must be verified in neighboring chunks.
- High risk of silent metric corruption if NOA/OA register values are edited incorrectly; values are opaque and hardware-coupled.
- Inconsistent `mdapi_group` usage across similar counters (e.g., some in `GPU`, others `L1Cache`/`GTI/L3`) can confuse downstream grouping.
- Some OA configs differ materially (`0xD904 = 0x00800000` vs `0xF0800000` and extra `0xD940+` masks), implying nontrivial counter packing/bitfield extraction differences across sets.
- Repeated set names with variant symbols (e.g., same `name` but different `symbol_name`) require consumers to key by the right identifier.

### Study Notes
- Good first-pass map: group sets by subsystem (`SLM`, `LoadStore`, `L3`, `Sampler`, `Dataport`) and compare equations/register templates side-by-side.
- For each set, correlate:
  1. Counter equation sources (`A/B/C` lanes),
  2. NOA selector programming (`0x9884` page + `0x9888` payload),
  3. OA masks (especially when `0xD940+` appears).
- Validate how `$GtSlice0XeCore*` normalization/division affects cross-core comparability.

### Chunk 3: `chunk-d7f2939c3203-00003-of-00007`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml` (`chunk-d7f2939c3203-00003-of-00007`)

### Purpose
This chunk defines many ARLGT1 OA metric sets (`<set name="Ext39">` through at least `Ext102`, partial) for Intel Mesa perf telemetry. Each set packages:
- reusable timing/frequency counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)
- a focused metric family (XVE Load/Store, SLM, Dataport, Sampler, Thread Dispatch, cache behavior)
- matching `NOA` and `OA` register programming blocks to mux hardware signals.

### Important symbols/configuration
- Core schema fields: `chipset="ARLGT1"`, `oa_format="256B_GENERIC_NOA16"`, `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Per-counter metadata: `symbol_name`, `underscore_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, `availability`.
- Equation DSL patterns used heavily:
  - raw reads: `B n READ`, `C n READ`
  - aggregation: `UADD` / `FADD`
  - scaling/ratios: `UMUL`, `UDIV`, `FDIV` (e.g. `% = signal * 100 / GpuCoreClocks`)
  - byte conversion: multiply message counts by `32` or `64`.
- Availability gating: `$GtSlice0XeCore{0..3}` splits counters by XeCore lanes.
- `mdapi_hw_unit_type` alternates between `gpu` and `dualsubslice`, affecting consumer interpretation.

### Metric families present in this chunk
- XVE ↔ Load Store Cache: write/fence/atomic/register request/register response counts.
- XVE SLM: read/write/fence/atomic message counts.
- Dataport flow: input available, output ready, byte read/write, read/write/atomic message counts, register request/response counts.
- Dataport cache: texture cache access/hit.
- Sampler: output ready, input available, memory-latency stall, texture cache access/miss.
- Thread Dispatch: stall and input-available percentages.

### Dependencies and integration role
- Depends on Mesa Intel perf OA infrastructure that parses this XML and programs OA/NOA mux registers.
- Depends on symbol/macros resolved elsewhere (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GpuCoreClocks`, availability macros).
- MDAPI-facing fields (`mdapi_*`) indicate intended export/compatibility to external profiling tools.
- Register programming is tightly coupled to ARLGT1 hardware signal maps; consumers rely on exact bit patterns.

### Risks / review flags
- Very high duplication across sets and XeCore partitions; easy to introduce copy/paste drift.
- Mixed numeric typing for semantically similar counters (example: some register response counters use `uint64`, others `float` with `FADD/FDIV`) could create downstream consistency issues if not intentional.
- OA/NOA hex sequences are opaque and brittle; small edits can silently invalidate signal routing.
- This chunk ends mid-`Ext102` register block, so completeness/correctness of trailing config cannot be validated from this view alone.

### Study notes
- Treat each `ExtNN` set as a pre-baked mux profile for one diagnostic question.
- Read counters and register blocks together: equations tell “how to compute,” NOA/OA tells “what is being sampled.”
- For interpretation, first normalize by `GpuCoreClocks`/`GpuTime`, then compare per-XeCore skew to identify localized bottlenecks.
- Cross-family combinations are especially useful:
  - Dataport input/output + cache hit/miss + XVE message counts
  - Sampler input/output + memory-latency stall + cache miss
  - Thread dispatch stall + upstream sampler/dataport availability.

### Chunk 4: `chunk-d7f2939c3203-00004-of-00007`

### Chunk `chunk-d7f2939c3203-00004-of-00007` (`oa-arlgt1.xml`)

**Purpose**
- This chunk defines many ARLGT1 OA metric sets (`Ext104` through partially shown `Ext161`) used to program Intel GPU OA/NOA counters for profiling.
- Each `<set>` packages human-facing counters plus low-level register programming (`register_config type="NOA"` and `type="OA"`).

**Important symbols/configuration**
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Set metadata pattern:
  - `chipset="ARLGT1"`, `oa_format="256B_GENERIC_NOA16"`, unique `hw_config_guid`.
- Counter expression VM tokens used heavily: `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`.
- Availability gating is central:
  - Per-core: `$GtSlice0XeCore0..3`
  - Slice-wide: `$GtSlice0`
  - Masked topology: `$SliceMask ... AND`
- Register programming pattern:
  - Frequent NOA control addresses `0x00000D04`, `0x00009884` (selector), `0x00009888` (payload stream), ending with `0x74010002`.
  - OA programming baseline at `0xD900/0xD904/0xD910/0xD914/...`; some sets add `0xD940+` filter/mux masks.

**Dependencies and integration role**
- Consumed by Mesa Intel perf/OA pipeline (XML-driven metric definitions compiled/loaded into runtime metric sets).
- Depends on ARLGT1 hardware register map semantics and OA report layout (`256B_GENERIC_NOA16`).
- Depends on shared symbolic variables provided by perf runtime (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/core availability symbols).

**What this chunk covers functionally**
- Thread/task/GPGPU dispatch and exits across Xe cores (`Ext104–107`).
- Thread-dispatch activity and queue occupancy (`Ext113`), resource stalls (`Ext116`).
- AMFS/color/render-cache/backend pipeline health (`Ext118`, `Ext122`, `Ext123`).
- Geometry/front-end flow (vertex fetch, clipper, stripsfan, rasterizer, URB) (`Ext124`, `Ext126`, `Ext128`).
- Depth/HiZ promoted vs non-promoted ambiguity/fail/pass split by ZPIPE0/1 (`Ext130`, `131`, `134`, `135`, `138`, `139`, `142`, `143`, `146`, `147`, `150`, `151`, `154`).
- Command parser engine utilization/events (`Ext155`).
- Ray tracing lane/ray/thread dispatch metrics by Xe core (`Ext158`, `159`, partial `161`).

**Risks and study notes**
- High copy/paste symmetry across ZPIPE/XECORE variants: easy to introduce wrong selector (`0x9884`) or swapped equations while still looking valid.
- OA/NOA register payloads are opaque and fragile; small hex edits can silently invalidate metric meaning.
- Several counters report “bytes” via weighted bitfield reconstruction equations; units should be sanity-checked during validation.
- Chunk ends mid-definition (`Ext161` truncated), so full RT miss-thread set validation requires the next chunk.

### Chunk 5: `chunk-d7f2939c3203-00005-of-00007`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml` (`chunk-d7f2939c3203-00005-of-00007`)

### Purpose
This chunk defines many ARLGT1 OA metric `set`s (`Ext163` through start of `Ext205`) for Intel GPU performance telemetry, mainly focused on:
- Ray Tracing (RT) pipeline behavior
- XVE (Vector Engine) stall/issue metrics
- SLM and L3/memory activity
- Core timing baselines (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)

### Important symbols/configuration
- Repeated set metadata:
  - `chipset="ARLGT1"`, `oa_format="256B_GENERIC_NOA16"`, per-set `hw_config_guid`
  - `mdapi_supported_apis="VK OGL OCL IO"`
- Common baseline counters in almost every set:
  - `GpuTime` via `GPU_TIME ... $GpuTimestampFrequency UDIV`
  - `GpuCoreClocks` via `GPU_CLOCK 0 READ`
  - `AvgGpuCoreFrequency` via `$GpuCoreClocks / $GpuTime`
- Per-XeCore partitioning pattern:
  - Metrics often split across `Xecore0..3`
  - Availability gates like `$GtSlice0XeCoreN`
- Equation DSL patterns:
  - Event aggregation: `B i READ B j READ UADD`, `C i READ ... UADD`
  - Percent normalization: `... 100 UMUL $GpuCoreClocks FDIV`
- Config blocks:
  - `register_config type="NOA"`: dense low-level mux/programming sequences (`0x9884/0x9888` heavily used)
  - `register_config type="OA"`: report layout/filter programming (`0xD900+` range)

### Notable metric families in this chunk
- RT dispatch and traversal:
  - `RT_ANY_HIT_THREAD_RAY_DISPATCH_*` (`Ext163`)
  - `RT_INTERSECTION_THREAD_RAY_DISPATCH_*` (`Ext165`)
  - `RT_CALLABLE_THREAD_RAY_DISPATCH_*` (`Ext167`)
  - `RT_TRAVERSAL_OUTPUT_RAY_COUNT_*` (`Ext169`)
  - `RT_TRAVERSAL_STEP_RAY_COUNT_*`, `RT_INPUT_AVAILABLE_*` (`Ext192`)
  - `RT_INTERNAL_NODE_RAY_COUNT_*` (`Ext204`)
  - LSC message counts (`Ext184` read, `Ext188` write)
- XVE execution/stall:
  - Fine-grained stall reasons per core/thread (`Ext173`..`Ext176`)
  - Pipestall and inst-issued totals (`Ext177`, `Ext181`, `Ext182`)
  - Multi-pipe active + GPGPU dispatch (`Ext195`)
- Memory/SLM:
  - `SLM_ACCESS_COUNT_BANK0_*` (`Ext200`) and `BANK1_*` (`Ext201`)
  - `GPU_MEMORY_L3_WRITE_SQIDI0/1` (`Ext202`, `Ext203`)
- Pixel backend:
  - `PIXEL_POST_PROCESS_INPUT_AVAILABLE_CPIPE0/1` (`Ext190`)

### Dependencies
- Depends on Mesa Intel perf infrastructure that:
  - Parses XML sets/counters
  - Interprets equation DSL tokens (`READ`, `UADD`, `FDIV`, variable refs)
  - Programs OA/NOA registers per `register_config`
- Runtime dependency on ARLGT1 hardware topology and availability macros (`$GtSlice0XeCoreN`, `$SliceMask`, etc.).
- MDAPI tooling depends on names/groups/usage flags for external profiling consumers.

### Integration role
This chunk is a hardware metric catalog segment used to instantiate selectable OA metric sets. Each `Ext*` set is a pre-baked counter multiplexing profile; tools choose a set, program registers, and decode report fields according to these definitions.

### Risks / review points
- High copy-paste risk: many near-identical sets differ by a few register values or mask bits.
- Semantic mismatch risk:
  - Some descriptions say “percentage of time” but `semantic_type` may still be `event` in related counters.
  - `mdapi_hw_unit_type` varies (`gpu`, `dualsubslice`, `slice`) and must match actual scope.
- Gating risk: wrong `availability` macro can expose invalid counters on unsupported XeCore/slice layouts.
- OA/NOA coupling risk: equation field indices (`B/C n`) must stay aligned with programmed mux routes.
- Chunk ends mid-`Ext205`; full validation requires adjacent chunks.

### Study notes
- Treat each `Ext*` as “metric intent + mux recipe + OA format mapping.”
- For debugging, compare sibling sets (e.g., `Ext184` vs `Ext188`) to isolate only changed signal routes.
- Build a quick map of:
  - Counter name → equation slots (`B/C`)
  - OA register masks (`D940+`) per set
  - Availability scope (XeCore/slice/global)
- Validate percent counters by checking denominator consistency (`$GpuCoreClocks`) across sets.

### Chunk 6: `chunk-d7f2939c3203-00006-of-00007`

## CHUNK Notes — `oa-arlgt1.xml` (`chunk-d7f2939c3203-00006-of-00007`)

**Source:** [oa-arlgt1.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml)

- **Purpose**
  - Defines many ARLGT1 OA metric sets (`<set name="Ext...">`) used by Intel GPU performance collection.
  - Each set packages counters plus hardware programming (`NOA`/`OA` register_config) to expose one focused metric family.

- **Important symbols/configuration**
  - Common baseline counters in nearly every set:
    - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
    - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
    - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`, capped by `$GpuMaxFrequency`)
  - Set-level identifiers:
    - `chipset="ARLGT1"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
  - Strong per-XeCore partitioning via availability gates like `$GtSlice0XeCore0..3` and `$GtSlice0`.
  - Metric families visible in this chunk:
    - RT traversal and cache (`Ext212`, `Ext214`, `Ext220`)
    - L1/L3 and memory/GTI signals (`Ext223`, `Ext237`, `Ext238`, `Ext239`, `Ext240`)
    - Pixel lit counts early/late depth (`Ext225`, `Ext227`)
    - SLM conflicts/bytes (`Ext229`, `Ext231`, `Ext508..511`)
    - Async GPGPU threadgroup counts (`Ext300`, `Ext301`)
    - ICache hit/miss by bank and XeCore (`Ext500..503`)
    - Load/Store cache byte read/write by bank/XeCore (`Ext516..523`, with `Ext523` cut off in this chunk)
  - Register programming pattern:
    - Heavy use of `0x00009884`/`0x00009888` NOA mux sequences.
    - OA control/mux registers around `0xD900`-`0xD97C` and occasionally `0xD90C`.

- **Dependencies**
  - Depends on Mesa Intel perf OA equation engine (`READ`, `UADD`, `UMUL`, `UDIV`, bitwise ops).
  - Depends on runtime hardware vars/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*`, `$SliceMask`).
  - Consumed through MDAPI/Intel perf query plumbing for Vulkan/OpenGL/OpenCL/IO profiling paths.

- **Integration role**
  - These sets are the low-level metric definitions that driver tooling selects by `symbol_name`/GUID.
  - Register configs must match equations exactly; they define what lands in `A/B/C` counter lanes used by expressions.

- **Risks**
  - High copy/paste risk across near-duplicate Ext sets (bank index or XeCore selector mismatches are easy).
  - Equation/register mismatch risk: same expression form reused with different NOA selectors.
  - Availability-mask mistakes can silently expose invalid counters on unsupported slices/subslices.
  - Chunk is partial and ends mid-`Ext523`, so full set integrity cannot be confirmed here.

- **Study notes**
  - Read these Ext sets as templated families: compare only the selector words that change (`0x...20006/0D/14/1B`, core index `08/09/0A/0B`, etc.).
  - Weighted-sum equations (powers of 2 multipliers) indicate packed bucket/bitfield decode rather than simple counts.
  - For verification, pair each Ext set’s equations with its `NOA` selector writes before trusting semantic labels.

### Chunk 7: `chunk-d7f2939c3203-00007-of-00007`

### CHUNK `chunk-d7f2939c3203-00007-of-00007` — `sources/graphics/mesa/src/intel/perf/oa-arlgt1.xml`

**Purpose**
- Final portion of ARLGT1 OA metric definitions for Intel GPU perf telemetry.
- Defines many `<set>` profiles (`Ext540`…`Ext1010`, `MediaSet1/2`, `TestOam`) with counters, equations, and register programming (`NOA`, `OA`, `FLEX`).
- Expands from render/Xe-core-local counters into Vector Engine (XVE), ray tracing, stage-specific SEND/ALU usage, sampler/raster/output metrics, and media engine metrics.

**Important symbols/configuration**
- Repeated baseline counters in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Key equation variables/macros: `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`.
- Availability gating is used heavily (for example `$GtSlice0XeCore{0..3}`, `$GtSlice0`) to bind counters to hardware topology.
- `oa_format` differs by domain:
- `256B_GENERIC_NOA16` for graphics/XVE sets.
- `128B_MPEC8_NOA16` for media sets.
- Distinct counter families in this chunk:
- `Ext540-543`: SLM byte-write bank counters per XeCore.
- `Ext580-581`: early depth/stencil fail counters per ZPIPE.
- `Ext604`: threadgroup dispatch queue activity per XeCore/queue.
- `Ext1000-1007`: deep XVE utilization, active/stall, stage split, datatype split, SEND split, RT subtype split.
- `Ext1010`: sampler/raster/output merger style frame metrics.
- `MediaSet1/2`: VDBOX/VEBOX read-write and busy/request counters.
- `TestOam`: validation/test counters (mix of MPEC and VISA/NOA wiring).

**Dependencies**
- Depends on OA/NOA/FLEX register programming semantics and stable counter slot mapping (`A/B/C n READ`).
- Depends on external variable definitions and metric expression evaluator (RPN-like equation parser with ops like `UMUL`, `UADD`, `FDIV`, `UDIV`).
- Depends on MDAPI metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`) for tooling classification/export.

**Integration role**
- Acts as data-source configuration for ARLGT1 perf query sets used by profiling/telemetry stacks.
- Bridges low-level hardware counters to user-facing normalized metrics (percent utilization, cycles, bytes, events).
- Supports both graphics and media profiling paths within the same chipset XML, including a dedicated test set (`TestOam`) for bring-up/verification.

**Risks / maintenance concerns**
- High copy-paste surface across near-identical sets (XeCore 0..3, stage variants): easy to introduce index/register drift.
- Equation-slot coupling is brittle: changing register config without synchronized `A/B/C` equations can silently corrupt metrics.
- Mixed formats (`256B` vs `128B_MPEC8`) and mixed domains (render/media/test) increase integration complexity.
- Some descriptions/flags are very similar across counters; misinterpretation risk in downstream dashboards if grouping is wrong.

**Study notes**
- Read this chunk as a matrix:
- Axis 1: workload domain (render, XVE, RT, media, test).
- Axis 2: breakdown dimension (core, pipe, stage, datatype, request type).
- Verify consistency by checking per-set triad: `counter equations` ↔ `register_config` ↔ `availability`.
- `TestOam` is useful as a sanity reference because it exposes simple direct reads (`B n READ`, `C n READ`) plus explicit NOA/OA programming.
