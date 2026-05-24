## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00023-of-00026)

### Purpose
This chunk defines **Intel OA metric sets for ACMGT2** focused on:
- `ThreadDispatcher37` … `ThreadDispatcher46`
- `URB1` … `URB4`
- `VectorEngine1` … start of `VectorEngine4` (truncated in this chunk)

It maps low-level OA/NOA counter streams into named MDAPI-style metrics for profiling (VK/OGL/OCL/IO).

### Important symbols/configuration
- Common baseline counters in each set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Set metadata pattern:
  - `chipset="ACMGT2"`, unique `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Metric equation DSL patterns:
  - Percent metrics: `B/C <idx> READ 100 UMUL $GpuCoreClocks FDIV`
  - Event sums: repeated `READ ... UADD`
- Availability gating:
  - Fine-grained macros like `$GtSlice2XeCore0`, `$GtSlice5XeCore3`, or slice-level `$GtSlice2`.
- Register programming blocks:
  - `register_config type="NOA"`: long mux/programming sequences (notably `0x00009884` selector + many `0x00009888` writes).
  - `register_config type="OA"`: OA control/filter registers (`0xD900`-`0xD97C`, etc.).

### Integration role
This XML is a data source for Mesa Intel perf metric generation/runtime selection:
- Each `<set>` is a selectable metric configuration.
- `availability` and `hw_config_guid` allow hardware/topology-specific activation.
- `mdapi_group`, `usage_flags`, and naming feed tooling/UI grouping.

### Dependencies
- Depends on Mesa Intel OA metric parser/equation evaluator.
- Depends on GPU topology variables and platform constants (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/core availability macros).
- Depends on hardware OA/NOA register semantics for ACMGT2.

### Risks / review flags
- High copy/paste surface: many near-identical sets differ by small register/value changes; easy to introduce silent mismatches.
- Mixed semantic wording: several `GPGPU DISPATCH` counters describe “percentage of time” but are typed as `uint64`/`events` and use pure `UADD` (not normalized by clocks).
- OA mask/value changes across related sets (e.g., ThreadDispatcher/VectorEngine variants) are subtle and hard to validate manually.
- Chunk is partial; `VectorEngine4` is cut off, so completeness/consistency for that set cannot be confirmed here.

### Study notes
- Read sets as: **metadata → derived counters/equations → NOA mux program → OA filter/mask program**.
- For debugging wrong numbers, first verify:
  1. `availability` macro matches target slice/core,
  2. NOA selector (`0x09884`) phase and corresponding `0x09888` payload order,
  3. equation type (normalized percent vs raw event sum).
