### File: [sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-sklgt4.xml) (chunk `524288-543554`, partial)

- **Purpose**
  - Defines SKL GT4 OA metric-set metadata, counter formulas, and hardware register programming for Intel GPU performance collection.
  - This chunk contains the end of one prior set, full `Metric set PMA Stall`, and the beginning/most of `AsyncCompute`.

- **Important symbols and configuration**
  - Metric sets:
    - `PMA_Stall` (`underscore_name="pma__stall"`, GUID `befe9fd6-474e-4a3d-b98e-cd793715cf91`)
    - `AsyncCompute` (`underscore_name="async_compute"`, GUID `796044f3-8f9d-4439-ab2c-aca5b046a1ef`)
  - Common base counters:
    - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency` (used as normalization denominators).
  - PMA-specific metric:
    - `StcPMAStall` uses `B 0` and `B 1` reads, averaged and normalized by `GpuCoreClocks`; gated by `availability="$SliceMask 1 AND"`.
  - AsyncCompute metrics emphasize:
    - GPU busy (`GpuBusy`), stage thread dispatch counts (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`).
    - EU pipeline activity split by FPU pipe and shader domain (`Fpu0/Fpu1` plus VS/PS/CS variants).
    - Occupancy and health (`EuThreadOccupancy`, `EuActive`, `EuStall`).
  - Register programming:
    - `PMA_Stall` includes `NOA` mux stream (`0x9888` sequence), `OA` config (`0x2710`..`0x277C`).
    - `AsyncCompute` includes `OA` baseline plus `FLEX` config at `0xE458/0xE558/.../0xE65C`.

- **Dependencies**
  - Depends on Mesa Intel perf metric parser/evaluator for reverse-polish-style `equation` strings (`READ`, `UMUL`, `FDIV`, etc.).
  - Relies on runtime/hardware constants such as `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$SliceMask`.
  - Tied to SKL GT4 OA/NOA/FLEX register semantics and MDAPI grouping/usage metadata.

- **Integration role**
  - Acts as declarative input for exposing selectable metric sets in profiling tooling (VK/OGL/OCL/media paths).
  - Bridges raw OA report slots (`A n`, `B n`, `GPU_TIME`, `GPU_CLOCK`) to human-meaningful utilization/stall percentages and thread activity counters.

- **Risks**
  - Formula sensitivity: denominator misuse (`GpuCoreClocks`, EU counts) can produce misleading percentages.
  - Hardware coupling: register sequences are chipset-specific; reuse outside SKLGT4 can break or mis-measure.
  - Partial-view caveat: this chunk ends inside `AsyncCompute`; full set/register closure should be verified in adjacent chunks.
  - Availability gating (`$SliceMask`) means some counters may silently disappear on different slice configurations.

- **Study notes**
  - Track mapping from `A/B` report indices to muxed signals; this is the key to validating each equation.
  - Compare `EuActive + EuStall` behavior against busy/idle expectations to detect overcounting or normalization drift.
  - For PMA analysis, inspect how stencil-cache overlap stalls correlate with fragment activity (`PsThreads`, PS FPU metrics) across workloads.
