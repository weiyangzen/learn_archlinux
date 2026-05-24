## CHUNK `chunk-31bf62da11e3-00020-of-00026` — `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml`

### Purpose
This chunk defines **ACMGT2 OA metric sets** for two domains:
- **RayTracing** (`RayTracing72`–`RayTracing78`)
- **Sampler** (`Sampler1`–`Sampler11`, ending mid-`Sampler11` in this chunk)

Each `<set>` packages counters + low-level register programming (`NOA`/`OA`) used to collect hardware performance data.

### Important Symbols / Configuration
- Common baseline counters repeated in most sets:
  - `GpuTime` (`GPU_TIME ... UDIV $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Per-XECORE counters are split by hardware topology using `availability` guards like:
  - `$GtSlice2XeCore0` … `$GtSlice5XeCore3`
- Equation language uses register bank tokens (`B`, `C`) with ops like `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`.
- Register programming pattern:
  - Heavy `NOA` sequences via `0x00009884`/`0x00009888` (mux/select programming)
  - `OA` blocks at `0x0000D900+` set report format/filtering.
- Each set has identity metadata:
  - `symbol_name`, `underscore_name`, `hw_config_guid`
  - `mdapi_supported_apis="VK OGL OCL IO"`

### What This Chunk Covers Functionally
- **RayTracing sets** include metrics like:
  - miss thread dispatch
  - BVH cache miss
  - input-available percentages
- **Sampler sets** include metrics like:
  - output ready
  - busy
  - memory latency stall
  - input available
  - texture cache access

### Dependencies / Integration Role
- Depends on Intel OA/NOA hardware interface and Mesa’s Intel perf metric ingestion path.
- Metric equations and register configs must align with:
  - OA report layout expected by Mesa tooling/runtime
  - MDAPI naming/grouping conventions (`mdapi_group`, usage flags, hw unit type)
- These sets are integrated as declarative data consumed by profiling/perf query infrastructure rather than executable code.

### Risks
- **High copy/paste risk**: many near-identical sets differ by small constants, slice guards, and bank indices.
- **Topology mismatch risk**: wrong `availability` guard can attribute counters to the wrong XeCore.
- **Equation/register drift risk**: if NOA mux programming and equation bank references diverge, counters become misleading.
- **Partial-chunk risk**: this view ends mid-`Sampler11`, so final completeness/consistency cannot be confirmed here.

### Study Notes
- Read these sets as a matrix: `{metric theme} × {slice/XeCore range}`.
- Validate counters in three linked layers:
  1. `availability` topology mask
  2. equation bank/index mapping (`B`/`C`)
  3. NOA/OA register config for that set
- For maintenance, diff sibling sets (e.g., `Sampler5` vs `Sampler10`) to isolate intentional deltas from mechanical duplication.
