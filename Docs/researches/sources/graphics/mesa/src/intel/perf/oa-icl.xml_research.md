# Research: sources/graphics/mesa/src/intel/perf/oa-icl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-icl.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-icl.xml/chunk-cfca0fa04d07-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-icl.xml/chunk-cfca0fa04d07-00002-of-00003_research.md` |
| 3 | 524288-594781 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-icl.xml/chunk-cfca0fa04d07-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cfca0fa04d07-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-icl.xml` (CHUNK `chunk-cfca0fa04d07-00001-of-00003`)

- **Purpose**
  - XML metric catalog for Intel **ICL (Ice Lake)** OA/NOA performance monitoring.
  - Defines multiple metric sets (render/compute/pipeline/L3-focused) with derived counters, hardware programming blobs, and MDAPI-facing metadata.

- **Important symbols/configuration**
  - Top-level: `<metrics version="1619078711">`.
  - Per-set identity keys: `name`, `chipset="ICL"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
  - Counter schema repeats across sets: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, `low_watermark/high_watermark`.
  - Equation DSL tokens in this chunk: `READ`, `UADD`, `USUB/FSUB`, `UMUL/FMUL`, `UDIV/FDIV`, constants, and variable refs like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`.
  - Hardware programming blocks per set:
    - `register_config type="NOA"`: long mux/program sequences (`0x9888` stream etc.).
    - `register_config type="OA"`: OA control/select registers (`0x2710`..`0x27xx` range).
    - `register_config type="FLEX"`: FLEX EU/L3 selector registers (`0xE458` etc.).
  - Metric sets seen in this chunk: `RenderBasic`, `ComputeBasic`, `ComputeExtended`, `ComputeL3Cache`, `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`, `L3_1`, and start of `L3_2`.

- **Dependencies**
  - Depends on Intel OA hardware counter semantics and ICL register layouts.
  - Consumed by Mesa Intel perf metric loader/codegen path (from `src/intel/perf`) and MDAPI-style tooling.
  - Relies on runtime constants/macros (`$GpuTimestampFrequency`, EU/slice/subslice counts/masks) provided by the surrounding perf framework.

- **Integration role**
  - Bridges raw OA/NOA counter streams to user-facing metrics (utilization, throughput, bottlenecks, stage stalls).
  - Enables per-workload profiling views (basic overview, compute extended, L3 cache analysis, 3D pipe profiling, rasterizer/pixel backend).

- **Risks and caveats**
  - Formula correctness is fragile; small equation/register mistakes can silently skew metrics.
  - `FDIV/UDIV` ratios can be unstable if denominators are zero/near-zero (depends on runtime guard behavior outside this XML).
  - Availability-gated counters (`$SubsliceMask`, `$SliceMask`) can disappear on different SKUs; tools must handle missing counters.
  - Symbol reuse across sets (same counter names/symbols) requires set-scoped handling to avoid collisions.
  - This is a **partial chunk**; final validation needs later chunks to confirm completeness and cross-set consistency.

- **Study notes for next chunks**
  - Verify GUID uniqueness and set naming consistency across full file.
  - Check whether OA/FLEX configs differ intentionally between similar sets (e.g., `RenderBasic` vs `HDCAndSF` variants).
  - Audit ratio counters and watermark thresholds for intended diagnostic meaning.
  - Confirm parser/codegen expectations for repeated counter symbols and mid-file truncation handling.

### Chunk 2: `chunk-cfca0fa04d07-00002-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-icl.xml` (chunk `00002/00003`)

### Purpose
This chunk defines multiple Intel ICL OA metric sets and their hardware programming for GPU performance collection. It mixes:
- reusable baseline counters (GPU time/clocks, shader thread dispatch, raster/output, EU activity),
- set-specific diagnostic counters (L3 bank stall, sampler pipeline state, thread-dispatch readiness),
- and low-level register programming (`NOA`, `OA`, `FLEX`) required to activate each set.

### Important symbols/configuration
- Metric-set identifiers in this chunk include:
  - `L3_3` (`L2Bank1 stalled metric set`)
  - `L3_4` (`L2Bank4 stalled metric set`)
  - `L3_5` (`L2Bank5 stalled metric set`)
  - `Sampler_1`, `Sampler_2`
  - `TDL_1`, `TDL_2`, start of `TDL_3`
- Each `<set>` carries `hw_config_guid` and `mdapi_supported_apis` (e.g., `VK OGL OCL ...`) for tool/runtime selection.
- Counter math uses Mesa OA RPN-like equations (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`) with variables such as:
  - `$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, `$VsThreads`, `$PsThreads`.
- Availability gating is explicit:
  - slice-level: `$SliceMask 1 AND`
  - subslice-level: `$SubsliceMask <bit> AND`
- `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type` classify counters for downstream profiling UIs/APIs.

### Dependencies
- Depends on Intel OA counter infrastructure understanding:
  - A/B/C counter banks and special sources like `GPU_TIME`, `GPU_CLOCK`.
- Depends on MDAPI-compatible metadata conventions (`mdapi_*` fields).
- Depends on correct hardware register sequences per set (large `NOA` blocks plus `OA`/`FLEX` setup).

### Integration role
- This is declarative input consumed by Mesa Intel perf codegen/runtime to expose OA metric sets to profilers.
- Repeated baseline counters across sets ensure cross-set comparability, while per-set counters/registers target focused bottlenecks:
  - L3 bank stall localization,
  - sampler input/output/cache behavior,
  - PS vs non-PS thread dispatcher pressure (TDL sets).

### Risks / gotchas
- High copy/paste surface: many near-identical sets with small but critical differences in equations and register values.
- Index drift risk: counter equations rely on exact A/B/C slot mapping; wrong slot silently corrupts metric meaning.
- Availability-mask mismatch risk on SKUs with different slice/subslice topology.
- Mixed semantics (`duration`, `event`, `throughput`) can be misinterpreted if consumers ignore units/max equations.
- Chunk is partial (starts/ends mid-context), so full set completeness/consistency must be validated against adjacent chunks.

### Study notes
- Track patterns by set family:
  - `L3_*`: same baseline + one bank-stall counter + mostly shared register skeleton.
  - `Sampler_*`: baseline + sampler texel/cache + per-subslice sampler readiness.
  - `TDL_*`: baseline + thread-dispatch readiness (PS/non-PS split) + queue fullness.
- When reviewing changes, diff at three layers:
  1. `<counter>` list/order and equations,
  2. availability masks,
  3. `NOA/OA/FLEX` register payloads.

### Chunk 3: `chunk-cfca0fa04d07-00003-of-00003`

### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-icl.xml` (chunk `...00003-of-00003`)

**Purpose**
- Defines Intel ICL OA metric sets and counter formulas for GPU performance telemetry.
- This chunk contains the end of one large render/dispatcher-oriented set, then full/partial definitions for `Gpu Rings Busyness`, `TestOa`, and `AsyncCompute`.

**Important symbols and configuration**
- Metric-set identifiers:
  - `symbol_name="GpuBusyness"` (`set name="Gpu Rings Busyness"`, GUID `40dc79f2-88c8-47c6-8f86-f509e39fbe5d`)
  - `symbol_name="TestOa"` (GUID `e617cfd5-6cc5-4143-8994-cd36cebb921f`)
  - `symbol_name="AsyncCompute"` (GUID `eca4858e-27a4-4bcf-a57f-2616e2f08950`)
- Counter equation model:
  - RPN-style equations (`READ`, `UMUL`, `UDIV`, `FDIV`, `FMUL`) using OA slots like `A 0`, `B 7`, `C 4`.
  - Derived counters depend on shared variables such as `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`.
- Metric domains represented:
  - Fragment/raster/output/sampler/L3 activity (tail of previous set).
  - Per-ring busyness (`RenderBusy`, `Vdbox0Busy`, `Vdbox1Busy`, `VeboxBusy`, `BlitterBusy`, `PoshEngineBusy`, `AnyRingBusy`).
  - Validation-style counters in `TestOa` (`TestCounter0..8`).
  - Async graphics/compute activity (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`, FPU0/1 activity, `EuActive`, `EuStall`, `EuThreadOccupancy`).
- Hardware programming blocks:
  - Extensive `register_config type="NOA"` sequences (mux programming).
  - `register_config type="OA"` (OA unit control/select registers).
  - `register_config type="FLEX"` (flex EU counter routing/programming).
- Availability gating appears earlier in chunk via `availability="$SubsliceMask ... AND"` for subslice-specific dispatcher counters.

**Dependencies**
- Depends on Intel OA hardware counter layout for ICL (A/B/C counter banks and register addresses).
- Depends on Mesa Intel perf equation interpreter and variable resolver (for `$...` symbols and arithmetic ops).
- Depends on MDAPI metadata consumers (`mdapi_group`, usage tiers, supported API tags).

**Integration role**
- Acts as a declarative source consumed by Mesa Intel perf tooling/drivers to expose named metrics to profilers.
- `hw_config_guid` values likely provide stable external identity for metric-set selection/caching across tooling.
- `mdapi_usage_flags` and grouping fields organize UI/API presentation tiers (overview/system/frame/batch/draw).

**Risks / correctness concerns**
- High fragility: any wrong NOA/OA/FLEX register value can silently produce invalid metrics.
- Equation-slot coupling risk: remapping A/B/C slot programming without updating equations breaks derived values.
- Mixed counter types (`uint64` vs `float`) and normalization math can create mis-scaling if base clocks/time are inconsistent.
- `TestOa` appears intentionally synthetic; accidental exposure as production guidance could mislead analysis.

**Study notes**
- Treat this XML as a hardware-contract layer: equations + mux programming must be read together.
- For verification, prioritize cross-checking:
  - OA register programming vs equation slot usage,
  - derived percentage counters vs expected bounds (`max_equation="100"`),
  - set GUID stability and naming compatibility with downstream tooling.
- The chunk is incomplete for full-file structure, but clearly represents the file’s final metric-set region and closing `</metrics>`.
