# Research: sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00006-of-00007_research.md` |
| 7 | 1572864-1609582 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml/chunk-374527bcb5db-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-374527bcb5db-00001-of-00007`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (bytes 0–262144)

### Purpose
- Defines Intel MTLGT2 OA performance metric sets for Mesa/Intel perf query plumbing.
- Encodes metric metadata (`name`, `symbol_name`, units, semantic type, API support) plus hardware programming sequences (`register_config`) needed to collect counters.
- This chunk covers many set families: `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `XveActivity`, `GpuBusyness`, `HDCAndSF`, `L3`, `RasterizerAndPixelBackend1/2`, `RenderPipeProfile`, `Sampler`, `TDL1`, `TDL2`, `TestOa`, `Ext1`, `Ext4`, `Ext5`, and partial `Ext7`.

### Important Symbols / Configuration
- Root metadata: `<metrics version="1669276337">` with chipset-scoped sets (`chipset="MTLGT2"`).
- Per-set identifiers: `symbol_name`, `underscore_name`, `hw_config_guid` (likely stable IDs consumed by tooling/runtime).
- Counter equation DSL patterns:
  - Raw sources: `A n READ`, `B n READ`, `C n READ`, `GPU_TIME`, `GPU_CLOCK`.
  - Arithmetic ops: `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, `UADD`, etc.
  - Runtime vars: `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$VectorEngineThreadsCount`, masks/topology vars.
- Availability gating is common (`$GtSlice0XeCore*`, `$SliceMask ... AND`, `$XeCoreMask ...`), so counters are topology-conditional.
- Register programming blocks:
  - `NOA`, `OA`, `FLEX` configs with explicit MMIO address/value programming.
  - `OA` blocks frequently include mux/mask setup (`0xD900+`, `0xD940+`) controlling report selection/filtering.

### Dependencies
- Depends on Intel OA hardware counter layout and register interface correctness.
- Depends on Mesa Intel perf XML parser/generator pipeline and equation evaluator.
- Interacts with MDAPI semantics via fields like `mdapi_supported_apis`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.

### Integration Role
- Acts as declarative source-of-truth for exposing perf counters through Mesa interfaces (Vulkan/OpenGL/OpenCL/media/io paths as tagged per set).
- Supports both high-level “basic” views and deep-dive diagnostics:
  - Pipeline stage bottlenecks/stalls (`RenderPipeProfile`).
  - EU/XVE pipe activity (`XveActivity`, `AsyncCompute`).
  - Cache/memory flow (`L3`, `Ext4`, `Ext5`, `Ext7`, `Ext1`).
  - Thread dispatcher visibility by Xe core (`TDL1/TDL2`).
  - Sanity/bring-up validation (`TestOa`).

### Risks / Caveats
- High fragility: wrong register mux sequencing can silently corrupt metric meaning.
- Unit consistency risk in composed equations (bytes/events/percent/gbps) if runtime scaling assumptions differ.
- Topology mask conditions may hide counters on some SKUs; easy to misread “missing” metrics.
- Name overlap across sets (e.g., repeated `GpuTime`, `GpuBusy`) requires set-qualified handling by consumers.
- This chunk is truncated mid-`Ext7` counter list (`SA...`), so completeness and XML well-formedness cannot be confirmed from this partial view alone.

### Study Notes
- Track A/B/C report slot mapping per set; same slot index means different semantics across mux configs.
- Compare similar sets (`L3` vs `Ext4/5/7`) to understand layering: utilization vs request type vs hit/miss source attribution.
- Validate how `mdapi_usage_flags` tiers are used by frontends/tools (overview vs indicate vs correlate workflows).
- In next chunks, confirm remaining `Ext7` definitions and closing tags, then cross-check GUID uniqueness and parser acceptance.

### Chunk 2: `chunk-374527bcb5db-00002-of-00007`

## CHUNK Notes: [oa-mtlgt2.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml) (`chunk-374527bcb5db-00002-of-00007`)

### Purpose
This chunk defines many MTLGT2 OA metric `set`s (`Ext8` through partial `Ext74`) for Intel GPU performance telemetry. Each set bundles:
- reusable timing counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)
- domain-specific counters (L3, Sampler, Dataport, Load/Store Cache, XVE/SLM message traffic)
- hardware programming blocks (`register_config` for `NOA` and `OA`) to mux/select raw signals.

### Important symbols/configuration
- Repeated base counters use equation DSL tokens like `READ`, `UADD`, `FDIV`, `UMUL`.
- Availability gating relies on platform macros:
  - `$SliceMask ...` for L3-bank metrics
  - `$GtSlice0XeCore{0..3}` for per-XE-core metrics.
- `mdapi_*` metadata is consistent and important for external tooling:
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - usage flags mainly `Frame Batch Draw`
  - unit types vary (`gpu`, `dualsubslice`, `subslice_bank`).
- Distinct thematic sets in this chunk:
  - L3/ICACHE/Z/COLOR activity, hit/access, queue pressure, stall/busy (`Ext8`, `10-14`)
  - Load Store Cache occupancy, access/read/write/hit/partial-write (`Ext17`, `21`, `23`, `28`)
  - XVE->LSC message classes: read/write/fence/atomic/register req/resp (`Ext31`, `35`, `39`, `43`, `45`, `51`)
  - XVE SLM message classes: read/write/fence/atomic (`Ext53`, `57`, `61`, `65`, `66`)
  - Dataport input-available split by XE core pairs (`Ext73`, partial `Ext74`).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA runtime that interprets this XML equation language and programs OA/NOA registers.
- `NOA` sequences repeatedly program mux/select registers (`0x00009884`/`0x00009888`, plus setup `0x00000D04`).
- `OA` sequences configure report/control registers (`0x0000D900+`, with some sets adding `0xD940..0xD97C` mask patterns).
- `hw_config_guid` per set is likely the identifier used by upper layers (MDAPI/perf query selection).

### Risks
- High copy/paste risk across near-duplicate XE-core sets: wrong lane mapping (`B/C` slot indices) can silently misattribute counters.
- `NOA`/`OA` register blocks must stay aligned with each set’s equations; mismatch would produce plausible but incorrect metrics.
- Chunk is partial (starts/ends mid-XML), so local validation of set boundaries and completeness is required in adjacent chunks.

### Study notes
- Treat this file as a declarative metric-spec + hardware mux program.
- For understanding, map each set as:
  1. semantic intent (counter names/descriptions),
  2. raw signal indices (`B n`, `C n`),
  3. availability domain (slice/core/bank),
  4. corresponding `NOA/OA` register recipe.

### Chunk 3: `chunk-374527bcb5db-00003-of-00007`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk-374527bcb5db-00003-of-00007)

### Purpose
This chunk defines many **MTLGT2 OA metric sets** (`<set name="Ext77">` through at least `Ext123`) for Intel GPU performance collection. Each set packages counters plus register programming (`NOA`/`OA`) to expose a focused telemetry theme (Dataport, Sampler, Thread Dispatch, AMFS/Color Pipe, cache behavior, shader/threadgroup flow).

### Important symbols and configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` from `GPU_TIME`
  - `GpuCoreClocks` from `GPU_CLOCK`
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`
- Per-set identity/config:
  - `chipset="MTLGT2"`, `symbol_name`, `underscore_name`, `hw_config_guid`
  - `mdapi_supported_apis="VK OGL OCL IO"`
- Counter equations use OA lanes/register groups like `B n READ`, `C n READ`, with `UADD/FADD/UMUL/FDIV`.
- Availability gates are heavily used:
  - Per-core: `$GtSlice0XeCore0..3`
  - Slice/l3-node masks: e.g. `$SliceMask ... << AND`, `$GtSlice0`
- Register programming pattern:
  - `NOA` stream mostly through `0x00009884` selector + `0x00009888` payload
  - `OA` control/mux at `0x0000D9xx`/`0x0000DC40`/`0x0000DD40`/`0x00002B2C`
  - Distinct OA bitmasks per set determine exposed signals.

### Dependencies
- Depends on Mesa Intel OA metric parser/evaluator that understands:
  - XML schema (`set`, `counter`, `register_config`)
  - Equation VM ops (`READ`, `UMUL`, `FDIV`, etc.)
  - runtime vars (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, availability vars).
- Depends on hardware support for exact NOA/OA register addresses and MTLGT2 signal routing.
- MDAPI consumers rely on `symbol_name`, `mdapi_group`, `mdapi_usage_flags`, and `hw_config_guid`.

### Integration role
This is a data-driven hardware metric catalog consumed by Intel perf infrastructure in Mesa/MDAPI tooling. These sets are selected at runtime to program OA/NOA blocks and compute user-visible counters for profiling across graphics/compute workloads.

### Risks / gotchas
- High copy/paste surface: per-core variants (`Ext104`..`Ext107`, etc.) can drift or map wrong B/C lanes.
- Mixed numeric semantics (`uint64` vs `float`) and different arithmetic ops can cause subtle scaling/precision issues.
- Availability expressions are critical; wrong masks can expose invalid counters on unsupported units.
- Register payloads are opaque and brittle; a single wrong hex value can silently corrupt a metric set.
- Chunk is partial (starts/ends mid-config), so full-set validation is not possible from this slice alone.

### Study notes
- Logical families in this chunk:
  - Dataport readiness/bytes/messages/atomics/register requests/responses (`Ext77`, `79`, `80`, `83`, `85`, `87`, `91`, `93`, `94`, `97`)
  - Sampler behavior (output ready, latency stall, cache access/miss) (`Ext98`, `100`, `102`)
  - Thread dispatch health/queues/PS activity (`Ext101`, `113`, `116`)
  - Async GPGPU/Task thread exits and threadgroup counts (`Ext104`..`107`)
  - Pixel post-process / AMFS / color-pipe / render-cache interactions (`Ext118`, `120`, `122`, `123`)
- Useful review tactic: diff adjacent per-core sets and verify only intended core-selector and lane remaps change.

### Chunk 4: `chunk-374527bcb5db-00004-of-00007`

### `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk `00004/00007`)

**Purpose**
- Defines many `MTLGT2` OA metric sets (`Ext124` through at least `Ext176`) for Intel GPU performance sampling.
- Each `<set>` packages counters plus the exact `NOA`/`OA` register programming needed to collect them.
- This chunk is heavily focused on geometry/fixed-function, HiZ/Z-pipe, command parser, RT pipeline, and Xe-core stall diagnostics.

**Important symbols and configuration**
- Repeated baseline counters in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Counter equations use a stack/RPN-like DSL (`READ`, `UADD`, `UMUL`, `FDIV`, `USUB`) over banks `B`/`C` and GPU globals (for example `$GpuTimestampFrequency`).
- Availability gating is explicit: `$GtSlice0`, `$GtSlice0XeCore0..3` to bind counters to slice/Xe-core presence.
- Metadata ties sets to external tooling: `mdapi_supported_apis`, `mdapi_group`, `mdapi_usage_flags`, `hw_config_guid`.
- Register programming pattern is consistent:
  - `NOA` stream via `0x00009884` selector + `0x00009888` payload.
  - `OA` control/mux registers around `0x0000D900..0x0000D97C`, plus `0xDC40`, `0xDD40`, `0x2B2C`.

**Notable metric families in this chunk**
- `Ext124/126/128`: front-end and geometry pipeline activity (vertex fetch, clipper, stripsfan, rasterizer, URB read/write/cross-slice).
- `Ext130..151`: HiZ/depth/stencil outcomes split by promoted/non-promoted and `ZPIPE0/1`, including ambiguity/pass/fail and latency/fullness indicators.
- `Ext155/156`: command parser engine busy and dispatch/flush counts (compute/render/copy activity visibility).
- `Ext158..171`: ray tracing counters per Xe-core (input rays, closest-hit/miss/any-hit/intersection/callable dispatches, traversal output, quad tests, transform accesses, message stalls/collisions).
- `Ext173..176`: XVE stall breakdown by cause (`ALUWR`, `BARRIER`, `INSTFETCH`, `SBID`, `CONTROL`, etc.) per Xe-core.

**Dependencies and integration role**
- Depends on Mesa Intel perf query infrastructure that parses this XML and emits runtime OA query descriptors.
- Depends on MTLGT2 hardware register semantics; these values are hardware-generation specific.
- Consumed by drivers/tools exposing MDAPI-compatible metric sets for Vulkan/OpenGL/OpenCL/IO profiling.
- Likely cross-references globals/macros (`$GpuMaxFrequency`, `$GtSlice0XeCore*`) defined elsewhere in the same XML.

**Risks**
- High copy/paste surface across near-identical per-core/per-pipe sets; easy to introduce off-by-one bank/register mistakes.
- Unit semantics vary (`events`, `percent`, `bytes`) while equations are bitfield/weighted sums; misinterpretation risk is high.
- Register config fragility: wrong `NOA` sequence or OA mux mask can silently produce invalid metrics.
- Chunk ends mid-definition (`Ext176` truncated), so this view is incomplete for final validation.

**Study notes**
- Read sets as templates: same logical metric replicated across Xe-core indices by changing `availability` and select fields.
- For verification, compare sibling sets (`Ext159/161/163/165/167/169`) to confirm only intended opcode/select deltas change.
- When debugging a metric, inspect both equation and its paired `NOA`/`OA` config; either side can be the source of bad data.

### Chunk 5: `chunk-374527bcb5db-00005-of-00007`

### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk-374527bcb5db-00005-of-00007)

- **Purpose (from this chunk):** Defines many MTLGT2 OA metric sets (`<set name="Ext177"...` through `Ext502` partial), each bundling counters plus required `NOA`/`OA` register programming for Intel GPU performance collection.
- **Core structure:** Every set repeats baseline counters:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks ... $GpuTime UDIV`)
  Then adds domain-specific counters.
- **Important symbols/counter families seen:**
  - **XVE/dispatch/stall:** `XVE_STALL_*`, `XVE_INST_ISSUED_ALL_*`, `XVE_MULTIPLE_PIPE_ACTIVE_*`, `GPGPU_DISPATCH_*`, `XVE_DATAPORT_FENCE_MESSAGE_COUNT_*`.
  - **RT pipeline:** `RT_INPUT_AVAILABLE_*`, `RT_TRAVERSAL_STEP_RAY_COUNT_*`, `RT_INTERNAL_NODE_RAY_COUNT_*`, `RT_INSTANCE_NODE_RAY_COUNT_*`, `RT_QUAD_LEAF_RAY_COUNT_*`, `RT_PROCEDURAL_NODE_RAY_COUNT_*`, `RT_BVH_CACHE_MISS_*`, RT load/store cache read/write message counts.
  - **Memory/cache:** `SLM_ACCESS_COUNT_BANK{0,1}_*`, `SLM_BANK_CONFLICT_COUNT_*`, `L3_MISS_L3BANK*`, `GPU_MEMORY_L3_{READ,WRITE}_SQIDI*`, `AMFS_L3_WRITE_SLICE0`, `ICACHE_{HIT,MISS}_BANK{0,1,2}_*`.
  - **Raster/pixel:** `PIXEL_POST_PROCESS_INPUT_AVAILABLE_*`, `PIXEL_2x2_LIT_POST_RASTERIZER_{EARLY,LATE}_DEPTH_SLICE0`.
- **Equation/config patterns:**
  - RPN-style formulas with `READ/UADD/USUB/UMUL/FDIV`.
  - Per-XECORE gating via `availability` macros like `$GtSlice0XeCoreN`; slice gating via `$SliceMask ...`.
  - Each set has unique `hw_config_guid`; `mdapi_supported_apis="VK OGL OCL IO"` and `mdapi_usage_flags` tags for tooling categorization.
  - Large `register_config type="NOA"` blocks program mux/select paths (`0x9884/0x9888` heavily used); `register_config type="OA"` sets report formats/masks (`0xD900+` range).
- **Dependencies/integration role:**
  - This XML is declarative input for Mesa Intel perf metric generation/runtime OA programming.
  - Tight coupling to Intel OA hardware layout and MDAPI-style counter metadata (group/unit/usage fields).
- **Risks in this area:**
  - High copy/paste risk across mirrored XECORE sets (wrong `READ` index or `availability` target can silently skew metrics).
  - `NOA` register sequences are opaque and fragile; single hex error can invalidate a whole metric set.
  - Cross-set consistency risk: same counter concept appears split across multiple `Ext*` sets and banks/slices.
  - Chunk is **partial**: starts mid-set and ends mid-`Ext502` counter (`description="Number of Instruction Cache Misses" dat...`), so full validation requires adjacent chunks.
- **Study notes:**
  - Treat each `Ext*` as a hardware mux profile: decode counters together with its `NOA` block, not in isolation.
  - Build a quick map `Ext# -> subsystem` (RT, SLM, L3, ICACHE, pixel) to navigate this file efficiently.
  - For verification, prioritize checking equation index symmetry across XECORE0..3 and matching OA bitmask width vs counter count.

### Chunk 6: `chunk-374527bcb5db-00006-of-00007`

### CHUNK `chunk-374527bcb5db-00006-of-00007` — `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml`

**Purpose**
- Defines many MTLGT2 OA metric sets (`Ext503` through at least `Ext1005`) for Intel GPU performance telemetry.
- Encodes both raw hardware event counters and derived metrics (percent/utilization/throughput) used by Mesa/MDAPI-style perf tooling.
- This chunk is a mid-file slice and ends truncated inside `Ext1005` FLEX config.

**Important symbols and configuration patterns**
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Counter equation DSL appears stack-based (`READ`, `UMUL`, `UDIV`, `FDIV`, `UADD`) over registers `A/B/C` lanes.
- Per-XeCore gating uses `availability="$GtSlice0XeCoreN"` to expose core-specific counters.
- Register programming blocks:
  - `register_config type="NOA"` for mux/select programming (heavy in Ext50x/Ext54x/Ext60x).
  - `register_config type="OA"` for OA unit setup (mostly stable values across sets).
  - `register_config type="FLEX"` in Ext1000+ sets for EU/XVE specialized muxing.
- Set metadata: `chipset="MTLGT2"`, unique `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.

**What this chunk covers functionally**
- `Ext503`: ICACHE hit/miss per bank/core.
- `Ext508`–`Ext511`: SLM byte reads (bank/core variants).
- `Ext516`–`Ext523`: load-store cache byte read/write and SLM byte write sets split by core/bank.
- `Ext604`: threadgroup dispatch queue active-cycle percentages per XeCore queue.
- `Ext1000`–`Ext1005` (partial): XVE/EU-array execution activity, per-pipe utilization, shader-stage splits, RT-specific and datatype-specific execution (FP/INT/XMX).

**Dependencies and integration role**
- Depends on Mesa perf query infrastructure that parses this XML and compiles equations + register configs into runtime OA queries.
- Depends on GPU topology/runtime constants referenced by `$...` variables (`$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`).
- Integrates with MDAPI naming/grouping (`mdapi_group`, `mdapi_usage_flags`) so external profilers can present these counters consistently.

**Risks and correctness concerns**
- High copy/paste surface area across near-duplicate sets raises risk of wrong core index, bank mapping, or equation lane (`A/B/C` slot mismatches).
- Semantic-name mismatch pattern exists (`FS` names often map to `..._PS` symbols); likely intentional legacy naming, but easy to misread during maintenance.
- Derived equations with division by `$GpuTime`/`$GpuCoreClocks` can be sensitive to zero/near-zero samples unless guarded upstream.
- Chunk truncation (`<r` at end) indicates incomplete view; do not validate closing XML or full `Ext1005` register list from this slice alone.

**Study notes**
- Treat each `Ext####` as a hardware mux profile plus a small metric family; compare by NOA/FLEX diffs first, then equations.
- For verification, cross-check:
  - `availability` core index vs NOA selector (`0x9884` values like `0x8/0x9/0xA/0xB`).
  - “UTILIZATION” metrics against their raw counterparts (same `A n READ`, different normalization).
- Ext1000+ is the key section for modern XVE/XMX/RT workload characterization; Ext50x/54x are more memory/cache-path focused.

### Chunk 7: `chunk-374527bcb5db-00007-of-00007`

### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk `...00007-of-00007`)

**Purpose**
- This tail chunk defines additional OA metric sets for `MTLGT2` (`Ext1006`, `Ext1007`, start of `Ext1010`) and closes `</metrics>`.
- It maps raw OA/FLEX register streams into named counters (time, clocks, shader-pipe activity, sampler/output events) for MDAPI-exposed performance analysis.

**Important symbols/configuration**
- Common baseline counters across sets:
  - `GpuTime`: `GPU_TIME ... $GpuTimestampFrequency` conversion to ns.
  - `GpuCoreClocks`: `GPU_CLOCK 0 READ`.
  - `AvgGpuCoreFrequency`: derived from `GpuCoreClocks / GpuTime`, bounded by `$GpuMaxFrequency`.
- `Ext1006` focus:
  - SEND-pipe execution counts by stage (`VS/TS/FS/MS/HS/GS/DS/CS/ASYNC CS/ALL`) via `A <idx> READ`.
  - Matching utilization counters normalize by `$EuCoresTotalCount` and `$GpuCoreClocks`.
  - OA + FLEX register programming present; FLEX addresses include `0xE458..0xE758`, `0xE45C`.
- `Ext1007` focus:
  - Geometry/task/mesh-centric activity and stalls (`XVE_ACTIVE_GS`, `XVE_STALL_GS`, cycle variants).
  - ALU0/ALU1 execution and utilization split for GS/MS/TS.
  - Distinct FLEX programming (`0xE458=0x00045044`, etc.).
- `Ext1010` (partial in chunk):
  - Pixel/sampler/raster/output-merger throughput counters: `SAMPLER_2X2_READ`, `PIXEL_WRITE`, `PIXEL_BLEND`, `RASTERIZER_SAMPLE_OUTPUT`, `POSTPS_DEPTH_STENCIL_ALPHA_TEST_FAIL`.
  - Uses `A <idx> READ 4 UMUL` pattern to convert 2x2 block counters to texel/pixel totals.

**Dependencies**
- Relies on the OA equation interpreter tokens (`READ`, `UMUL`, `UDIV`, `FDIV`) and runtime variables (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`).
- Depends on correct hardware mux programming via `<register_config type="OA">` and `<register_config type="FLEX">`.
- Metadata coupling to MDAPI: `mdapi_supported_apis`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.

**Integration role**
- Provides low-level metric-set definitions consumed by Intel/Mesa perf query infrastructure to expose MTLGT2 telemetry to tools/APIs (VK/OGL/OCL/IO pathways indicated at set level).
- Set-level GUIDs (`hw_config_guid`) act as stable identifiers for tooling/config selection.

**Risks**
- Counter correctness is highly sensitive to FLEX/OA register values; wrong mux mapping silently mislabels events.
- Utilization formulas can be misinterpreted if denominator semantics (`GpuCoreClocks * EuCores`) are not aligned with actual active-domain clocks.
- Stage labeling consistency risk: counter name uses `FS` while symbol uses `..._PS` in `Ext1006`, which can confuse consumers.
- This is a partial-view chunk: `Ext1010` likely continues earlier/later, so full set semantics are not fully visible here.

**Study notes**
- Group counters by equation source index (`A 7`, `A 8`, etc.) to trace which raw accumulator each metric derives from.
- Verify each `Ext` set as a separate mux profile: same top-level GPU counters, different FLEX programming and thematic event families.
- Cross-check MDAPI group/usage flags with intended dashboard tiers (`Tier1` vs `Tier3`) when building analysis views.
