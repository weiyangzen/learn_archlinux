## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00012-of-00026)

### Scope observed
- Partial XML spanning the end of one set and mostly `L1Cache86` through `L1Cache109` (ends mid-`L1Cache109`).
- This chunk is a metrics-definition block for chipset `ACMGT2`, not executable code.

### Purpose
- Defines OA/NOA performance metric sets focused on L1/Load-Store-Cache behavior per XeCore group.
- Each `<set>` packages counters + register programming needed to collect those counters.

### Important symbols/configuration
- Repeated baseline counters in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- L1 cache counter families in this chunk:
  - `...REGISTER_RESPONSE_COUNT...` (earlier sets in chunk).
  - `...READ_MESSAGE_COUNT...`
  - `...WRITE_MESSAGE_COUNT...`
  - `...ATOMIC_MESSAGE_COUNT...`
  - `...FENCE_MESSAGE_COUNT...`
- Counter equations are stack-style expressions like `B 0 READ ... UADD`, summing OA counter lanes.
- Availability gates use topology symbols like `$GtSlice{2..5}XeCore{0..3}`.
- Metadata fields repeated across counters:
  - `mdapi_group="L1Cache"`, `mdapi_hw_unit_type="dualsubslice"`, `mdapi_supported_apis="VK OGL OCL IO"` (set-level support), usage flags mainly `Frame Batch Draw`.
- Register config patterns:
  - `NOA` programming heavily uses `0x00009884` (selector/control) + many writes to `0x00009888` (mux entries).
  - `OA` programming consistently touches `0xD900..0xD920`, `0xDC40`, `0xDD40`, `0x2B2C`; some sets also program `0xD940..0xD97C` masks.

### Dependencies / integration role
- Depends on Intel OA/NOA hardware counter architecture and ACMGT2-specific register layouts.
- Consumed by Mesa Intel perf metric generation/runtime selection logic (XML-driven metric sets).
- `mdapi_*` fields indicate intended interoperability with MDAPI-style tooling and API-specific exposure.

### Risks
- High risk of silent metric corruption if any register word/order is changed incorrectly.
- Strong duplication across sets increases copy/paste drift risk (wrong XeCore slice gate, wrong mux literal, wrong OA mask).
- Partial chunk starts/ends mid-structures, so local-only edits here can easily break XML well-formedness or set consistency.
- Availability predicates must match physical topology; mismatch would expose invalid counters or zeroed data.

### Study notes
- Best read by grouping sets by metric family (`READ/WRITE/ATOMIC/FENCE`) and comparing only the deltas (`XeCore` index + `availability` + key NOA literals).
- Build a small diff table of:
  - set name ↔ counter symbols ↔ `$GtSlice*XeCore*` gate ↔ OA mask pattern (`0x00800000` vs `0xF0800000` + `D940..D97C` usage).
- Validate parser/loader behavior around repeated template-like blocks before attempting refactors or generation automation.
