### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `chunk-31bf62da11e3-00015-of-00026`)

- **Purpose**
  - This chunk defines many ACMGT2 OA metric sets focused on **L3 cache behavior** (`L3Cache3` through `L3Cache18`, with `L3Cache18` cut off).
  - Each set packages counter formulas plus low-level `NOA`/`OA` register programming needed to collect those counters.

- **Important symbols/configuration**
  - Common baseline counters in every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - L3 counter families in this chunk:
    - `L3 READ/WRITE` per bank (`L3Cache3`, `L3Cache4`)
    - `L3 HIT/MISS` per bank (`L3Cache5`, `L3Cache6`)
    - `DATAPORT L3 READ/WRITE` (`L3Cache7`, `L3Cache8`)
    - `ICACHE L3 READ/HIT` (`L3Cache9`, `L3Cache10`)
    - `L3 BANK ACTIVE` / `L3 BANK STALL` percentages (`L3Cache11`–`L3Cache14`)
    - `SAMPLER L3 READ/HIT` (`L3Cache15`, `L3Cache16`)
    - `L3 SUPERQ FULL` percentages (`L3Cache17`, `L3Cache18`)
  - Bank partitioning pattern:
    - Bank0–7 sets usually gated by `availability="$SliceMask 3 1 2 UMUL << AND"`.
    - Bank8–15 sets usually gated by `availability="$SliceMask 3 2 2 UMUL << AND"`.
  - Register programming pattern:
    - Heavy use of `NOA` writes to `0x00009884` (selector/context, often `0x9` or `0xA`) and `0x00009888` (mux config stream).
    - `OA` programming around `0x0000D900`..`0x0000D920`, with some sets adding mask registers `0x0000D940`..`0x0000D97C`.
    - Some sets use `0x0000D904 = 0xF0800000` (more selective OA filtering) vs `0x00800000` in simpler sets.

- **Dependencies**
  - Depends on the OA equation DSL symbols/operators: `READ`, `UMUL`, `UDIV`, `FDIV`, `GPU_TIME`, `GPU_CLOCK`.
  - Depends on runtime/system variables: `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$SliceMask`.
  - Metadata targets MDAPI and multiple APIs (`VK OGL OCL IO`) via `mdapi_*` fields and per-set `hw_config_guid`.

- **Integration role**
  - This chunk is the L3-focused part of the ACMGT2 metric catalog, likely consumed by Mesa Intel perf/OA metric loaders to expose named counters to tools/drivers.
  - Sets are split by traffic source and bank range so clients can choose narrow diagnostics (e.g., Dataport vs ICache vs Sampler, utilization vs stall vs queue-full).

- **Risks**
  - Very high copy/paste density in `NOA` tables: single hex typo can silently remap counters.
  - Bank/slice availability mismatches are easy to introduce and hard to detect from output alone.
  - Mixed OA filter modes (`0x00800000` vs `0xF0800000` + extra masks) can make cross-set comparisons misleading if misunderstood.
  - Chunk is partial (ends mid-`L3Cache18` register block), so completeness/consistency cannot be fully validated here.

- **Study notes**
  - Read these sets in pairs: `(3,4)`, `(5,6)`, `(7,8)`, `(9,10)`, etc.; each pair usually mirrors bank0–7 vs bank8–15.
  - For percentage counters, normalize logic is `counter * 100 / GpuCoreClocks`; validate denominator assumptions when comparing workloads.
  - Treat each `hw_config_guid` as immutable identity; downstream tooling often keys off it.
