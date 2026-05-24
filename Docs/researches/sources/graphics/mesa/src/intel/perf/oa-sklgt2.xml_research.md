# Research: sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml/chunk-899156df7399-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml/chunk-899156df7399-00002-of-00003_research.md` |
| 3 | 524288-597265 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml/chunk-899156df7399-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-899156df7399-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml` (chunk `00001/00003`)

### Purpose
This XML defines Intel Skylake GT2 OA performance metric sets used by Mesa Intel perf tooling. It maps low-level OA/NOA/FLEX register programming plus equation-based counter derivations into higher-level metrics for render, compute, pipeline bottlenecks, and memory traffic analysis.

### Important symbols and configuration
- Top-level schema: `<metrics version="1619078710" ...>` with multiple `<set>` blocks keyed by `symbol_name`/`underscore_name` and per-set `hw_config_guid`.
- Visible metric sets in this chunk:
  - `RenderBasic`
  - `ComputeBasic`
  - `RenderPipeProfile`
  - `MemoryReads`
  - `MemoryWrites`
  - `ComputeExtended`
  - `ComputeL3Cache` (partial; chunk ends mid-counter)
- Counter definitions include:
  - Identity metadata: `name`, `symbol_name`, `description`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`.
  - Math spec: `equation`, optional `max_equation`, optional `availability`.
  - Data typing/unit semantics: `data_type`, `units`, `semantic_type`.
- Equation DSL uses stack-like ops and symbolic vars:
  - Ops seen: `READ`, `UMUL`, `UDIV`, `FDIV`, `UADD`, `USUB`, `FADD`, `FMAX`.
  - Common vars: `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuSlicesTotalCount`, `$SubsliceMask`, `$SliceMask`, `$SkuRevisionId`.
- Register programming blocks per set:
  - `register_config type="NOA"`: long mux programming sequences (notably `0x00009840`, `0x00009888`).
  - `register_config type="OA"`: OA counter control/select registers (`0x00002710+` range).
  - `register_config type="FLEX"`: flex EU counter selection (`0x0000E458+` range).
- Hardware stepping/slice gating is explicit via `availability` expressions (e.g., `SkuRevisionId` split paths, `SliceMask`/`SubsliceMask` checks).

### Dependencies and integration role
- Depends on Mesa Intel perf metric loader/parser that understands this XML schema and equation language.
- Coupled to Intel HW counter routing semantics for SKLGT2; NOA/OA/FLEX configs must match kernel/driver OA collection behavior.
- Exposed to profiling stacks through MDAPI-style metadata (`mdapi_*` fields), enabling API/tool filtering and UI grouping.
- This file is likely generated/maintained with strict format expectations; downstream codegen/runtime expects symbol stability.

### Risks and maintenance concerns
- High copy/paste surface: many near-duplicate counters/register configs across sets and SKU-stepping branches; easy to introduce silent inconsistency.
- Stepping-specific register variants are dense and brittle; wrong `availability` guard can misprogram counters on some revisions.
- Some semantic/doc inconsistencies are visible (example: “Untyped Bytes Read” description says “typed memory bytes read”).
- Ratio counters can divide by zero depending on workload/capture window (e.g., `*PerCacheLine` formulas) unless runtime clamps/guards.
- API support tags are inconsistent (some empty, some explicit) even for similar counters; may affect tool discoverability.
- Chunk is truncated mid-`ComputeL3Cache` counter list, so full set completeness/consistency cannot be validated from this segment alone.

### Study notes
- Treat this as declarative metric-pack data:
  - Counter equations define derived semantics.
  - Register configs define raw data plumbing.
- For understanding behavior quickly, compare:
  - `RenderBasic` vs `ComputeBasic` (shared core counters, different focus).
  - `MemoryReads` vs `MemoryWrites` (mirrored GTI/L3 traffic attribution).
  - `ComputeExtended` and `ComputeL3Cache` for deeper EU/L3 breakdown.
- Follow-up in later chunks should verify:
  - Completion of `ComputeL3Cache`.
  - Additional sets and any cross-set symbol reuse collisions.
  - Whether register sequences differ materially by stepping or mostly by minor mux values.

### Chunk 2: `chunk-899156df7399-00002-of-00003`

### `sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml` (chunk `chunk-899156df7399-00002-of-00003`)

**Purpose**
- This chunk is a large middle segment of the SKL GT2 OA metrics catalog: declarative metric-set definitions, counter formulas, and hardware register programming blocks.
- It focuses on L3/GTI behavior, HDC/SF, rasterizer/pixel backend, sampler, thread dispatcher latency/readiness (TDL), and compute-extra EU pipe activity.

**Important symbols and configuration**
- Repeated per-set metadata: `name`, `symbol_name`, `underscore_name`, `chipset="SKLGT2"`, `hw_config_guid`, `mdapi_supported_apis`.
- Reusable baseline counters appear across many sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader thread dispatch counters, EU activity/stall, raster/sample/texel counters, SLM and L3 data-port counters.
- Set-specific groups in this chunk:
  - `HDCAndSF`: HDC stalls by subslice, polygon data readiness.
  - `L3_1`, `L3_2`, `L3_3`: per-bank L3 active/stalled diagnostics.
  - `RasterizerAndPixelBackend`: pixel/raster pipeline readiness.
  - `Sampler`: subslice sampler input/output availability.
  - `TDL_1`, `TDL_2`: thread dispatcher readiness (PS/non-PS and per-port header readiness).
  - `ComputeExtra`: `Fpu1Active` and adjusted variant including ext math.
- Equation DSL is central (`A/B/C/PERFCNT ... READ`, `UADD/USUB/UMUL/UDIV`, `FDIV/FADD/FMUL`, variable refs like `$GpuCoreClocks`).
- Hardware programming blocks per set: `register_config` of types `NOA`, `OA`, `FLEX` with fixed MMIO address/value tables (e.g., `0x00009888`, `0x0000271x`, `0x0000E4/5/6/758`).
- Conditional exposure uses `availability` with masks (`$SliceMask`, `$SubsliceMask`) and query-mode gating (`true $QueryMode &&`).

**Dependencies**
- Depends on Intel OA/NOA/FLEX hardware counter infrastructure for Skylake GT2.
- Depends on Mesa Intel perf metric parser/evaluator for:
  - formula execution,
  - variable substitution (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, etc.),
  - register programming workflow.
- Depends on MDAPI-facing consumers via `mdapi_*` fields for grouping, tiers, and API visibility.

**Integration role**
- Acts as declarative source-of-truth for selecting/programming OA metric sets and deriving normalized counters at runtime.
- Bridges low-level hardware signals (A/B/C/PERFCNT + register mux config) to higher-level profiling metrics exposed to tooling.

**Risks / gotchas**
- High duplication across sets increases drift risk (same base counters replicated with slight API/group/availability differences).
- Formula/unit mismatch risk (e.g., throughput vs event counters, scaling factors like `4 UMUL`, `64 UMUL`).
- Mask-gated counters can silently disappear/zero on unsupported slice/subslice layouts.
- `QueryMode`-gated counters (`GTRequestQueueFull`) may be unavailable in some capture modes.
- Register table correctness is brittle; one wrong mux value can invalidate an entire set.

**Study notes**
- Treat each `<set>` as an independently programmed OA profile with a shared “base block” plus domain-specific probes.
- For maintainability review, compare repeated baseline counters across sets first, then inspect only delta counters + `register_config`.
- This chunk starts/ends mid-file (partial context): opening/closing consistency, schema constraints, and tail of `ComputeExtra` must be validated against adjacent chunks.

### Chunk 3: `chunk-899156df7399-00003-of-00003`

## Chunk: `sources/graphics/mesa/src/intel/perf/oa-sklgt2.xml` (chunk-899156df7399-00003-of-00003)

### Purpose
This chunk defines multiple **SKLGT2 OA metric sets** near the end of the file, including:
- `VMEPipe` (Media VME pipeline activity)
- `GpuBusyness` (ring/engine busyness by command streamer)
- `FfBottlenecks` (fixed-function and stage bottleneck indicators)
- `TestOa` (MDAPI validation/test counters)
- `PMA_Stall` (stencil-cache/PMA stall metric)
- `AsyncCompute` (graphics+compute concurrency and EU pipe activity)

Each set combines human-facing counters with low-level `NOA`, `OA`, and `FLEX` register programming.

### Important Symbols / Configuration
- Set-level identifiers: `name`, `symbol_name`, `underscore_name`, `chipset="SKLGT2"`, `hw_config_guid`, `mdapi_supported_apis`.
- Reused baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Equation DSL patterns:
  - Raw accumulator reads like `A n READ`, `B n READ`, `C n READ`
  - Ratios/percent normalization via `... 100 UMUL $GpuCoreClocks FDIV`
  - Topology constants: `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuMaxFrequency`
  - Conditional availability appears at least once (`availability="$SliceMask 1 AND"` in `PMA_Stall`)
- `FfBottlenecks` includes stage-specific counters and watermark hints (`low_watermark`, `high_watermark`) for “Indicate” use.
- `TestOa` is explicitly synthetic/diagnostic (`TestCounter0..8`) and includes factor expectations in descriptions.

### Dependencies
- Depends on Mesa Intel perf metric parser/generator that understands:
  - Counter equation bytecode/DSL tokens (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMUL`)
  - Register config blocks for OA programming.
- Depends on SKLGT2 hardware counter mux/register semantics (addresses such as `0x9888`, `0x2740` family, `0xE45x` FLEX).
- MDAPI/consumer tooling depends on stable `symbol_name`, `mdapi_group`, usage flags, and GUIDs.

### Integration Role
- Acts as a declarative source for runtime metric set selection/programming on Intel Skylake GT2.
- Bridges hardware signals into higher-level perf diagnostics used by graphics/compute/media profiling UIs and APIs.
- `GpuBusyness` and `FfBottlenecks` are likely operator-facing triage sets; `TestOa` supports validation/regression of counter plumbing.

### Risks
- Very high sensitivity to register values/order: small edits can silently corrupt metric meaning.
- Counter math pitfalls:
  - Division by tiny/zero-like intervals (especially with short samples) may destabilize derived rates.
  - Mixed integer/float ops in DSL can introduce interpretation errors if tooling changes.
- Semantic drift risk if symbol names stay same but equations/register mux change.
- `TestOa` counters are not workload semantics; misuse in production analysis could mislead.

### Study Notes
- Map `A/B/C` slots per set to programmed OA mux registers to understand true signal provenance.
- Compare repeated `GpuTime/GpuCoreClocks` blocks across sets to confirm normalization consistency.
- For bottleneck counters, review `low/high_watermark` handling in consumers (alert coloring/threshold logic).
- Treat GUIDs as versioned identities; track changes by GUID+equation+register tuple, not name alone.
