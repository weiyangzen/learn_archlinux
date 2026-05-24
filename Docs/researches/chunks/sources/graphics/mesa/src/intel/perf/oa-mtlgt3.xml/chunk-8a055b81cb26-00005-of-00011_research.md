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
