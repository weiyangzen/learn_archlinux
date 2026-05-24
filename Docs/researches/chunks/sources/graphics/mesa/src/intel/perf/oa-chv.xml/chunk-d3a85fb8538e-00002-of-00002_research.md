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
