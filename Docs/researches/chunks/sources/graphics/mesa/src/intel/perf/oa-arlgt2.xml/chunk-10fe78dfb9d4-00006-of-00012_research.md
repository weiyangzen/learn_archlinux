## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (bytes `1310720-1572864`)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** (`Ext104` through `Ext127`, plus tail of a prior set), mapping raw OA/NOA hardware signals into named counters for Intel GPU performance analysis.

### Important symbols and configuration
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter equation DSL patterns:
  - Raw reads: `B n READ`, `C n READ`
  - Derived ratios: `... 100 UMUL $GpuCoreClocks FDIV`
  - Aggregations: `UADD`
- Availability gating:
  - Per Xe core: `$GtSlice{0|1}XeCore{0..7}`
  - Per slice: `$GtSlice0`, `$GtSlice1`
  - L3-node mask gating: `$SliceMask ... << AND`
- Set metadata is consistent and important:
  - `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`
  - Per-set unique `hw_config_guid`
- Each set contains two programming blocks:
  - `<register_config type="NOA">` with many `0x00009888` payload writes (signal mux/programming)
  - `<register_config type="OA">` with OA mux/mask registers (`0xD900+`, `0xD940+`, etc.)

### What this chunk measures (by set families)
- **Ext104–Ext111**: async/task thread exit and threadgroup counters across Xe cores/slices.
- **Ext113–Ext114**: thread dispatch activity (PS and queue0/queue1) per Xe core.
- **Ext116–Ext117**: threadgroup dispatch resource stalls per Xe core.
- **Ext118–Ext123**: AMFS, render cache/L3 node behavior, pixel backend/cache latency.
- **Ext120–Ext121**: pixel post-process input availability per Xe core.
- **Ext124–Ext125**: geometry/vertex/clipper/PS pipeline readiness and counts by slice.
- **Ext126–Ext127**: stripsfan/rasterizer/clipper transaction and cull metrics by slice.
- Tail from prior set includes sampler texture cache access/miss counters by Xe core.

### Dependencies and integration role
- Depends on Mesa Intel perf metric tooling that parses XML sets, equations, availability expressions, and register blobs.
- Integrates with OA query selection/runtime programming: chosen `ExtNNN` set drives hardware mux config and output decoding.
- MDAPI-facing metadata (`mdapi_group`, usage flags, unit types) suggests downstream tooling compatibility expectations.

### Risks / review focus
- High copy-paste risk across mirrored slice/core sets (index swaps in `B/C` lanes and availability masks can silently miswire counters).
- `hw_config_guid` uniqueness is critical; collisions would break set identity.
- Equation denominator safety: frequency/utilization counters divide by `$GpuTime` or `$GpuCoreClocks`; zero-window handling must be verified in consumer code.
- OA/NOA register tables are opaque bitfields; small errors can invalidate an entire set.
- Chunk ends mid-`Ext127`, so full set completeness must be checked against adjacent chunks.

### Study notes
- Validate mirrored sets in pairs (`slice0` vs `slice1`) to catch lane/index inversion.
- Cross-check `availability` predicates against counter names (`XecoreN`, `SliceN`, `L3nodeN`).
- When debugging bad metrics, start with OA register masks (`0xD940+`) and then NOA mux writes (`0x09888`) for the affected `ExtNNN`.
