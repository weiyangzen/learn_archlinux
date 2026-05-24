### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-icl.xml` (chunk `...00003-of-00003`)

**Purpose**
- Defines Intel ICL OA metric sets and counter formulas for GPU performance telemetry.
- This chunk contains the end of one large render/dispatcher-oriented set, then full/partial definitions for `Gpu Rings Busyness`, `TestOa`, and `AsyncCompute`.

**Important symbols and configuration**
- Metric-set identifiers:
  - `symbol_name="GpuBusyness"` (`set name="Gpu Rings Busyness"`, GUID `40dc79f2-88c8-47c6-8f86-f509e39fbe5d`)
  - `symbol_name="TestOa"` (GUID `e617cfd5-6cc5-4143-8994-cd36cebb921f`)
  - `symbol_name="AsyncCompute"` (GUID `eca4858e-27a4-4bcf-a57f-2616e2f08950`)
- Counter equation model:
  - RPN-style equations (`READ`, `UMUL`, `UDIV`, `FDIV`, `FMUL`) using OA slots like `A 0`, `B 7`, `C 4`.
  - Derived counters depend on shared variables such as `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`.
- Metric domains represented:
  - Fragment/raster/output/sampler/L3 activity (tail of previous set).
  - Per-ring busyness (`RenderBusy`, `Vdbox0Busy`, `Vdbox1Busy`, `VeboxBusy`, `BlitterBusy`, `PoshEngineBusy`, `AnyRingBusy`).
  - Validation-style counters in `TestOa` (`TestCounter0..8`).
  - Async graphics/compute activity (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`, FPU0/1 activity, `EuActive`, `EuStall`, `EuThreadOccupancy`).
- Hardware programming blocks:
  - Extensive `register_config type="NOA"` sequences (mux programming).
  - `register_config type="OA"` (OA unit control/select registers).
  - `register_config type="FLEX"` (flex EU counter routing/programming).
- Availability gating appears earlier in chunk via `availability="$SubsliceMask ... AND"` for subslice-specific dispatcher counters.

**Dependencies**
- Depends on Intel OA hardware counter layout for ICL (A/B/C counter banks and register addresses).
- Depends on Mesa Intel perf equation interpreter and variable resolver (for `$...` symbols and arithmetic ops).
- Depends on MDAPI metadata consumers (`mdapi_group`, usage tiers, supported API tags).

**Integration role**
- Acts as a declarative source consumed by Mesa Intel perf tooling/drivers to expose named metrics to profilers.
- `hw_config_guid` values likely provide stable external identity for metric-set selection/caching across tooling.
- `mdapi_usage_flags` and grouping fields organize UI/API presentation tiers (overview/system/frame/batch/draw).

**Risks / correctness concerns**
- High fragility: any wrong NOA/OA/FLEX register value can silently produce invalid metrics.
- Equation-slot coupling risk: remapping A/B/C slot programming without updating equations breaks derived values.
- Mixed counter types (`uint64` vs `float`) and normalization math can create mis-scaling if base clocks/time are inconsistent.
- `TestOa` appears intentionally synthetic; accidental exposure as production guidance could mislead analysis.

**Study notes**
- Treat this XML as a hardware-contract layer: equations + mux programming must be read together.
- For verification, prioritize cross-checking:
  - OA register programming vs equation slot usage,
  - derived percentage counters vs expected bounds (`max_equation="100"`),
  - set GUID stability and naming compatibility with downstream tooling.
- The chunk is incomplete for full-file structure, but clearly represents the file’s final metric-set region and closing `</metrics>`.
