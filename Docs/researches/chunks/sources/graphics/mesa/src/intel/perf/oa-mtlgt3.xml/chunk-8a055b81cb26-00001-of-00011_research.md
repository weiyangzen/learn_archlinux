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
