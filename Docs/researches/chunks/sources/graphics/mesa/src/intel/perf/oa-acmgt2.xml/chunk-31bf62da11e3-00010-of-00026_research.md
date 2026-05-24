### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `00010/00026`)

**Purpose**
- This chunk defines a large block of ACMGT2 L1-cache-related OA metric sets (`L1Cache37` through at least `L1Cache61`), each containing counter formulas plus NOA/OA register programming sequences.

**Important symbols/configuration**
- Repeated baseline counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Main metric families in this chunk:
  - `SLM_BANK_CONFLICT_COUNT_XECORE8..15` (`L1Cache37..44`), with complex packed-read equations using `B`/`C` lanes and `UMUL/UADD`.
  - `SLM_ACCESS_COUNT_XECORE0..15` (`L1Cache45..48`), simple per-core sums across four lanes.
  - `XVE_SLM_READ_MESSAGE_COUNT_XECORE0..15` (`L1Cache49..56`), per-core read-message counts.
  - `XVE_SLM_WRITE_MESSAGE_COUNT_XECORE0..` (`L1Cache57+`), analogous write-message counters.
- Availability gating is explicit per core via topology macros like `$GtSlice4XeCore0`, `$GtSlice5XeCore3`.
- `register_config type="NOA"` streams many writes through `0x00009884/0x00009888` (selector+payload pattern), plus setup write `0x00000D04 = 0x00000200`.
- `register_config type="OA"` is mostly common, but later sets (e.g., `L1Cache49+`) switch to `0xD904/0xD914 = 0xF0800000` and add extra OA mask/range registers (`0xD940..0xD97C`), indicating a different mux/filter mode.

**Dependencies**
- Depends on Intel OA/NOA metric infrastructure in Mesa that:
  - parses XML metric sets,
  - evaluates equation bytecode (`READ`, `UADD`, `UMUL`, `UDIV`),
  - applies availability predicates from GT topology variables.
- Also tied to MDAPI metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`) for external tooling compatibility.

**Integration role**
- Data-only hardware metric definitions for ACMGT2; runtime code selects available sets by topology/API and programs OA/NOA registers to expose per-XeCore L1/SLM behavior to profiling tools.

**Risks**
- High copy/paste density in hex register payloads and per-core variants makes silent miswiring likely (wrong slice/core availability or wrong mux value).
- Mixed OA programming templates across neighboring sets increase regression risk if refactoring assumes one common OA config.
- Counter-equation packing logic for bank-conflict sets is nontrivial; any lane order mismatch yields plausible but incorrect values.
- Chunk is partial (ends mid-`L1Cache61`), so full set closure/consistency cannot be verified here.

**Study notes**
- Verify set-number-to-metric-family mapping (`37..44`, `45..48`, `49..56`, `57+`) before editing.
- When auditing correctness, compare only deltas between adjacent XeCore sets (often just availability and small register payload shifts).
- Treat `0x9884/0x9888` write blocks as ordered programs; reordering or deduping is unsafe without hardware-level validation.
