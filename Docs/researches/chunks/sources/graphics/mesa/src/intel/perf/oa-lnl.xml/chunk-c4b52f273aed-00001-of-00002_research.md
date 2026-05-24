## `sources/graphics/mesa/src/intel/perf/oa-lnl.xml` (chunk `00001/00002`)

### Purpose
- Hardware metrics definition for Intel `LNL` OA performance queries.
- Declares multiple metric sets (`RenderBasic`, `ComputeBasic`, `DepthProfile`, `DeviceCacheProfile`, `MemoryProfile`, `RenderPipeProfile`, partial `RTProfile`) with counters, equations, and register programming blocks.
- Bridges raw OA/PEC counter streams into named, typed, API-facing metrics (including MDAPI metadata).

### Important symbols and configuration
- Root metadata: `metrics version="1725302004"`, per-set `hw_config_guid`, `oa_format="576B_PEC64LL"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter schema fields used consistently: `symbol_name`, `data_type`, `units`, `semantic_type`, `equation`, `mdapi_group`, `mdapi_usage_flags`.
- Equation DSL primitives seen: `READ`, `PEC <idx>`, `GPU_TIME`, `GPU_CLOCK`, `UMUL`, `UDIV`, `FDIV`; runtime vars like `$GpuTime`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SliceTotalCount`, `$XeCoreTotalCount`, `$VectorEngineTotalCount`.
- Register programming blocks:
  - `register_config type="OA"`: large address/value maps (notably `0x13000+` mux/select and repeated `0x133xx/0x135xx/0x137xx` banks).
  - `register_config type="FLEX"` present in some sets (e.g., `RenderBasic`, `ComputeBasic`).

### Dependencies
- Depends on LNL OA hardware register layout and PEC event index meanings.
- Depends on metric-evaluation runtime that understands this equation language and system variables.
- MDAPI-related fields indicate coupling to Intel metrics/telemetry consumers expecting those groups/flags/units.

### Integration role
- Acts as declarative source for perf query set generation in Mesa Intel perf stack.
- Provides domain-focused presets:
  - `RenderBasic`/`ComputeBasic`: broad overview counters.
  - `DepthProfile`, `DeviceCacheProfile`, `MemoryProfile`, `RenderPipeProfile`: subsystem-deep diagnostics.
  - `RTProfile` (partial in this chunk): ray-tracing pipeline observability.

### Risks
- High maintenance risk: raw numeric PEC IDs and register values are brittle across hardware revisions/steppings.
- Consistency risk: same metric names across sets but with different PEC mappings can cause misreads if wrong set is selected.
- Derived-metric correctness risk: throughput/percent equations rely on timing and normalization variables being valid/non-zero.
- Chunk is truncated mid-`RTProfile` OA register list, so full set completeness/closure cannot be verified from this half alone.

### Study notes
- Compare same symbol across sets to understand workload-specific remapping (e.g., cache/memory counters differ by profile).
- Treat OA register tables as generated data; verify generation source/tooling in adjacent Mesa perf files before manual edits.
- In chunk 2, confirm:
  - remaining `RTProfile` counters/registers,
  - any additional sets,
  - file termination and XML integrity.
