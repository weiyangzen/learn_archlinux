# Research: sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml/chunk-dcf3a8fb0c14-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml/chunk-dcf3a8fb0c14-00002-of-00003_research.md` |
| 3 | 524288-541228 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml/chunk-dcf3a8fb0c14-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dcf3a8fb0c14-00001-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml` (bytes 0–262144)

### Purpose
Defines Intel OA performance metric sets for chipset `CFLGT3` (Coffee Lake GT3). This is declarative metadata for GPU profiling: counters, formulas, API visibility, and register programming blobs.

### Important symbols/configuration
- Top-level `<metrics version="1619078711">` with multiple `<set>` blocks.
- Metric sets visible in this chunk include:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (starts here, truncated in this chunk)
- Each set carries:
  - `hw_config_guid` (stable config ID)
  - `mdapi_supported_apis` (e.g., `VK OGL OCL IO BB`)
  - Many `<counter>` entries with:
    - `symbol_name`, `units`, `semantic_type`, `mdapi_group`, usage tiers
    - stack-machine equations (`READ`, `UADD`, `UMUL`, `FDIV`, `FMAX`, etc.)
    - derived vars like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`
    - conditional availability (`$SubsliceMask`, `$SliceMask`, `$QueryMode`)
- Hardware programming blocks per set:
  - `<register_config type="NOA">`
  - `<register_config type="OA">`
  - `<register_config type="FLEX">`

### Dependencies
- Depends on Intel OA/NOA/FLEX counter infrastructure and CFLGT3 register layouts.
- Depends on Mesa Intel perf expression evaluator for the equation DSL.
- Mapped to MDAPI-style grouping/usage/API metadata for tooling interoperability.

### Integration role
Acts as chipset-specific source-of-truth for perf query definitions; Mesa tooling/runtime uses it to expose counters and to program OA streams correctly for selected metric sets.

### Risks / caveats
- This is a partial chunk; final `HDCAndSF` register block is cut off, so completeness cannot be verified here.
- Small equation/mask mistakes can silently skew metrics (especially ratios/percentages and per-subslice counters).
- Several counters rely on derived denominators (`GpuCoreClocks`, thread counts); zero/near-zero windows can create unstable ratios.
- API support tags differ per counter/set; consumers must filter correctly.

### Study notes
- Start by comparing `RenderBasic` vs `ComputeBasic` to see shared baseline vs workload-specific counters.
- `RenderPipeProfile` emphasizes pipeline bottleneck/stall diagnostics (VF/VS/HS/DS/GS/SF/CL/etc.).
- `MemoryReads`/`MemoryWrites` split GTI and L3 traffic by producer/consumer path.
- `ComputeExtended` and `ComputeL3Cache` add deeper EU instruction-mix and L3 bank/cache behavior detail.

### Chunk 2: `chunk-dcf3a8fb0c14-00002-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml` (bytes 262144–524288)

### Purpose
This chunk is a chipset-specific OA metric catalog for Intel `CFLGT3` (Coffee Lake GT3).  
It defines multiple metric sets (`L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`, start of `PMA_Stall`) combining:
- human-facing counter metadata
- equations for derived values
- low-level register programming blocks (`NOA`, `OA`, `FLEX`).

### Important symbols/configuration
- **Set identity/config**: `name`, `symbol_name`, `underscore_name`, `chipset="CFLGT3"`, `hw_config_guid`.
- **Counter schema**: `data_type`, `units`, `semantic_type`, `equation`, `max_equation`, `availability`, `mdapi_*`.
- **Equation VM style**: stack-like ops (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.) over sources like `A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`.
- **Baseline counters repeated across sets**: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, shader-thread counts, EU activity/stall, sampler/raster/output counters.
- **Specialized counters by set**:
  - `L3_*`: per-bank L3 active/stalled metrics.
  - `RasterizerAndPixelBackend`: rasterizer/PS pipeline readiness.
  - `Sampler`: per-subslice sampler input/output readiness.
  - `TDL_*`: thread dispatcher readiness (PS/non-PS, header ports).
  - `ComputeExtra`: adjusted FPU1 activity including extended math terms.
  - `VMEPipe`: media/VME busy signals.
  - `GpuBusyness`: ring-level busy% (Render/VDBOX/VEBOX/Blitter/Any).
  - `TestOa`: synthetic validation counters.
- **Register programming**:
  - Heavy use of `0x00009888` multiplexed `NOA` writes.
  - `OA` blocks define counter routing/masks (`0x00002770+` ranges vary by set).
  - `FLEX` config mostly reused, but differs in some sets (e.g., `VMEPipe`, `TestOa`).

### Dependencies
- Depends on Intel OA hardware semantics for `CFLGT3` and correct register mux programming.
- Consumed by Mesa/Intel perf metric ingestion and MDAPI-compatible tooling expecting these schema fields and GUIDs.
- Relies on runtime constants/props (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, masks, query mode).

### Integration role
This XML is a declarative bridge between hardware counters and user-visible metrics.  
At runtime, tooling selects a metric set by symbol/GUID, programs registers from `register_config`, samples OA streams, then evaluates equations to expose normalized counters in profiling APIs/tools.

### Risks and pitfalls
- **High copy-paste surface** across similar sets can introduce silent mismatches (equations vs register config).
- **Counter validity gating** via `availability` (`$SliceMask`, `$SubsliceMask`, `$QueryMode`) can be misinterpreted if caller ignores masks.
- **Normalization sensitivity**: many `%` counters divide by `$GpuCoreClocks`; low/zero-clock intervals can destabilize results.
- **Set-specific OA masks** are easy to misconfigure; incorrect bitmasks can yield nonsensical data.
- **Partial chunk**: ends mid-`PMA_Stall` counter definition, so this view is incomplete.

### Study notes
- Treat each `<set>` as an atomic profiling profile: metadata + equations + register recipe.
- Compare `L3_1`/`L3_2`/`L3_3` diffs to understand how one framework targets different banks/signals.
- Use `TestOa` as a sanity reference for equation parsing and expected scaling behavior.
- For debugging odd metrics, inspect three layers together: `availability`, equation source channels (`A/B/C/...`), and corresponding `NOA/OA` mux setup.

### Chunk 3: `chunk-dcf3a8fb0c14-00003-of-00003`

## [sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml) (chunk `00003-of-00003`)

- **Purpose (in this chunk):** Final part of the CFL GT3 OA metrics definition, ending one prior metric set and defining the `AsyncCompute` set for chipset `CFLGT3`, then closing `</metrics>`.
- **Important symbols/config:**
  - `set` metadata: `name="AsyncCompute metrics set"`, `symbol_name="AsyncCompute"`, `hw_config_guid="0c824ec1-af53-4545-84a3-ede5e3572fc1"`, `mdapi_supported_apis="VK OGL OGL4 OCL MEDIA IO BB"`.
  - Core counters: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader-thread counters: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`.
  - EU utilization counters: `Fpu0Active/Fpu1Active` plus VS/PS/CS variants, `EuThreadOccupancy`, `EuActive`, `EuStall`.
  - Equation language appears stack/RPN-like (`READ`, `UMUL`, `UDIV`, `FDIV`, `FMUL`) using accumulator banks (`A`, `B`, `GPU_TIME`, `GPU_CLOCK`) and platform vars (`$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuTimestampFrequency`).
  - Register programming blocks present: `NOA`, `OA`, `FLEX` with explicit MMIO addresses/values (e.g., heavy `0x00009888` NOA sequence; OA at `0x00002710..0x0000277C`; FLEX at `0x0000E458..0x0000E65C`).
- **Dependencies:**
  - Hardware-dependent constants/vars (`$GpuMaxFrequency`, `$SliceMask`, EU counts, timestamp frequency).
  - Consumers that understand MDAPI fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`) and this equation DSL.
  - OA/NOA/FLEX register loader path that applies these configs for metric collection.
- **Integration role:**
  - Acts as declarative source for Intel performance metrics on Coffee Lake GT3: both counter derivation formulas and low-level register configs needed to expose usable telemetry in profiling/perf tooling.
- **Risks / caveats:**
  - Arithmetic edge cases if denominators are zero (`$GpuTime`, `$GpuCoreClocks`, EU totals).
  - Hardware mismatch risk: register configs are chipset-specific (`CFLGT3`); applying on wrong SKU/gen would yield invalid metrics.
  - Partial-chunk limitation: earlier file context (other sets, global conventions) is not visible here, so cross-set consistency can’t be fully verified from this chunk alone.
- **Study notes:**
  - Track which counters normalize by clocks vs EU counts; that distinguishes “time busy” vs “per-EU utilization”.
  - The `A n READ` index mapping is central; understanding what each slot captures is necessary for validating formulas.
  - `mdapi_usage_flags` tiers (`Tier1/2/3`) provide a practical hint about intended dashboard/analysis priority.
