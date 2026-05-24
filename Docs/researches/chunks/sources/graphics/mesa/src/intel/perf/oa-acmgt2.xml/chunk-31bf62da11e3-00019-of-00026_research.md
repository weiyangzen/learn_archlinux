## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00019-of-00026)

### Purpose
This chunk defines a large block of **ACMGT2 OA metric sets** focused on ray tracing, mainly `RayTracing50` through `RayTracing71` (with partial boundaries at both start and end).  
Each `<set>` packages:
- common GPU timing/frequency counters
- 4 XeCore-local ray tracing counters
- matching `NOA` and `OA` register programming sequences

### Important symbols/configuration
- Set identity fields: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ACMGT2"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Common counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks * 1e9 / GpuTime`)
- Ray tracing counter families in this chunk:
  - `RT_TRAVERSAL_OUTPUT_RAY_COUNT_*` (RayTracing50–52)
  - `RT_ANY_HIT_THREAD_RAY_DISPATCH_*` (53–56)
  - `RT_CALLABLE_THREAD_RAY_DISPATCH_*` (57–60)
  - `RT_CLOSEST_HIT_THREAD_RAY_DISPATCH_*` (61–64)
  - `RT_INTERSECTION_THREAD_RAY_DISPATCH_*` (65–68)
  - `RT_MISS_THREAD_RAY_DISPATCH_*` (69–71 partial)
- Per-counter equations mostly follow: `B n READ B n+1 READ UADD`.
- Topology gating uses availability symbols like `$GtSlice{2..5}XeCore{0..3}`.
- Register programming:
  - `NOA` stream heavily uses `0x00009884`/`0x00009888` with long mux/control payloads.
  - `OA` register blocks use stable addresses around `0xD900..0xD97C`; mux masks differ by metric family (e.g., shift from `0x...0A/22/82...` to `0x...1A/62/182...` in later sets).

### Dependencies
- Consumed by Mesa Intel perf/OA metric generation and runtime selection logic.
- Depends on shared variable/symbol definitions elsewhere in the XML corpus (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*XeCore*`).
- Depends on ACMGT2 hardware OA/NOA register semantics and MDAPI-compatible metadata consumers.

### Integration role
This is a **data-driven metrics catalog** for Intel ACMGT2 ray tracing observability.  
It maps low-level OA/NOA programming to named, tool-visible counters so profiling tools can select a set and read per-XeCore RT pipeline activity.

### Risks
- Very high duplication: easy to introduce copy/paste drift between adjacent sets (counter names vs equations vs availability vs register payloads).
- Magic register values are opaque; incorrect bitfields can silently produce wrong metrics.
- Strong coupling to exact slice/XeCore topology; wrong availability conditions may expose invalid counters or hide valid ones.
- Partial chunk boundaries mean full cross-set consistency cannot be proven from this excerpt alone.

### Study notes
- Treat each `RayTracingNN` as a templated variant: same scaffold, different RT signal selection.
- To validate correctness, compare adjacent families (e.g., 57→61→65→69) for intentional-only diffs in `NOA` payload and OA mux values.
- Build a small diff/script workflow for:
  - counter name/equation alignment
  - availability symbol progression across slices
  - `hw_config_guid` uniqueness
  - register block deltas only where expected.
