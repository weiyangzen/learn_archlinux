## Chunk `chunk-8a055b81cb26-00002-of-00011` — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml`

### Purpose
Defines a large block of Intel MTLGT3 OA metric sets and their hardware programming sequences. This chunk is mainly about:
- Thread-dispatch readiness metrics (`TDL4` area),
- Validation/test counters (`Metric set TestOa`),
- Extended diagnostic sets (`Ext1`..`Ext16`) focused on memory and L3 behavior.

### Important symbols and configuration
- Repeated baseline counters in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Set identity and routing fields:
  - `set name`, `symbol_name`, `underscore_name`, `chipset="MTLGT3"`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter definition shape:
  - `symbol_name`, `equation` (e.g. `B 0 READ`, `C 7 READ`, arithmetic ops like `UADD`, `UMUL`, `FDIV`),
  - `availability` guards (e.g. `$GtSlice*XeCore*`, `$SliceMask ...`),
  - `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.
- Hardware programming blocks per set:
  - `<register_config type="NOA">` with many writes to `0x00009884/0x00009888` plus setup/teardown-like values (`0x00000D04`, trailing `0x72010002`),
  - `<register_config type="OA">` with mux/filter-style writes (`0x0000D9xx`, `0x0000DC40`, `0x0000DD40`, etc.).

### Dependencies
- Depends on OA expression engine tokens and variables:
  - counters refer to `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$SliceMask`, `$GtSlice*XeCore*`.
- Depends on MTLGT3-specific register layouts and counter slots (A/B/C lanes).
- Depends on MDAPI metadata fields for external metric grouping/API exposure.

### Integration role
- Acts as declarative input for Intel perf/OA metric ingestion.
- Bridges raw OA/NOA counter slots to named metrics surfaced to tooling/profilers.
- Extended sets (`Ext*`) segment diagnostics by subsystem source:
  - Memory traffic (`Ext1`, `Ext3`),
  - L3 reads/writes/hits/access/full/busy/stall (`Ext4`..`Ext16`),
  - Producer-specific L3 traffic (Dataport/Sampler/ICache/Color/Z),
  - Per-bank and per-XeCore visibility.

### Risks and pitfalls
- High fragility: incorrect register value or lane mapping silently corrupts metrics.
- Availability-gated counters can appear missing/zero on unsupported slices/cores.
- Similar metric names across sets increase mis-selection risk in consumers.
- Unit semantics can be subtle:
  - byte counters use fixed factors (often `128 UMUL`),
  - bandwidth counters divide by `GpuTime`; interpretation depends on time-unit conventions upstream.
- Partial chunk boundary: some sets appear split (start/end not fully visible), so full cross-check requires adjacent chunks.

### Study notes
- Useful reading strategy:
  1. Track per-set `hw_config_guid` + `symbol_name`.
  2. Map each `equation` lane (`A/B/C index`) to its NOA/OA mux programming.
  3. Validate `availability` predicates before comparing counters across SKUs.
- For this chunk, most actionable diagnostics are in `Ext1`..`Ext16` where one theme is measured with per-bank granularity and often duplicated for slice/bank halves.
