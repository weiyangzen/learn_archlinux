## `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk `b0fd86e3b0ed-00002-of-00003`)

- **Purpose**
  - Defines multiple EHL OA metric sets for Intel GPU performance collection, including L3 bank-stall sets (`L3_3`, `L3_4`, `L3_5`), sampler-focused sets (`Sampler_1`, `Sampler_2`), and thread-dispatch latency sets (`TDL_1`, `TDL_2`, partial `TDL_3`).
  - Encodes both user-facing counters (names, groups, units, usage tiers) and low-level hardware programming (`NOA`, `OA`, `FLEX` register sequences).

- **Important symbols/configuration**
  - Repeated baseline counters: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`), EU utilization/stall/pipeline counters.
  - L3 stall specializations: `L30Bank1Stalled`, `L30Bank4Stalled`, `L30Bank5Stalled` with slice-gated availability (`$SliceMask 1 AND`).
  - Sampler specializations:
    - `Sampler_1`: per-subslice **input available** (`Sampler00..07InputAvailable`, `B n READ`).
    - `Sampler_2`: per-subslice **output ready** (`Sampler00..07OutputReady`, `C n READ`) and `GTRequestQueueFull`.
  - TDL specializations:
    - `TDL_1`: PS-thread-ready percentages per subslice (`PSThread00..07ReadyForDispatch`).
    - `TDL_2`: non-PS-thread-ready percentages, often computed as complement (`GPU_CLOCK ... FSUB` with B/C channels), plus `GTRequestQueueFull`.
  - Metadata fields are consistent and important for downstream tooling: `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.

- **Dependencies and mechanics**
  - Counter equations use an RPN-like expression DSL (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `FSUB`) referencing OA report fields (`A/B/C` banks) and platform constants (`$GpuCoreClocks`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`).
  - Hardware programming dependency is explicit in `register_config` blocks:
    - `NOA`: large mux/programming sequences (address `0x00009888` heavily used).
    - `OA`: report format/select registers (`0x0000271x`/`0x0000277x`...).
    - `FLEX`: flex EU/perf config (`0x0000E4xx`/`0x0000E5xx`/`0x0000E6xx`...).

- **Integration role**
  - This chunk is the platform metric-definition payload that binds symbolic counters to exact OA/NOA/FLEX configurations for EHL.
  - It provides alternative metric sets for targeted analysis modes (L3 bank contention, sampler pipeline state, PS vs non-PS dispatch pressure) while reusing a common baseline counter suite.

- **Risks / correctness concerns**
  - Very high copy/paste density across sets; easy to introduce channel-index drift (A/B/C slot mismatches) without obvious syntax errors.
  - Per-thread averages (`... READ A 1 READ UDIV`, etc.) risk divide-by-zero semantics if no threads are dispatched; behavior depends on consumer handling.
  - Availability masks (`$SubsliceMask`, `$SliceMask`) must match actual topology; wrong masks silently produce invalid interpretation.
  - Register sequences are long and order-sensitive; single-value mistakes can invalidate whole sets.
  - Chunk is partial (starts/ends mid-file), so final validation requires cross-check with preceding/following chunks for full set closure and consistency.

- **Study notes**
  - Compare `Sampler_1` vs `Sampler_2` to understand transition from sampler-input saturation signals to sampler-output readiness signals.
  - Compare `TDL_1` and `TDL_2` as complementary PS-ready vs non-PS-ready perspectives on thread dispatcher pressure.
  - L3 bank sets differ mainly in bank-targeted NOA programming and a single bank-specific stall counter; good candidates for diff-based auditing.
