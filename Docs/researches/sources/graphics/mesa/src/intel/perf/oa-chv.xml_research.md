# Research: sources/graphics/mesa/src/intel/perf/oa-chv.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-chv.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-chv.xml/chunk-d3a85fb8538e-00001-of-00002_research.md` |
| 2 | 262144-481996 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-chv.xml/chunk-d3a85fb8538e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d3a85fb8538e-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-chv.xml` (chunk `00001/00002`)

### Purpose
Defines Intel Cherryview (`chipset="CHV"`) OA performance metric sets for Mesa/Intel perf tooling.  
This chunk contains multiple `<set>` profiles with derived counters and the register programming needed to collect them.

### Important symbols and configuration
- File-level schema: `<metrics version="1619078710" ...>`.
- Major metric sets visible in this chunk:
  - `RenderBasic` (`render_basic`)
  - `ComputeBasic` (`compute_basic`)
  - `RenderPipeProfile` (`render_pipe_profile`)
  - `HDCAndSF` (`hdc_and_sf`)
  - `L3_1`, `L3_2`, `L3_3`, partial `L3_4`
- Each set includes:
  - Many `<counter>` entries with:
    - `symbol_name`, `underscore_name`, `mdapi_group`, `mdapi_usage_flags`
    - `equation` using stack/RPN-like ops (`READ`, `UADD`, `UMUL`, `FDIV`, etc.)
    - optional `availability` gates (for example `$SliceMask`, `$SubsliceMask`, `$QueryMode`)
  - Hardware programming blocks:
    - `<register_config type="NOA">`
    - `<register_config type="OA">`
    - `<register_config type="FLEX">`
- Common base counters are repeated across sets (`GpuTime`, `GpuCoreClocks`, `GpuBusy`, EU activity/stall, shader thread dispatch, raster/output counters), then each set adds domain-specific counters (pipeline bottlenecks, HDC stalls, L3 bank activity/stalls, GTI metrics).

### Dependencies
- Depends on CHV OA/NOA/FLEX hardware register semantics and counter mux programming.
- Consumed by Mesa Intel perf metric loader/generator path and MDAPI-facing tooling.
- Counter equations depend on runtime variables/macros like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SliceMask`, `$GpuTimestampFrequency`.

### Integration role
- Acts as declarative source of truth for CHV perf observability.
- Enables selecting different metric sets based on profiling intent:
  - broad render/compute health (`RenderBasic`, `ComputeBasic`)
  - 3D stage bottlenecks (`RenderPipeProfile`)
  - HDC/SF and L3-focused diagnostics (`HDCAndSF`, `L3_*`).

### Risks / quality notes
- High copy/paste density across sets increases drift risk (same counter names/equations repeated many times).
- Metadata consistency should be checked:
  - some counters have empty `mdapi_supported_apis` while sibling sets fill it.
  - potential unit/equation mismatches are easy to introduce in repetitive throughput counters.
- Availability-gated counters (`$SliceMask`, `$SubsliceMask`, `$QueryMode`) can silently disappear depending on topology/query mode, which complicates downstream assumptions.
- Chunk ends mid-`L3_4` set (`SQ is full` counter not finished here), so full set validation requires chunk 2.

### Study notes
- Treat each set as a metric “preset” sharing a baseline plus a focus area.
- For analysis/debugging, map equation source letters (`A/B/C/PERFCNT/GPU_TIME/GPU_CLOCK`) to OA report fields in the consumer code.
- In next chunk, confirm:
  - completion of `L3_4`
  - additional sets (if any)
  - any cross-set naming/equation inconsistencies.

### Chunk 2: `chunk-d3a85fb8538e-00002-of-00002`

### `sources/graphics/mesa/src/intel/perf/oa-chv.xml` (chunk `00002-of-00002`)

**Purpose**
- Defines Cherryview (`chipset="CHV"`) OA performance metric sets for Mesa Intel perf collection, including counters, formulas, and hardware register programming blocks.
- This chunk covers late-file metric sets focused on raster/backend, sampler, and thread-dispatch diagnostics, plus an MDAPI validation/test set.

**Important symbols and configuration**
- Metric sets present here: `RasterizerAndPixelBackend`, `Sampler_1`, `Sampler_2`, `TDL_1`, `TDL_2`, `TestOa` (MDAPI testing).
- Common baseline counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader-thread dispatch counters, EU utilization/stall, raster/depth/output-merger counters, sampler counters, SLM/L3 counters, `ShaderBarriers`, `GTRequestQueueFull`.
- Equations use OA domains `A`, `B`, `C`, `PERFCNT`, `GPU_TIME`, `GPU_CLOCK` with postfix ops (`READ`, `UMUL`, `UDIV`, `FDIV`, `UADD`).
- Availability gating appears via topology/query variables: `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Each set binds a `hw_config_guid` and includes hardware programming blocks:
  - `register_config type="NOA"`: long mux/selector programming sequences (`0x00009840`, `0x00009888`, terminator writes including `0x000091BC`).
  - `register_config type="OA"`: OA counter routing/enable masks (`0x00002710`..`0x000027AC` ranges vary by set).
  - `register_config type="FLEX"`: repeated flex-register programming (`0x0000E458`..`0x0000E65C`).

**Dependencies**
- Depends on runtime-provided platform constants used in equations (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`, masks/query mode).
- Depends on CHV hardware counter semantics and register layout matching these hardcoded values.
- MDAPI metadata fields (`mdapi_*`) indicate intended tooling/API exposure categories.

**Integration role**
- Supplies the metric-set catalog that profiling/perf tooling selects by `symbol_name`/GUID.
- Enables both high-level KPI collection and focused diagnosis:
  - `RasterizerAndPixelBackend`: raster/PS/output readiness and drop stages.
  - `Sampler_1`/`Sampler_2`: per-subslice sampler input/output readiness.
  - `TDL_1`/`TDL_2`: thread-dispatch readiness and thread-header port pressure.
  - `TestOa`: deterministic test counters for validation of OA plumbing/math.

**Risks**
- Very high copy/paste density across sets increases risk of silent mismatch (wrong mask, wrong OA mux bit, wrong description-to-equation pairing).
- Set-specific `OA`/`NOA` register differences are subtle; accidental edits can invalidate only one set while others still work.
- Availability predicates (`$SliceMask`/`$SubsliceMask`) can hide counters on some SKUs, leading to confusing “missing metric” behavior.
- `GTRequestQueueFull` depends on `QueryMode`; consumers must handle unsupported modes gracefully.

**Study notes**
- Treat this file as generated/config-data style: correctness is mostly in exact register values and equation-token wiring.
- When auditing a metric set, verify three things together: counter equation index (`A/B/C n`), availability mask, and corresponding `OA/NOA` register programming.
- `TestOa` is useful as a sanity anchor for parser/runtime behavior before trusting complex diagnostic sets.
