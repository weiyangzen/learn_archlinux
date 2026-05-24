## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00013-of-00026)

### Purpose
- This chunk defines a large run of ACMGT2 OA metric `set` blocks for `L1Cache110` through `L1Cache135` (with the final set truncated in this chunk).
- It maps high-level L1 cache counters to low-level OA/NOA register programming sequences and counter equations.

### Important symbols and configuration
- Repeated set metadata: `name`, `chipset="ACMGT2"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis="VK OGL OCL IO"`, `hw_config_guid`.
- Common baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Per-set L1 metrics vary by region:
  - Earlier part: atomic/fence message-count counters per XE core (`XVE_LOAD_STORE_CACHE_*`), using `B 0..7 READ` sums.
  - Later part: byte-throughput counters per bank/core (`LOAD_STORE_CACHE_BYTE_READ_BANK*`, `SLM_BYTE_READ_BANK*`), using weighted bitfield-style equations with `UMUL` weights `2..64`.
- Availability gating is explicit per topology symbol (examples: `$GtSlice3XeCore1`, `$GtSlice5XeCore3`, `$GtSlice2XeCore0`).

### Register programming patterns
- NOA programming repeatedly uses:
  - Selector/control writes to `0x00009884`
  - Payload streams to `0x00009888`
  - Setup write at `0x00000D04 = 0x00000200`
- OA config blocks repeatedly program addresses around `0x0000D900..0x0000D97C` (plus `0xDC40`, `0xDD40`, `0x2B2C`).
- There are distinct template families:
  - One family with OA masks like `0xF0800000` and mux values like `0x0060001C`.
  - Another family (from `L1Cache121+`) with `0xD914 = 0x70800000` and tighter mux masks (`0x0000001A`, `0x00000032`, etc.).

### Dependencies and integration role
- Depends on Mesa’s Intel perf metric parser/codegen path that interprets:
  - Counter equations (`READ`, `UADD`, `UMUL`, `UDIV`)
  - Availability expressions (`$GtSlice*XeCore*`)
  - `register_config` blocks (`NOA` and `OA`) for runtime programming.
- These sets are likely selected by tooling/runtime metric query paths (MDAPI-style groupings and GUIDs indicate external metric-set identity contracts).

### Risks in this chunk
- High copy/paste sensitivity: tiny value changes (`AAAA`/`5555`, `FEFF`, lane/core selectors) can silently map counters to wrong signals.
- Cross-set drift risk: many sets differ by only nibble-level address/value deltas; manual edits are error-prone.
- Partial-chunk visibility risk: start and end are cut, so full set boundaries/consistency checks need neighboring chunks.

### Study notes
- Compare sets in groups to isolate the parameterized dimensions:
  - XE core index progression (`110..120` etc.)
  - Counter type transition (message count -> byte read/SLM read)
  - OA template switch around `L1Cache121`.
- For validation, track three layers together per set:
  - `availability` symbol
  - equation operand bank (`B` vs `C`)
  - NOA selector writes (`0x9884/0x9888` sequences).
