## File: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00014-of-00026`)

### Purpose
This chunk defines many ACMGT2 OA metric `set`s for cache profiling, mainly:
- `L1Cache136` through `L1Cache156` (plus tail/head of neighboring sets)
- start of `L3Cache1` and `L3Cache2`

It maps human-readable counters to low-level OA/NOA register programming and equation expressions.

### Important symbols/configuration
- Repeated baseline counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- L1-focused counters:
  - `LOAD_STORE_CACHE_BYTE_{READ|WRITE}_BANK{0..3}_XECORE{n}`
  - `SLM_BYTE_{READ|WRITE}_BANK{0..3}_XECORE{n}`
  - `LOAD_STORE_CACHE_NUMBER_OF_BANK_ACCESS_COUNT_XECORE{n}`
- L3-focused counters (start of section):
  - `L3_INPUT_AVAILABLE_L3BANK{0..15}`
  - `L3_OUTPUT_READY_L3BANK{0..15}`
- Key metadata fields:
  - `hw_config_guid` (unique per set)
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - `mdapi_group` (`GPU`, `L1Cache`, `L3Cache`)
  - `mdapi_usage_flags` (`Frame Batch Draw`, etc.)
- Equation DSL pattern:
  - Postfix-like ops (`READ`, `UMUL`, `UADD`, `FDIV`) using OA slots (`B`, `C`) and variables (`$GpuTime`, `$GpuCoreClocks`, `$GpuTimestampFrequency`).
- Availability gating:
  - Per-core/slice guards like `$GtSlice2XeCore3`, `$GtSlice3XeCore0`, and bitmask checks via `$SliceMask ... << AND`.
- Register programming blocks:
  - `register_config type="NOA"`: long mux/programming sequences.
  - `register_config type="OA"`: OA control registers (`0xD900+`, `0xDC40`, `0xDD40`, etc.).

### Dependencies
- Depends on Intel OA/NOA hardware counter routing semantics and register addresses.
- Depends on Mesa Intel perf metric loader/parser for this XML equation/config format.
- MDAPI-related fields imply downstream tooling compatibility expectations.

### Integration role
- Acts as declarative metric source for Intel ACMGT2 performance queries.
- Bridges raw OA reports to named metrics used by profiling/telemetry layers.
- Encodes per-XeCore/per-bank variants as separate metric sets with unique GUIDs.

### Risks
- High copy/paste risk across near-identical sets (wrong `availability`, `symbol_name`, or register literal).
- Equation/register mismatch risk (counter name says one bank/core, mux targets another).
- OA config variants (`0xF0800000` vs `0x00800000`) suggest mode differences; accidental reuse could skew metrics.
- Chunk is partial (starts mid-set, ends mid-`L3Cache2` NOA config), so local consistency only.

### Study notes
- Treat these sets as templated families:
  - axis 1: cache type (`L1` vs `L3`)
  - axis 2: operation (`READ/WRITE`, `INPUT/OUTPUT`, access-count)
  - axis 3: bank/core/slice index
- For validation, compare triplets: counter name ↔ equation source slots ↔ NOA mux literals.
- Track `hw_config_guid` and `availability` together; they define runtime applicability boundaries.
