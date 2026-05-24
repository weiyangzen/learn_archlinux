## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-cflgt3.xml` (bytes 0–262144)

### Purpose
Defines Intel OA performance metric sets for chipset `CFLGT3` (Coffee Lake GT3). This is declarative metadata for GPU profiling: counters, formulas, API visibility, and register programming blobs.

### Important symbols/configuration
- Top-level `<metrics version="1619078711">` with multiple `<set>` blocks.
- Metric sets visible in this chunk include:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (starts here, truncated in this chunk)
- Each set carries:
  - `hw_config_guid` (stable config ID)
  - `mdapi_supported_apis` (e.g., `VK OGL OCL IO BB`)
  - Many `<counter>` entries with:
    - `symbol_name`, `units`, `semantic_type`, `mdapi_group`, usage tiers
    - stack-machine equations (`READ`, `UADD`, `UMUL`, `FDIV`, `FMAX`, etc.)
    - derived vars like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`
    - conditional availability (`$SubsliceMask`, `$SliceMask`, `$QueryMode`)
- Hardware programming blocks per set:
  - `<register_config type="NOA">`
  - `<register_config type="OA">`
  - `<register_config type="FLEX">`

### Dependencies
- Depends on Intel OA/NOA/FLEX counter infrastructure and CFLGT3 register layouts.
- Depends on Mesa Intel perf expression evaluator for the equation DSL.
- Mapped to MDAPI-style grouping/usage/API metadata for tooling interoperability.

### Integration role
Acts as chipset-specific source-of-truth for perf query definitions; Mesa tooling/runtime uses it to expose counters and to program OA streams correctly for selected metric sets.

### Risks / caveats
- This is a partial chunk; final `HDCAndSF` register block is cut off, so completeness cannot be verified here.
- Small equation/mask mistakes can silently skew metrics (especially ratios/percentages and per-subslice counters).
- Several counters rely on derived denominators (`GpuCoreClocks`, thread counts); zero/near-zero windows can create unstable ratios.
- API support tags differ per counter/set; consumers must filter correctly.

### Study notes
- Start by comparing `RenderBasic` vs `ComputeBasic` to see shared baseline vs workload-specific counters.
- `RenderPipeProfile` emphasizes pipeline bottleneck/stall diagnostics (VF/VS/HS/DS/GS/SF/CL/etc.).
- `MemoryReads`/`MemoryWrites` split GTI and L3 traffic by producer/consumer path.
- `ComputeExtended` and `ComputeL3Cache` add deeper EU instruction-mix and L3 bank/cache behavior detail.
