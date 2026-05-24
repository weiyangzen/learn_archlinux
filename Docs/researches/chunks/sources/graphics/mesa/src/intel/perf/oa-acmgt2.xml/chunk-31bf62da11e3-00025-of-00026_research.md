### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00025-of-00026)

**Purpose**
- This chunk defines multiple ACMGT2 OA metric `set`s for Intel Vector Engine profiling (`VectorEngine22` through at least `VectorEngine38`, with `VectorEngine38` truncated).
- It maps low-level OA/NOA/FLEX register programming plus counter equations into named MDAPI-style metrics for tools/drivers.

**Important symbols/configuration**
- Common baseline counters repeated in each set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks ... $GpuTime UDIV`)
- Per-set identity/config:
  - `chipset="ACMGT2"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Availability gating is heavily used:
  - `$GtSlice{2..5}XeCore{0..3}` determines which XeCore/slice the counter applies to.
- Metric families in this chunk:
  - `ICACHE HIT/MISS BANK2` and `BANK3` per-XECORE.
  - `XVE MULTIPLE PIPE ACTIVE` per-XECORE.
  - `XVE INST ISSUED ALL` per-XECORE.
  - Aggregate XVE health/utilization (`XVE_ACTIVE`, `XVE_STALL`, occupancy, pipe pair activity).
  - Shader-stage and RT-specific ALU/SEND utilization + raw counts (VS/HS/DS/FS/CS/ASYNC CS, RT AHS/CHS/MS).
- Register programming blocks:
  - Large `register_config type="NOA"` sequences (mux/select programming).
  - `register_config type="OA"` blocks (OA unit setup/filter masks).
  - `register_config type="FLEX"` appears for some advanced sets (e.g., `VectorEngine35+`), indicating extra counter routing.

**Dependencies**
- Depends on OA expression language symbols/macros: `A/B/C READ`, `UMUL/UDIV/FDIV/FMUL/USUB`.
- Depends on platform constants/macros defined elsewhere in the XML ecosystem:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`.
- Operationally tied to Mesa Intel perf/OA collection path and MDAPI grouping (`mdapi_group="VectorEngine"` / `"GPU"`).

**Integration role**
- This is declarative perf metadata feeding runtime metric set selection and post-processing.
- Each `VectorEngineNN` set appears to target a specific counter-mux permutation or XeCore subset so tooling can sample focused views without changing code.

**Risks / correctness concerns**
- High copy/paste density across sets and register tables increases risk of silent mapping errors (wrong XeCore, wrong `B/C` slot, wrong availability gate).
- Mixed naming conventions may confuse consumers (e.g., “FS” names mapped to `_PS` symbols in some counters).
- Derived formulas divide by `$GpuTime`/`$GpuCoreClocks`; near-zero sampling windows can destabilize ratios.
- Chunk is partial and ends mid-`VectorEngine38`, so full set completeness/consistency cannot be validated from this view alone.

**Study notes**
- Validate per-set diffs by pattern, not line-by-line: focus on `hw_config_guid`, availability gates, and changed NOA/OA/FLEX payloads.
- Group counters by family (ICACHE, multi-pipe, issued, stage/RT utilization) to understand intent before checking register encodings.
- For debugging bad metrics, first verify gating (`$GtSlice*XeCore*`) and corresponding `B/C` index mapping before inspecting formula math.
