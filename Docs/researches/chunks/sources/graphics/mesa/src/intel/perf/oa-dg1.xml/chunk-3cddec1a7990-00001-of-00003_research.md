## `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (chunk `00001/00003`)

### Purpose
Defines DG1 GPU OA (observability architecture) metric sets for Intel/Mesa perf collection.  
This chunk includes multiple `<set>` blocks with counters, derived equations, and register programming sequences (`NOA`, `OA`, `FLEX`).

### Important symbols/configuration
- Top-level: `<metrics version="1619078711">`
- Per-set identity fields:
  - `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`
  - `mdapi_supported_apis` (e.g. `VK OGL OCL IO MEDIA`)
  - `hw_config_guid` (unique set ID)
- Counter schema fields used throughout:
  - `symbol_name`, `description`, `data_type`, `units`, `semantic_type`
  - `equation` (RPN-like DSL with `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, etc.)
  - `max_equation`, `availability`, `low_watermark`/`high_watermark`
  - `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`
- Common derived variables referenced:
  - `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`
  - `$EuCoresTotalCount`, `$EuThreadsCount`, `$EuSubslicesTotalCount`
  - `$SliceMask`, `$DualSubsliceMask`

### What this chunk covers (partial inventory)
- Baseline/general sets:
  - `RenderBasic`, `ComputeBasic`
- Pipeline diagnostic sets:
  - `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`
- L3-focused sets:
  - `L3_1` .. `L3_6` (bank input/output availability variants)
- Sampler-focused set:
  - `Sampler_1` (per-dualsubslice sampler input availability)
- Ends mid-definition inside `Sampler_1` `NOA` register list (file is incomplete in this chunk).

### Dependencies
- Mesa Intel perf metric parser/runtime for this XML format.
- DG1 hardware OA/NOA/FLEX register interfaces (addresses/values are hardware-specific).
- MDAPI-compatible tooling/consumers expecting these symbols/groups/usage tiers.
- OA report field mapping (`A/B/C` slots, `GPU_TIME`, `GPU_CLOCK`) supplied by driver/perf infrastructure.

### Integration role
- Acts as declarative source-of-truth for DG1 metric programming and derived counter math.
- Enables tools to select a metric set, program registers, collect raw OA fields, and compute human-readable counters (busy %, bottlenecks, throughput, stalls, per-stage activity).

### Risks / maintenance concerns
- High copy-paste surface: many near-duplicate counters across sets can drift silently.
- Equation correctness risk: index changes (`A/B/C n`) or wrong masks can misreport metrics.
- Availability gating (`$SliceMask`, `$DualSubsliceMask`) is critical; missing/incorrect masks can expose invalid counters.
- Register blobs are large and opaque; hard to review and easy to regress.
- Potential runtime edge cases in derived math (e.g., divide-by-zero if time/clocks are zero) rely on upstream handling.
- Chunk is truncated; full-file validation requires remaining chunks.

### Study notes
- Start by learning equation DSL semantics and OA field spaces (`A`, `B`, `C`, `GPU_TIME`, `GPU_CLOCK`).
- Compare `RenderBasic` vs `ComputeBasic`: largely shared baseline with targeted GTI equation/index differences.
- `RenderPipeProfile` adds stage bottleneck/stall indicators with explicit thresholds (good for pipeline diagnosis).
- `HDCAndSF` and `RasterizerAndPixelBackend` specialize on data-port/raster/backend readiness signals.
- `L3_1..L3_6` split L3 observability by bank groups; treat as complementary slices of cache behavior.
- Verify `hw_config_guid` uniqueness and per-set register-config alignment when editing.
