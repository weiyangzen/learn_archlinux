## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (CHUNK: `chunk-10fe78dfb9d4-00009-of-00012`)

### Purpose
This chunk defines many **ARLGT2 OA metric sets** (`<set name="Ext186"...>` through `Ext216`, and start of `Ext220`) for Intel GPU performance telemetry.  
Each set combines:
- metric metadata (`symbol_name`, `hw_config_guid`, `oa_format`)
- counter formulas (`equation`, `availability`, units/types)
- low-level programming sequences (`register_config type="NOA"` and `"OA"`).

### Important symbols and configuration patterns
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME` scaled by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`)
- Metric families in this chunk:
  - RT load/store message counters (read/write) per XeCore
  - Pixel post-process input availability (Cpipe0..3)
  - RT input/traversal/internal/instance/procedural/quad-leaf node ray counts
  - XVE execution/dispatch metrics (`XVE_MULTIPLE_PIPE_ACTIVE`, `GPGPU_DISPATCH`)
  - SLM access counters by bank (`BANK0`/`BANK1`) and XeCore
  - GPU memory L3 write counters (`SQIDI0`, `SQIDI1`)
- Availability gating is explicit and granular:
  - `$GtSlice0XeCore0..3`, `$GtSlice1XeCore0..3`, `$GtSlice0/$GtSlice1`
- Equation DSL patterns:
  - `B n READ`, `C n READ`, `UADD`, `USUB`, `FDIV`, `UMUL`
  - Percent metrics normalize by `$GpuCoreClocks` and scale by `100`.
- Register programming patterns:
  - NOA mux programming heavily uses `0x00009884`/`0x00009888` plus control writes.
  - OA layout setup uses `0x0000D900+` block (`D904`, `D914`, `D940...D97C` masks/selectors).
  - `oa_format` is consistently `256B_GENERIC_NOA16`.

### Dependencies and integration role
- Depends on Mesa Intel perf infrastructure that parses OA XML and materializes metric sets for OA collection/reporting.
- Tied to ARLGT2 hardware topology and muxing; `hw_config_guid` identifies each set for selection/compatibility.
- `mdapi_*` metadata indicates intended grouping/usage/API exposure for tooling layers.

### Risks and correctness concerns
- High copy/paste risk across near-duplicate per-slice/per-xecore sets (wrong `availability`, swapped B/C lanes, wrong register values).
- Counter lane ordering is non-uniform in places (e.g., some XeCore mappings reverse or reorder channels); may be intentional but easy to regress.
- NOA/OA register sequences are opaque and fragile; a single hex typo can silently misprogram a set.
- This chunk is partial (starts mid-element, ends mid-`Ext220`), so full-set validation requires adjacent chunks.

### Study notes
- Treat each `Ext###` as an independent metric-programming bundle keyed by `hw_config_guid`.
- For review, compare paired slice variants (`slice0` vs `slice1`) to confirm only expected lane/address deltas.
- Prioritize verifying:
  - `equation` channel mapping vs `availability`
  - OA mask/select registers (`D940..D97C`) vs number/type of counters
  - consistency of shared baseline counters across all sets.
