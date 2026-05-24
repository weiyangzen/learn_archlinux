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
