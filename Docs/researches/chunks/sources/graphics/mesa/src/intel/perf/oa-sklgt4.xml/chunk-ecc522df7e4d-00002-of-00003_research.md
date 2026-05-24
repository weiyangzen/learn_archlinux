## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml` (chunk 2/3)

### Purpose
This chunk defines multiple **SKLGT4 OA metric sets** (e.g., `L3_1`, `L3_2`, `L3_3`, `RasterizerAndPixelBackend`, `Sampler`, `TDL_1`, `TDL_2`, `ComputeExtra`, `VMEPipe`, `GpuBusyness`, `TestOa`) with:
- Counter metadata (name, units, type, formulas, API scope).
- Hardware programming blocks (`register_config` for `NOA`, `OA`, `FLEX`) needed to collect those counters.

### Important symbols and configuration
- Core/common counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader/EU activity counters (`VsThreads`, `PsThreads`, `EuActive`, `EuStall`, etc.).
- Formula language patterns:
  - Raw reads: `A/B/C/PERFCNT <idx> READ`.
  - Derived math: `UMUL`, `UDIV`, `FDIV`, `UADD`, `FADD`.
  - Normalization via `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuSubslicesTotalCount`.
- Availability guards:
  - Slice/subslice gating: `$SliceMask ... AND`, `$SubsliceMask ... AND`.
  - Query-mode gating: `true $QueryMode &&`.
- Register programming:
  - Heavy use of `NOA` writes to `0x00009888` (mux/program stream), plus `0x00009840`, `0x000091BC`.
  - `OA` register masks/selectors around `0x00002710..0x000027AC`.
  - `FLEX` programming mostly `0x0000E458..0x0000E65C` (with a reduced FLEX block in `VMEPipe`).

### Dependencies
- Depends on platform constants/runtime variables referenced in equations:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuThreadsCount`, `$SliceMask`, `$SubsliceMask`, `$QueryMode`.
- Depends on SKLGT4 hardware counter routing/register semantics.
- Depends on downstream OA/MDAPI consumers understanding:
  - `mdapi_supported_apis`, `mdapi_group`, usage tiers, and `hw_config_guid`.

### Integration role
- This chunk is a **data-driven hardware metric specification** for Intel perf on SKLGT4.
- It supplies both:
  - Human/consumer-visible metric taxonomy.
  - Exact low-level register setup required to expose those metrics.
- `TestOa` appears to be a validation-oriented set for MDAPI/testing paths, while others target subsystem profiling (L3, sampler, raster backend, thread dispatcher, media VME, ring busyness).

### Risks / maintenance concerns
- High duplication across sets increases drift risk (same base counters copied many times).
- Hardware-specific magic values in `NOA`/`OA` blocks are brittle and hard to audit manually.
- Formula correctness is sensitive to counter slot mapping (`A/B/C` index reuse differs by set).
- Availability expressions can silently hide counters if masks/query mode are unexpected.
- Chunk ends mid-`FLEX` block for `TestOa`; full-file context is required to validate structural completeness.

### Study notes
- Compare `L3_1/2/3` to see bank-specific metric targeting changes with mostly shared base counters.
- `RasterizerAndPixelBackend` and `Sampler` sets show how specialized slice/subslice “ready/available” signals are layered on top of common counters.
- `TDL_1` vs `TDL_2` highlight thread-dispatcher observability variants (ready-for-dispatch vs header-ready ports).
- `GpuBusyness` is a concise ring-level utilization set (render/vdbox/vebox/blitter/any-ring).
- `ComputeExtra` and `VMEPipe` demonstrate compute/media-focused reductions and custom FLEX/OA setups.
