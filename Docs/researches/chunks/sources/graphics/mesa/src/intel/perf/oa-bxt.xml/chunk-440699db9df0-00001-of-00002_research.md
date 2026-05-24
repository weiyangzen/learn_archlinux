## `sources/graphics/mesa/src/intel/perf/oa-bxt.xml` (chunk 1/2)

- **Purpose**: Defines Intel BXT OA (Observability Architecture) metric sets used by Mesa/Intel perf infrastructure. Each `<set>` packages counters, equations, API visibility, and low-level register programming needed to collect/derive GPU performance metrics.

- **Important symbols/configuration**:
- Top-level metadata: `metrics version="1619078710"`, per-set `chipset="BXT"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Major sets present in this chunk: `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`, `MemoryReads`, `MemoryWrites`, `ComputeExtended`, `ComputeL3Cache`, and start of `HDCAndSF` (truncated).
- Counter schema is consistent: `name`, `symbol_name`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, watermarks.
- Equation DSL is stack/RPN-like (`READ`, `UMUL`, `UADD`, `USUB`, `FDIV`, `FMAX`, etc.) and references runtime/hardware variables like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SubsliceMask`.
- Register programming blocks per set: `register_config type="NOA"`, `OA`, `FLEX`; some include platform gating (`availability="$SkuRevisionId 0x03 UGTE"`).

- **Dependencies**:
- Depends on Mesa Intel perf metric parser/evaluator for this XML format and equation operators.
- Depends on BXT hardware OA/NOA/FLEX register semantics and counter slot mappings (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`).
- Depends on MDAPI/driver consumers that map `hw_config_guid`, usage tiers, and API filters.

- **Integration role**:
- Acts as declarative source-of-truth for exposing prebuilt profiling presets (basic render/compute, pipeline bottlenecks, memory read/write distribution, L3-focused sets).
- Bridges raw hardware counters to user-facing metrics used by profiling tools and driver telemetry paths.

- **Risks / caveats**:
- High duplication across sets increases drift risk (same metric names/equations repeated with slight API or register differences).
- Equation correctness and unit consistency are fragile; small register/equation mistakes can silently skew derived metrics.
- `availability` masks (`$SubsliceMask`, `$SliceMask`, stepping checks) can cause missing/invalid counters if topology assumptions are wrong.
- Some ratios/divisions may need runtime guards for zero denominators (handling is parser/runtime-dependent, not visible here).
- Chunk is partial and ends mid-`HDCAndSF` NOA register list; full validation requires chunk 2.

- **Study notes**:
- Start by mapping common baseline counters reused in all sets (`GpuTime`, `GpuCoreClocks`, `GpuBusy`, thread dispatch counters).
- Then compare “specialized” sets (`RenderPipeProfile`, `MemoryReads/Writes`, `ComputeL3Cache`) to see what extra counters/register muxing they add.
- Build a quick operator cheat sheet for the equation DSL and verify dimensional analysis (cycles, ns, bytes, percent) when reviewing or editing.
