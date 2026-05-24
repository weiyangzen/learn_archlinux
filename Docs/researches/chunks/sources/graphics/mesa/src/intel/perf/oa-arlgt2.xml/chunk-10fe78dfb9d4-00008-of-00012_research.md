## Chunk `chunk-10fe78dfb9d4-00008-of-00012` — `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml`

### Purpose
This chunk defines a large block of ARLGT2 OA metric sets (`Ext164` through partial `Ext185`) for Intel GPU performance telemetry, mainly for ray-tracing and XVE pipeline diagnostics. It encodes both counter formulas and the low-level NOA/OA register programming needed to expose those counters.

### Important symbols and configuration
- Repeated baseline counters in every set:
  - `GpuTime` (`GPU_TIME` + `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks / GpuTime`)
- Set metadata pattern:
  - `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Counter equation style:
  - Raw mux reads from `B n READ` / `C n READ`.
  - Aggregations via `UADD`.
  - Percent metrics via `... 100 UMUL $GpuCoreClocks FDIV`.
- Availability gating:
  - Per-XeCore guards like `$GtSlice0XeCore0` … `$GtSlice1XeCore3`.
  - Slice mask gating appears for L3 node counters (`$SliceMask ... AND`).
- Register programming structure:
  - `register_config type="NOA"` heavily writes `0x00009888` with selector/state via `0x00009884`.
  - `register_config type="OA"` programs OA mux/filter addresses (`0xD900+`, `0xD940+` masks).

### Metric families seen in this chunk
- `Ext164–Ext168`: RT dispatch counters (Any Hit, Intersection, Callable) split across slice0/slice1 XeCores.
- `Ext169–Ext170`: RT traversal output ray count (slice0/slice1 variants).
- `Ext171–Ext172`: RT quad-test, transform counts, request-collision, message-stall percentages.
- `Ext173–Ext180`: Per-core XVE stall reason breakdown (`ALUWR`, `BARRIER`, `INSTFETCH`, `OTHER`, `SBID`, `SHARED_FUNCTION_ACCESS_HOLD`, `CONTROL`, `SENDWR`) for XeCore0..7.
- `Ext181–Ext182`: `XVE_INST_ISSUED_ALL` aggregations for subsets of XeCores.
- `Ext183–Ext184`: `XVE_STALL_PIPESTALL`, `XVE_INST_ISSUED_ALL`, plus render cache alloc counters for `L3NODE0/1`.
- `Ext185`: only beginning is visible (chunk ends mid-definition).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA infrastructure that parses XML sets, programs OA/NOA registers, and evaluates equations.
- Designed for MDAPI-compatible tooling and driver-side OA stream collection.
- Integrates as chipset-specific metric catalog entries; each `ExtNNN` is a selectable query profile with a fixed hardware register recipe.

### Risks and correctness concerns
- High copy/paste density across near-identical sets increases risk of per-core miswiring (wrong `B/C` index, wrong availability, wrong mux literal).
- NOA/OA register literals are hardware-fragile; small bitmask differences can silently produce wrong metrics.
- Percent metrics normalized by `$GpuCoreClocks` are sensitive when clock deltas are very low (short/idle captures can amplify noise).
- Chunk is partial (starts/ends mid-set), so cross-set consistency must be verified in adjacent chunks.

### Study notes
- Read these sets as paired templates: slice0 (`XeCore0-3`) and slice1 (`XeCore4-7`) with mirrored equations and shifted mux programming.
- For validation, trace one metric end-to-end:
  - counter equation slot (`B/C index`) -> NOA `0x9888` programming lines -> OA mask block.
- Pay attention to `OA` mask differences between RT-focused sets and XVE-focused sets; those indicate different multiplexing layouts.
