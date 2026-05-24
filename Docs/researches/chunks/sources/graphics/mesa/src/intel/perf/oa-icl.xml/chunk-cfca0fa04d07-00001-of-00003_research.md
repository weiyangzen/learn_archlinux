## `sources/graphics/mesa/src/intel/perf/oa-icl.xml` (CHUNK `chunk-cfca0fa04d07-00001-of-00003`)

- **Purpose**
  - XML metric catalog for Intel **ICL (Ice Lake)** OA/NOA performance monitoring.
  - Defines multiple metric sets (render/compute/pipeline/L3-focused) with derived counters, hardware programming blobs, and MDAPI-facing metadata.

- **Important symbols/configuration**
  - Top-level: `<metrics version="1619078711">`.
  - Per-set identity keys: `name`, `chipset="ICL"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
  - Counter schema repeats across sets: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, `low_watermark/high_watermark`.
  - Equation DSL tokens in this chunk: `READ`, `UADD`, `USUB/FSUB`, `UMUL/FMUL`, `UDIV/FDIV`, constants, and variable refs like `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`.
  - Hardware programming blocks per set:
    - `register_config type="NOA"`: long mux/program sequences (`0x9888` stream etc.).
    - `register_config type="OA"`: OA control/select registers (`0x2710`..`0x27xx` range).
    - `register_config type="FLEX"`: FLEX EU/L3 selector registers (`0xE458` etc.).
  - Metric sets seen in this chunk: `RenderBasic`, `ComputeBasic`, `ComputeExtended`, `ComputeL3Cache`, `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`, `L3_1`, and start of `L3_2`.

- **Dependencies**
  - Depends on Intel OA hardware counter semantics and ICL register layouts.
  - Consumed by Mesa Intel perf metric loader/codegen path (from `src/intel/perf`) and MDAPI-style tooling.
  - Relies on runtime constants/macros (`$GpuTimestampFrequency`, EU/slice/subslice counts/masks) provided by the surrounding perf framework.

- **Integration role**
  - Bridges raw OA/NOA counter streams to user-facing metrics (utilization, throughput, bottlenecks, stage stalls).
  - Enables per-workload profiling views (basic overview, compute extended, L3 cache analysis, 3D pipe profiling, rasterizer/pixel backend).

- **Risks and caveats**
  - Formula correctness is fragile; small equation/register mistakes can silently skew metrics.
  - `FDIV/UDIV` ratios can be unstable if denominators are zero/near-zero (depends on runtime guard behavior outside this XML).
  - Availability-gated counters (`$SubsliceMask`, `$SliceMask`) can disappear on different SKUs; tools must handle missing counters.
  - Symbol reuse across sets (same counter names/symbols) requires set-scoped handling to avoid collisions.
  - This is a **partial chunk**; final validation needs later chunks to confirm completeness and cross-set consistency.

- **Study notes for next chunks**
  - Verify GUID uniqueness and set naming consistency across full file.
  - Check whether OA/FLEX configs differ intentionally between similar sets (e.g., `RenderBasic` vs `HDCAndSF` variants).
  - Audit ratio counters and watermark thresholds for intended diagnostic meaning.
  - Confirm parser/codegen expectations for repeated counter symbols and mid-file truncation handling.
