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
