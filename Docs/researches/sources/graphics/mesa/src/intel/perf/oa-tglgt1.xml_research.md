# Research: sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml/chunk-3b7f2e452ce4-00001-of-00002_research.md` |
| 2 | 262144-418278 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml/chunk-3b7f2e452ce4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3b7f2e452ce4-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml` (chunk `00001/00002`)

### Purpose
Defines Intel Tiger Lake GT1 (`chipset="TGLGT1"`) OA performance metric sets for Mesa’s Intel perf pipeline. It maps raw OA/NOA/FLEX hardware counters into named, user-facing metrics (time, occupancy, bottlenecks, throughput, pipeline-stage health).

### Important symbols/configuration
- Top-level `<metrics version="1619078711">` with many `<set>` blocks, each with:
  - `name`, `symbol_name`, `underscore_name`
  - `hw_config_guid` (unique config identity)
  - `mdapi_supported_apis` (VK/OGL/OCL/IO/MEDIA subsets)
- Visible sets include:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `HDCAndSF`, `RasterizerAndPixelBackend`
  - `L3_1`..`L3_6`
  - `Sampler_1`
  - `TDL_1` (chunk ends mid-set; partial)
- Counter definitions consistently use:
  - `equation` expressions with a stack-like DSL (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`)
  - normalization by `$GpuCoreClocks`, `$GpuTimestampFrequency`, and HW constants (`$EuCoresTotalCount`, `$DualSubsliceMask`, `$SliceMask`)
  - `availability` masks for slice/dualsubslice-gated metrics
  - `mdapi_group`, `mdapi_usage_flags` tiers, semantic/unit typing
- Each set includes hardware programming blocks:
  - `<register_config type="NOA">`
  - `<register_config type="OA">`
  - `<register_config type="FLEX">`
  - dense register address/value sequences (e.g., `0x00009888`, `0x0000D9xx`, `0x0000E4/5/6/758`).

### Dependencies
- Consumed by Mesa Intel perf metric loader/parser and OA query infrastructure.
- Coupled to Intel OA hardware programming model and i915 perf stream semantics.
- Interop-oriented metadata (`mdapi_*`) indicates compatibility with external tooling conventions.

### Integration role
Acts as the chipset-specific metric catalog/config payload enabling runtime selection of metric sets and correct register programming for profiling/telemetry on TGL GT1.

### Risks
- High fragility: small register/equation errors can silently corrupt metrics.
- Repetition across sets increases drift risk (same base counters repeated with slight OA/NOA differences).
- Availability-mask misuse can expose invalid counters on unsupported slice/subslice configs.
- This chunk is incomplete (ends inside `TDL_1`), so full-file validation is still required.

### Study notes
- Treat equations as a DSL: first understand token semantics and variable namespace (`$...` symbols).
- Compare shared baseline counters across sets first, then focus on set-specific bottleneck/readiness counters.
- Verify any interpretation against parser/evaluator code and OA register programming path in Mesa before drawing conclusions.

### Chunk 2: `chunk-3b7f2e452ce4-00002-of-00002`

### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml` (chunk `...00002-of-00002`)

- **Purpose**
  - Defines Tiger Lake GT1 OA metric sets for runtime GPU performance collection, focused on high-level busyness and multiple EU activity profiling presets (`GpuBusyness`, `EuActivity1` … `EuActivity8`), plus a validation-oriented `TestOa` set.

- **Important symbols / configuration**
  - Repeated core counters across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`), engine busy counters (`RenderBusy`, `ComputeBusy`, `RenderAndComputeBusy`).
  - Throughput counters in several EU activity sets: `GtiReadThroughput`, `GtiWriteThroughput`.
  - EU-pipeline-specialized counters vary by set (FPU/EM/Send activity, stage-specific variants, and in `EuActivity7` an aggregate/derived `EuAvgIpcRate` formula).
  - Each set binds a unique `hw_config_guid`, `symbol_name`, `underscore_name`, API support tags, and three register blocks: `NOA`, `OA`, `FLEX`.

- **Dependencies**
  - Formula engine primitives (`READ`, `UADD`, `FADD`, `UMUL`, `FDIV`, etc.) and global variables like `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`.
  - Hardware counter domains `A`, `B`, `C`, plus `GPU_TIME` / `GPU_CLOCK`.
  - Driver/MDAPI consumers depend on metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`).

- **Integration role**
  - Acts as declarative source for OA metric programming and post-processing math for TGLGT1 in Mesa Intel perf tooling.
  - `EuActivity1-8` appears to be a rotating family of mutually exclusive sampling presets: common baseline counters + different FLEX/NOA wiring to expose different EU pipeline/stage signals.
  - `TestOa` is an explicit hardware query sanity set (named test counters, expected-value descriptions).

- **Risks / pitfalls**
  - Very high copy/paste density across sets; small mapping mistakes (e.g., `C` index differences, FLEX values) could silently skew metrics.
  - Counter descriptions sometimes reuse generic wording (e.g., compute/render streamer text), which can obscure interpretation if mappings differ.
  - Derived metrics (especially `EuAvgIpcRate`) are sensitive to denominator behavior and assumptions about counter semantics.
  - API support tags differ by set/counter; misinterpreting unsupported combinations can cause missing/invalid data in specific backends.

- **Study notes**
  - Track invariants first: baseline counters and repeated OA block patterns.
  - Then diff per-set deltas: stage-specific counters and `FLEX` register values are the main distinguishing parts.
  - `TestOa` is useful as a reference for verifying collection path correctness before trusting complex EU activity formulas.
