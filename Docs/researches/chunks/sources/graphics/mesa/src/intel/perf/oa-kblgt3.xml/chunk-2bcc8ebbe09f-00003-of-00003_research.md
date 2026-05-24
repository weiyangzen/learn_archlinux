## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-kblgt3.xml` (chunk `...00003-of-00003`)

### Purpose
This tail chunk defines OA metric-set content for Intel KBLGT3, including:
- End of a prior set (with `NOA` + `OA` register programming and a stencil-cache-related percentage metric).
- Full `AsyncCompute` metric set, focused on GPU time/clock normalization, shader thread dispatch counts, and EU/FPU utilization/stall/occupancy percentages.

### Important symbols and configuration
- Metric-set identity:
  - `set name="AsyncCompute"`, `chipset="KBLGT3"`, `symbol_name="AsyncCompute"`, `underscore_name="async_compute"`.
  - `hw_config_guid="8d6d28f5-f699-4eec-89f7-216956bf2ed5"`.
  - `mdapi_supported_apis="VK OGL OGL4 OCL MEDIA IO BB"`.
- Core counters and formulas:
  - Time/clock baselines: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Shader dispatch event counters from A-buffer indices: VS/HS/DS/GS/PS/CS threads (`A 1..6` with stage-specific mapping).
  - EU pipeline activity:
    - Global FPU pipes: `Fpu0Active`, `Fpu1Active`.
    - Stage-specific FPU activity: `VsFpu*`, `PsFpu*`, `CsFpu*`.
  - EU state: `EuThreadOccupancy`, `EuActive`, `EuStall`.
- Normalization variables used across equations:
  - `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
  - `$EuCoresTotalCount`, `$EuThreadsCount`.
- Register programming in this chunk:
  - Prior set includes heavy `NOA` programming (`0x00009888` sequence) plus OA mux registers (`0x00002710`..`0x0000277C`).
  - `AsyncCompute` defines its own `OA` block (`0x00002710/14/20/24/40`) and `FLEX` block (`0x0000E458`..`0x0000E65C`).

### Dependencies
- Depends on the Intel OA metric expression engine (stack/RPN ops like `READ`, `UMUL`, `UDIV`, `FDIV`, `FMUL`, `FADD`).
- Depends on hardware counter stream groups (`A`, `B`, `GPU_TIME`, `GPU_CLOCK`) and platform constants injected by driver/runtime (`$...` symbols).
- MDAPI metadata fields (`mdapi_group`, usage tiers/flags, API tags) indicate downstream consumption by profiling tooling.

### Integration role
- This is declarative perf configuration data consumed by Mesa Intel perf infrastructure to:
  - Program OA/NOA/FLEX registers for a metric set.
  - Expose normalized, tool-facing counters for async/compute-heavy analysis on KBLGT3.
- `mdapi_*` annotations align these counters with external profiling ecosystems and UI grouping.

### Risks / caveats
- Counter correctness is tightly coupled to exact register values and A-buffer slot mapping; any mismatch silently corrupts derived metrics.
- Percentage metrics rely on denominator health (`$GpuCoreClocks`, EU counts); zero/invalid values can produce unstable outputs if not guarded upstream.
- Stage-specific interpretations (VS/PS/CS FPU activity) assume correct hardware attribution in the configured mux.
- Chunk is partial-file context; set boundaries and preceding/following metric relationships outside this segment are not visible.

### Study notes
- Verify A-index mapping (`A 1..17`) against generated C headers or Intel perf docs for KBLGT3.
- Trace how `hw_config_guid` is referenced by userspace tooling to ensure set selection path is understood.
- Compare `AsyncCompute` OA/FLEX programming with other KBLGT3 sets to identify reuse vs specialization.
- Review upstream handling of divide-by-zero/invalid timestamps in metric evaluator for robustness.
