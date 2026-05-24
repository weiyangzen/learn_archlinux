# Research: sources/graphics/mesa/src/intel/perf/oa-rkl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-rkl.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-rkl.xml/chunk-26da1be664c0-00001-of-00002_research.md` |
| 2 | 262144-415762 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-rkl.xml/chunk-26da1be664c0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-26da1be664c0-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-rkl.xml` (CHUNK: bytes 0–262144, partial)

### Purpose
This XML defines Intel RKL (Rocket Lake) OA metric sets for Mesa/Intel perf tooling. Each `<set>` bundles:
- Logical counters (`<counter>`) with formulas.
- Hardware programming blobs (`<register_config type="NOA|OA|FLEX">`) needed to collect those counters.
- MDAPI metadata (`mdapi_*`, `hw_config_guid`) for external profiling consumers.

### Important symbols/configuration in this chunk
- Root metadata: `metrics version="1619078711"`.
- Repeated set-level identity fields: `name`, `symbol_name`, `underscore_name`, `chipset="RKL"`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter equation DSL uses tokens like `A/B/C <idx> READ`, `GPU_TIME`, `GPU_CLOCK`, arithmetic ops (`UMUL`, `UDIV`, `FDIV`, `FADD`), and variable refs (`$GpuCoreClocks`, `$EuCoresTotalCount`, etc.).
- Common baseline counters across most sets:
  - Timing/frequency: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - EU utilization: `EuActive`, `EuStall`, `EuThreadOccupancy`.
  - Shader dispatch counts: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`.
- Availability gating appears frequently:
  - `$DualSubsliceMask ... AND`
  - `$SliceMask ... AND`
- Notable sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`
  - `RenderPipeProfile` (adds 3D pipeline bottleneck/stall counters)
  - `HDCAndSF` (HDC/L3 stall + strip-fan readiness focus)
  - `RasterizerAndPixelBackend`
  - `L3_1`..`L3_6` (bank-specific L3 input/output readiness slices)
  - `Sampler_1`
  - `TDL_1` (thread dispatcher readiness by dual-subslice/port)
  - Start of `GpuBusyness` set is visible but truncated.

### Dependencies
- Depends on Intel OA/NOA/FLEX hardware register interfaces and RKL-specific mux programming.
- Depends on Mesa Intel perf metric expression evaluator for equation parsing/execution.
- Depends on runtime-provided hardware constants/vars (`$GpuTimestampFrequency`, `$EuThreadsCount`, masks, counts).
- MDAPI ecosystem compatibility depends on `mdapi_*` fields and `hw_config_guid` stability.

### Integration role
- Acts as declarative source-of-truth for RKL perf metric definitions consumed by Mesa intel/perf infrastructure.
- Bridges low-level counter register programming to user-facing metrics grouped by workload focus (render, compute, sampler, L3, thread dispatcher).
- Enables tool/UI tiering via `mdapi_usage_flags` (e.g., `Tier1 Overview`, `Tier3 Indicate`, `Tier4 Correlate`).

### Risks / maintenance concerns
- High copy-paste surface across many near-duplicate sets increases drift risk (formula/index mismatch, wrong register payload reused).
- Counter-symbol naming inconsistencies can confuse users (`FS Threads Dispatched` uses symbol `PsThreads`).
- Availability-mask-gated counters can silently disappear on SKU/topology differences if masks are wrong.
- Equation correctness is fragile: wrong `A/B/C` index mapping or denominator assumptions (`$GpuCoreClocks`) can skew percentages.
- Chunk is partial; full-file validation is required before concluding set completeness or uniqueness guarantees.

### Study notes
- Treat this file as a metric-spec + hardware-mux manifest, not executable logic.
- For reverse-mapping, start from a set’s `hw_config_guid` and correlate:
  1. `counter` equations,
  2. `NOA/OA/FLEX` register configs,
  3. `mdapi_group`/usage tiers.
- Compare `RenderBasic` vs `ComputeBasic` first; they expose how the same baseline schema shifts through `C`-counter index remaps and OA config differences.
- `L3_*`, `Sampler_1`, and `TDL_1` are specialized diagnostic sets intended for deeper subsystem bottleneck analysis beyond overview metrics.

### Chunk 2: `chunk-26da1be664c0-00002-of-00002`

### [sources/graphics/mesa/src/intel/perf/oa-rkl.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-rkl.xml) (chunk-26da1be664c0-00002-of-00002)

**Purpose**
- This chunk defines Rocket Lake (`chipset="RKL"`) OA metric sets and their hardware programming blocks for Intel GPU performance queries.
- It includes the end of one prior set, full `EuActivity1` through `EuActivity8`, and a `TestOa` validation-oriented set.

**Important symbols/configuration**
- Core counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, per-stage thread dispatch (`VsThreads`/`HsThreads`/`DsThreads`/`GsThreads`/`PsThreads`/`CsThreads`), engine busy, and GTI throughput.
- Equation DSL uses tokens like `A/B/C ... READ`, `FADD/FDIV/UMUL/UADD`, plus derived vars like `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$GpuMaxFrequency`.
- Set identity/config keys: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Hardware programming is split into `register_config` blocks: `NOA`, `OA`, `FLEX`, with many fixed register writes (e.g., `0xD900+`, `0xDC00+`, `0xE45x/0xE55x/...`).

**Dependencies**
- Depends on Mesa Intel perf/OA infrastructure that parses this XML, programs the listed registers, samples OA reports, and evaluates equations.
- Depends on MDAPI-compatible metadata fields (`mdapi_*`) and runtime platform constants (`$...` variables).

**Integration role**
- Provides pre-baked, GUID-addressable metric sets for tooling layers (Mesa perf queries, OA/MDAPI consumers).
- `EuActivity1..8` are variant sets that keep a shared base and rotate a small set of EU-pipeline focus counters via different `FLEX` configurations.
- `TestOa` appears intended for bring-up/regression checks with deterministic/simple counters (`TestCounter0..9`).

**Risks**
- High copy/paste surface: wrong register value, counter index, or `mdapi_supported_apis` mismatch can silently skew metrics.
- Similar metric names with different equations across sets increase interpretation risk.
- `TestOa` should not be confused with production telemetry; semantics are explicitly synthetic/test-like.

**Study notes**
- Compare `EuActivity1..8` as a matrix: constant base counters vs changed EU pipeline counters and `FLEX` writes.
- Trace one derived metric end-to-end (e.g., `GpuBusy`) to validate equation normalization against `$GpuCoreClocks`.
- Treat `hw_config_guid` as the stable external contract key for selecting a set.
