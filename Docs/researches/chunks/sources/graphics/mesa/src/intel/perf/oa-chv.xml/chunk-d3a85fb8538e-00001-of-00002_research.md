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
