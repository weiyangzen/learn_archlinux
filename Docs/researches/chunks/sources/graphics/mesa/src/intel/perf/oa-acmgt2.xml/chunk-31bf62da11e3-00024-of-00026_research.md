### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00024-of-00026`)

**Purpose (in this chunk)**
- Defines multiple ACMGT2 OA metric `<set>` blocks for `VectorEngine5` through start of `VectorEngine21`.
- Captures per-XE-core performance counters plus the low-level `NOA`/`OA` register programming needed to collect them.

**Important symbols and configuration**
- Common base counters repeated in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - Equations use `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuTime`.
- `VectorEngine5`–`VectorEngine16` mainly expose XVE stall breakdown counters:
  - `XVE_STALL_ALUWR`, `BARRIER`, `INSTFETCH`, `OTHER`, `SBID`, `SENDWR`, and `XVE_SHARED_FUNCTION_ACCESS_HOLD`.
  - Mostly `%` duration metrics: `... 100 UMUL $GpuCoreClocks FDIV`.
- `VectorEngine17`–`VectorEngine20` pivot to instruction-cache events:
  - `ICACHE_HIT_BANK0/1_*`, `ICACHE_MISS_BANK0/1_*`, typed as `uint64` `events`.
- Availability is tightly scoped via macros like `$GtSlice3XeCore2`, `$GtSlice5XeCore3`.
- Each set has unique `hw_config_guid`, same `chipset="ACMGT2"`, and `mdapi_supported_apis="VK OGL OCL IO"`.
- Register programming:
  - `register_config type="NOA"` is long and set-specific.
  - `register_config type="OA"` is mostly repeated, but cache-focused sets include extended OA mux/mask ranges (`0xD960`..`0xD97C`) and different values (e.g., `0xD914 = 0xF0800000`).

**Dependencies**
- Depends on Mesa Intel perf/OA metric parser and equation evaluator.
- Depends on MDAPI metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`).
- Depends on hardware/driver support for OA/NOA register addresses and ACMGT2 availability macros.

**Integration role**
- These sets are per-hardware-configuration metric recipes selected by GUID and availability predicates.
- They map raw OA report slots (`B n READ`, `C n READ`) into named counters used by profiling/telemetry tooling.

**Risks / fragility**
- High copy-paste surface: many near-identical sets with minor hex/value changes; easy to miswire core index, availability macro, or GUID.
- Equation correctness risk if denominator terms (`GpuTime` / clocks) are zero or very small at sampling edges.
- Register config drift risk: slight OA/NOA mismatches can silently produce invalid metrics.
- Chunk ends mid-`VectorEngine21`; full set validation requires surrounding chunks.

**Study notes**
- There is a clear templated progression by XE core/slice:
  - Stall-focused sets for cores 4–15 (in this range), then cache bank0 and bank1 split across later sets.
- Useful review strategy:
  - Diff adjacent sets to confirm only intended core-index/availability/register deltas.
  - Validate that each `equation` index (`B/C slot`) aligns with programmed NOA mux entries and OA masks.
