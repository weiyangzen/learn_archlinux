## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00003-of-00026)

### Purpose
This chunk is a large middle section of ACMGT2 OA metric-set definitions for Intel GPU performance telemetry. It defines many `<set>` blocks with counters, equations, availability guards, and low-level `NOA`/`OA` register programming sequences.

### Important symbols and configuration
- Repeated base counters in most sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Equation DSL is heavily used:
  - Raw reads like `B n READ`, `C n READ`, `GPU_TIME`, `GPU_CLOCK`.
  - Derived normalization, mostly `% duration` via `... 100 UMUL $GpuCoreClocks FDIV`.
  - One bitfield-style reconstruction pattern for “PIXEL 2x2 LIT ...” counters uses weighted sums (`1,2,4,...,1024`) across B/C lanes.
- Availability predicates gate counters to topology:
  - `$GtSlice2/$GtSlice3/$GtSlice4/$GtSlice5`
  - `$GtSlice5XeCore*`
  - `$SliceMask ... << AND`
- Metadata fields are consistent and important for tooling:
  - `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`, `hw_config_guid`, `mdapi_supported_apis`.
- Register programming:
  - Large `register_config type="NOA"` scripts mostly through `0x00009884/0x00009888` plus `0x00000D04`.
  - `register_config type="OA"` setup via `0x0000D900+` range (mux/mask/select style programming).

### Set families visible in this chunk
- Tail of Thread Dispatcher metrics for `Slice5 Xe Core0..3` and per-port readiness.
- `TestOa` test set with validation-oriented counters (`Counter0..Counter9`) and expected-behavior descriptions.
- `AMFS1..AMFS5`:
  - AMFS cache hit/miss/shading request/stall metrics by slice.
  - AMFS L3 atomic/access/write metrics across slices.
- `ColorPipe1..ColorPipe15` plus start of `ColorPipe16`:
  - Render cache hit/read/write/alloc by L3 node.
  - Input/output-ready and stall percentages.
  - Pixel-post-process and PS-output availability.
  - Early-depth vs late-depth “PIXEL 2x2 LIT POST RASTERIZER” counters per slice.

### Dependencies
- Depends on Intel OA/NOA hardware counter infrastructure and the specific ACMGT2 register map.
- Depends on symbol macros provided by the perf metric system (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice masks).
- Consumed by Mesa Intel perf metric generation and MDAPI-facing layers for query exposure.

### Integration role
This is a declarative source-of-truth for ACMGT2 metric sets. Runtime/query code relies on these definitions to:
- Program OA/NOA registers correctly.
- Read the right accumulator slots.
- Compute normalized derived counters.
- Expose structured metric groups to profiling tools.

### Risks
- High copy/paste surface area across near-duplicate sets increases risk of wrong lane index, wrong slice guard, or wrong `hw_unit_type`.
- Register script ordering is fragile; small changes can silently misprogram muxes.
- Normalized `%` counters divide by `$GpuCoreClocks`; edge cases around very short/idle captures need careful handling.
- Partial chunk ends mid-definition (`ColorPipe16`), so completeness/consistency cannot be fully validated from this segment alone.

### Study notes
- Treat sets as templates by family (`AMFS*`, `ColorPipe*`) and diff them to isolate only slice/node deltas.
- Build a quick mapping table: counter symbol -> equation lane (`B/C index`) -> availability predicate -> expected HW unit.
- Validate each set’s OA mask/select registers against declared counters to catch drift.
- Pay extra attention to weighted-bitfield equations (`PIXEL_2x2...`) since they are easier to break than scalar reads.
