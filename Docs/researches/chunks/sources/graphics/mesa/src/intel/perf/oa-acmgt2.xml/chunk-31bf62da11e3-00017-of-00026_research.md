## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00017-of-00026`)

### Purpose
This chunk defines many ACMGT2 Ray Tracing OA metric sets (`RayTracing3` through `RayTracing23`, partial), mapping hardware OA/NOA signals into named counters for driver/perf tooling.

### Important symbols and configuration
- Repeated set metadata:
  - `chipset="ACMGT2"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
  - `symbol_name`/`underscore_name` per set for stable API naming.
- Common GPU baseline counters in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - Equations rely on `GPU_TIME`, `GPU_CLOCK`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
- Ray tracing counter families:
  - `RayTracing3`–`RayTracing16`: load/store and traversal pipeline counters (e.g., `RT_LOAD_STORE_CACHE_*`, `RT_MESSAGE_STALL_COUNT`, `RT_TRANSFORM_RAY_COUNT`) keyed per XeCore index via `availability` like `$GtSlice3XeCore1`.
  - `RayTracing17` onward: switches to BVH traversal counters (`RT_INSTANCE_NODE_RAY_COUNT`, `RT_INTERNAL_NODE_RAY_COUNT`, `RT_TRAVERSAL_STEP_RAY_COUNT`), again per XeCore.
- Hardware programming blocks:
  - `register_config type="NOA"`: long register write sequences (`0x9884/0x9888`, plus `0x0D04`) selecting mux routes.
  - `register_config type="OA"`: OA counter select/mask programming (`0xD900`..`0xD97C`, plus `0x2B2C`, `0xDC40`, `0xDD40`).
  - OA config pattern changes for later sets (`RayTracing17+`) vs earlier sets, matching different metric families.

### Dependencies
- Depends on Intel OA/NOA hardware register interface and exact register semantics.
- Depends on the metrics equation evaluator (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`) and symbolic variables (`$GpuCoreClocks`, availability macros).
- Depends on MDAPI-facing metadata fields (`mdapi_group`, usage flags, hw unit type) for external profiling integration.

### Integration role
- Serves as declarative source for generated/runtime metric definitions in Mesa Intel perf stack.
- Provides per-XeCore metric multiplexing sets so tooling can sample RT behavior slice/core-specifically on ACMGT2.

### Risks and correctness concerns
- High copy/paste density across sets increases drift risk (wrong XeCore suffix, `availability`, or `hw_config_guid` mismatch).
- Register sequence mistakes are hard to detect and can silently produce invalid counters.
- Semantic mismatch risk: some descriptions mention percentages while `data_type`/units are `uint64 events` in nearby counters.
- Truncated chunk ends mid-definition (`RayTracing23`), so full set completeness cannot be verified here.

### Study notes
- Treat sets as templated families: same equations, different routing (`availability` + NOA values).
- Compare two major families:
  - Family A: load/store and message-stall RT metrics (`RayTracing3`–`16`).
  - Family B: BVH node/traversal-step metrics (`RayTracing17`+).
- When reviewing future chunks, verify transitions in:
  - `availability` macro progression by slice/core.
  - NOA routing words (`0x..8503E0`-style sequences).
  - OA selector masks (`0xD940`..`0xD97C`) per metric family.
