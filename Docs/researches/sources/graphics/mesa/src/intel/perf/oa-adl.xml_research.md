# Research: sources/graphics/mesa/src/intel/perf/oa-adl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-adl.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-adl.xml/chunk-53822167fc9c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-adl.xml/chunk-53822167fc9c-00002-of-00003_research.md` |
| 3 | 524288-533250 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-adl.xml/chunk-53822167fc9c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-53822167fc9c-00001-of-00003`

### `sources/graphics/mesa/src/intel/perf/oa-adl.xml` (CHUNK `00001/00003`)

**Purpose**
- Declarative OA metric catalog for Intel ADL (`chipset="ADL"`), defining multiple metric **sets** with counters, equations, metadata, and register programming blocks.
- Appears to be a Mesa Intel perf input describing what to collect and how to derive user-facing GPU metrics.

**Important symbols/configuration in this chunk**
- Top-level: `<metrics version="1619078711">`.
- Repeated set identifiers:
  - `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Sets seen here (partial list): `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`, `L3_1..L3_6`, `Sampler_1`, start of `Sampler_2`.
- Counter schema fields:
  - identity: `name`, `symbol_name`, `underscore_name`
  - semantics: `data_type`, `units`, `semantic_type`
  - formulas: `equation`, optional `max_equation`, thresholds (`low_watermark`, `high_watermark`)
  - scoping: `mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`
  - gating: `availability` expressions (e.g., `$DualSubsliceMask`, `$SliceMask`)
- Equation DSL patterns:
  - raw reads like `A n READ`, `B n READ`, `C n READ`, plus ops (`FADD`, `UMUL`, `UDIV`, `FDIV`).
  - derived examples: GPU time/frequency, EU active/stall/occupancy, throughput counters, bottleneck percentages.
- Register programming blocks per set:
  - `<register_config type="NOA">`, `<register_config type="OA">`, `<register_config type="FLEX">`
  - Large hardware-specific `address`/`value` sequences (hex).

**Dependencies**
- Depends on:
  - OA/NOA/FLEX hardware counter register interfaces for ADL.
  - Runtime variables/macros like `$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$SliceMask`, `$DualSubsliceMask`.
  - MDAPI-style metadata conventions (`mdapi_*` fields).
- Implicit dependency on Mesa Intel perf metric parser/evaluator that understands this XML and equation DSL.

**Integration role**
- Serves as a chipset-specific metric definition source likely loaded/generated into Mesa’s Intel perf pipeline.
- Bridges low-level OA registers to higher-level metrics grouped by workload domains:
  - basic render/compute health
  - 3D pipe bottlenecks/stalls
  - L3 bank input/output readiness
  - sampler per-dualsubslice readiness
  - GTI throughput/queue pressure.

**Risks / maintenance concerns**
- High volume of duplicated “base” counters across sets increases drift risk.
- Opaque magic register values are hard to audit and easy to misconfigure.
- Availability-mask mistakes can expose invalid counters on unsupported slices/subslices.
- Formula sensitivity:
  - normalization by `$GpuCoreClocks`/time can produce misleading values if sampling windows are tiny or clocks are unstable.
- API labeling inconsistency risk (`mdapi_supported_apis` differs per metric despite shared foundations).

**Study notes for next chunks**
- Verify whether later chunks continue/complete `Sampler_2` and add media/compute-specialized sets.
- Check if identical counters are intentionally duplicated vs candidates for templating/generation.
- Correlate `hw_config_guid` usage with external tools (MDAPI / perf query selection).
- Compare OA mux masks across related sets (e.g., L3_x, Sampler_x) to understand partitioning strategy.

### Chunk 2: `chunk-53822167fc9c-00002-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-adl.xml` (bytes 262144–524288)

### Purpose
This chunk defines multiple ADL (Alder Lake) OA metric sets: per-workload telemetry profiles (`TDL_1..3`, `GpuBusyness`, `EuActivity1..8`, `TestOa`) with counters, equations, and hardware register programming (`NOA`, `OA`, `FLEX`) used to collect and derive GPU performance metrics.

### Important symbols and configuration
- Repeated baseline counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - Shader thread dispatch counters: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`
  - EU utilization: `EuActive`, `EuStall`, `EuThreadOccupancy`
- Set identity fields:
  - `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ADL"`, `mdapi_supported_apis`
- Counter equation DSL patterns:
  - Raw reads: `A/B/C <idx> READ`
  - Derived percent: `... 100 UMUL $GpuCoreClocks FDIV`
  - Time/frequency normalization via `$GpuTimestampFrequency`, `$GpuMaxFrequency`
  - EU normalization via `$EuCoresTotalCount`, `$EuThreadsCount`
- Availability gating:
  - Per-dualsubslice counters use `availability="$DualSubsliceMask <bit> AND"`
- Register programming blocks per set:
  - `register_config type="NOA"`: long mux programming sequences (`0x00009888` writes dominate)
  - `register_config type="OA"`: report-format/select masks (`0xD9xx/DCxx`)
  - `register_config type="FLEX"`: additional counter routing (`0xE45x..0xE75x`)

### Dependencies
- Consumes platform constants/macros (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, etc.) supplied by Mesa Intel perf/OA runtime.
- Depends on MDAPI metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`) for tooling categorization and API exposure.
- Requires OA hardware register semantics matching ADL GPU generation.

### Integration role
- Acts as declarative source for Mesa Intel OA metric set generation/selection.
- Enables profiler clients to switch between targeted telemetry profiles:
  - `TDL_*`: thread-dispatch/thread-header/thread-dispatcher-focused sets
  - `GpuBusyness`: engine busy and overlap metrics (render/compute/blitter/vebox/vdbox)
  - `EuActivity*`: specialized EU-pipeline activity variants (FPU/EM/send by shader stage)
  - `TestOa`: synthetic/test counters for validation

### Risks and caveats
- High duplication across sets increases maintenance drift risk (same baseline counters/equations repeated many times).
- Register sequences are opaque and brittle; small mistakes can silently corrupt metric meaning.
- Availability-mask errors could expose invalid counters on unsupported dual subslices.
- API support differs per set (`VK/OGL/OCL/MEDIA/IO` combinations), so consumers must not assume uniform availability.
- Chunk is truncated at the end (`TestCounter1` line cut), so full `TestOa` definition is incomplete in this view.

### Study notes
- Treat this file as a metric-set catalog plus hardware mux scripts.
- To understand any metric quickly:
  1. Find counter equation inputs (`A/B/C` lanes).
  2. Check set-specific `NOA/OA/FLEX` programming that maps those lanes.
  3. Confirm `availability` mask and `mdapi_supported_apis`.
- Compare `EuActivity1..8` mainly by their last few specialized counters and FLEX mappings; baseline scaffold is mostly constant.

### Chunk 3: `chunk-53822167fc9c-00003-of-00003`

### `sources/graphics/mesa/src/intel/perf/oa-adl.xml` (chunk `00003/00003`)

- **Purpose (from this chunk)**: Defines the tail of an Intel ADL OA metric `set`, including synthetic/test counters (`TestCounter2`..`TestCounter9`) and the exact register programming sequences for `NOA`, `OA`, and `FLEX` blocks.
- **Important symbols/configuration**:
  - Counters expose stable names and API-facing metadata: `name`, `symbol_name`, `underscore_name`, `data_type=uint64`, `units=events`, `semantic_type=event`, plus MDAPI tags (`mdapi_group`, usage flags, hw unit type).
  - Counter equations are raw reads like `B 2 READ` ... `B 7 READ`, `C 0 READ`, `C 1 READ`, implying direct extraction from OA report fields (no visible arithmetic in this snippet).
  - `TestCounter8`/`TestCounter9` descriptions encode behavioral expectations for specific modes (IOStream/OAG/query), suggesting validation-oriented counters.
  - Register configs:
    - `NOA`: long ordered write list, many writes to `0x9888` with selector/control writes to `0x9884`.
    - `OA`: dense mask/control programming across `0xD9xx` and `0xDCxx`.
    - `FLEX`: single full-mask write `0xE65C = 0xFFFFFFFF`.
- **Dependencies**:
  - Consumed by Mesa Intel perf metric generation/parsing pipeline for ADL.
  - Semantically tied to i915/Intel OA hardware register layout and report format (`A/B/C` counter slots).
  - MDAPI metadata indicates downstream tooling/API interoperability requirements.
- **Integration role**:
  - This chunk is the hardware-programming endpoint of the metric set: it binds symbolic counters to concrete OA/NOA/FLEX register state required to collect them.
- **Risks**:
  - High fragility: magic register values and strict write ordering; accidental reordering/edits can silently invalidate metrics.
  - Description-level “Factor” text is not obviously reflected in equations here; scaling may be external or absent.
  - Mode-specific expectations (`should be equal to 1`) can fail if query mode/path changes.
- **Study notes**:
  - Cross-check where `equation` tokens (`B/C READ`) are interpreted and where scaling is applied.
  - Trace how this set ID/name (outside this chunk) is selected at runtime for ADL.
  - Validate NOA/OA register sequences against upstream Intel perf docs or neighboring platform XMLs for drift.
