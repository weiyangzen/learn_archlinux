## `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (CHUNK `chunk-8b61c12e590b-00003-of-00004`)

### Purpose
This chunk defines a large middle portion of Broadwell (`chipset="BDW"`) OA metric sets: counter metadata, counter equations, and low-level register programming (`NOA`, `OA`, `FLEX`) needed to collect those counters.

### Important symbols and configuration
- Metric sets visible here include:
  - `RasterizerAndPixelBackend`
  - `Sampler_1`, `Sampler_2`
  - `TDL_1`, `TDL_2`
  - `ComputeExtra`
  - `VMEPipe`
  - `GpuBusyness`
  - `TestOa` (MDAPI testing)
  - Start of `STC_PmaStall`
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
  - often `GpuBusy`, EU activity/stall, shader-thread dispatch counts
- Equation DSL patterns:
  - Sources like `A n READ`, `B n READ`, `C n READ`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`
  - Ops like `UMUL`, `UDIV`, `FDIV`, `FADD`
  - Derived counters normalize by `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`
- Scope gating:
  - `availability` uses `$SliceMask`, `$SubsliceMask`, and `$QueryMode`
  - `mdapi_supported_apis` varies per set/counter (graphics, compute, media paths)
- Hardware programming:
  - Very large `register_config type="NOA"` blocks with fixed magic register/value sequences
  - Set-specific `OA` mux programming and smaller `FLEX` setups
  - Each set keyed by `hw_config_guid`

### Dependencies
- Depends on Mesa Intel perf OA metric infrastructure that parses XML and programs OA/NOA/FLEX registers.
- Depends on BDW hardware counter layout and register semantics.
- Depends on MDAPI-style metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`) for tooling/UI categorization.

### Integration role
- Acts as a data/spec layer for runtime metric set selection and counter computation.
- Bridges high-level performance concepts (EU stall, sampler readiness, ring busyness, VME busy) to raw OA accumulator slots and register mux configuration.
- Enables multiple domain-focused profiling presets without code changes, via different `<set>` definitions.

### Risks and correctness concerns
- High copy/paste risk due to repeated counter templates across many sets; easy to introduce index/register mismatches.
- Magic register values are opaque; small edits can silently invalidate a whole set.
- Repeated counters across sets can drift in semantics/flags over time (`mdapi_usage_flags` inconsistencies are plausible).
- `availability` masks are critical; wrong mask yields misleading per-slice/subslice percentages.
- Chunk boundaries show truncation at both ends (starts mid-token, ends mid-counter), so full-set validation must be done against adjacent chunks.

### Study notes
- Treat each set as: `counter equations` + `register mux program` pair; both must match.
- Validate counters by grouping:
  - baseline GPU timing
  - EU/thread utilization
  - domain-specific block (rasterizer/sampler/thread dispatcher/media/rings)
- For comprehension, map equation inputs (`A/B/C/PERFCNT`) to OA report fields used by Mesa’s parser/generator.
- `TestOa` is useful as a sanity fixture: simple counters plus deterministic OA programming can help verify the pipeline before touching complex sets.
