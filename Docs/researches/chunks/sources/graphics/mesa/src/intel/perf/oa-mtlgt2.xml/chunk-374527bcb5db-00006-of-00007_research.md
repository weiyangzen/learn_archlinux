### CHUNK `chunk-374527bcb5db-00006-of-00007` — `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml`

**Purpose**
- Defines many MTLGT2 OA metric sets (`Ext503` through at least `Ext1005`) for Intel GPU performance telemetry.
- Encodes both raw hardware event counters and derived metrics (percent/utilization/throughput) used by Mesa/MDAPI-style perf tooling.
- This chunk is a mid-file slice and ends truncated inside `Ext1005` FLEX config.

**Important symbols and configuration patterns**
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Counter equation DSL appears stack-based (`READ`, `UMUL`, `UDIV`, `FDIV`, `UADD`) over registers `A/B/C` lanes.
- Per-XeCore gating uses `availability="$GtSlice0XeCoreN"` to expose core-specific counters.
- Register programming blocks:
  - `register_config type="NOA"` for mux/select programming (heavy in Ext50x/Ext54x/Ext60x).
  - `register_config type="OA"` for OA unit setup (mostly stable values across sets).
  - `register_config type="FLEX"` in Ext1000+ sets for EU/XVE specialized muxing.
- Set metadata: `chipset="MTLGT2"`, unique `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.

**What this chunk covers functionally**
- `Ext503`: ICACHE hit/miss per bank/core.
- `Ext508`–`Ext511`: SLM byte reads (bank/core variants).
- `Ext516`–`Ext523`: load-store cache byte read/write and SLM byte write sets split by core/bank.
- `Ext604`: threadgroup dispatch queue active-cycle percentages per XeCore queue.
- `Ext1000`–`Ext1005` (partial): XVE/EU-array execution activity, per-pipe utilization, shader-stage splits, RT-specific and datatype-specific execution (FP/INT/XMX).

**Dependencies and integration role**
- Depends on Mesa perf query infrastructure that parses this XML and compiles equations + register configs into runtime OA queries.
- Depends on GPU topology/runtime constants referenced by `$...` variables (`$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`).
- Integrates with MDAPI naming/grouping (`mdapi_group`, `mdapi_usage_flags`) so external profilers can present these counters consistently.

**Risks and correctness concerns**
- High copy/paste surface area across near-duplicate sets raises risk of wrong core index, bank mapping, or equation lane (`A/B/C` slot mismatches).
- Semantic-name mismatch pattern exists (`FS` names often map to `..._PS` symbols); likely intentional legacy naming, but easy to misread during maintenance.
- Derived equations with division by `$GpuTime`/`$GpuCoreClocks` can be sensitive to zero/near-zero samples unless guarded upstream.
- Chunk truncation (`<r` at end) indicates incomplete view; do not validate closing XML or full `Ext1005` register list from this slice alone.

**Study notes**
- Treat each `Ext####` as a hardware mux profile plus a small metric family; compare by NOA/FLEX diffs first, then equations.
- For verification, cross-check:
  - `availability` core index vs NOA selector (`0x9884` values like `0x8/0x9/0xA/0xB`).
  - “UTILIZATION” metrics against their raw counterparts (same `A n READ`, different normalization).
- Ext1000+ is the key section for modern XVE/XMX/RT workload characterization; Ext50x/54x are more memory/cache-path focused.
