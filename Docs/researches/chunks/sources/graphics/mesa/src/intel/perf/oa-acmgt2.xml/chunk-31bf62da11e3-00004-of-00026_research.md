### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00004-of-00026`)

- **Purpose**
  - Defines ACMGT2 OA/NOA metric sets for Intel GPU perf collection, mainly `ColorPipe17` and a large `Dataport*` family.
  - Encodes what to sample (counters/equations) and how to program hardware mux/register state for each set.

- **Important symbols and configuration**
  - Common baseline counters repeated in each set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - `ColorPipe17` includes `PIXEL_2x2_LIT_POST_RASTERIZER_LATE_DEPTH_SLICE3` (availability-gated by `$GtSlice5`).
  - `Dataport1`–`Dataport8`: raw message-count counters per XeCore pair (`READ/WRITE/ATOMIC/FENCE`), using `B n READ` / `C n READ`.
  - `Dataport9`–`Dataport16`: `DATAPORT_INPUT_AVAILABLE_*` percent-of-time counters (`B n READ 100 UMUL $GpuCoreClocks FDIV`).
  - `Dataport17`–`Dataport20`: `DATAPORT_OUTPUT_READY_*` percent-of-time counters for grouped XeCores.
  - Each `<set>` has unique `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`, and usage flags (`Tier1`, `Frame`, `Batch`, `Draw`).
  - Register programming is split into:
    - `register_config type="NOA"`: long mux/select programming sequences (notably repeated writes to `0x00009888` with selector changes via `0x00009884`).
    - `register_config type="OA"`: OA counter routing/packing (`0xD900+` range).

- **Dependencies**
  - Depends on Mesa Intel perf metric infrastructure that parses this XML and programs OA/NOA registers.
  - Depends on MDAPI naming/group conventions (`mdapi_group`, `mdapi_hw_unit_type`, usage flags).
  - Depends on platform capability macros (e.g., `$GtSlice*XeCore*`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`).

- **Integration role**
  - Provides chipset-specific metric definitions consumed by runtime perf tooling (driver-side OA configuration + userspace metric reporting).
  - This chunk is the per-slice/per-XeCore expansion layer for Dataport observability.

- **Risks**
  - Extremely repetitive hand-authored register blocks are error-prone (copy/paste drift across sets).
  - Counter naming/availability mismatches can silently expose wrong metrics for some XeCore topologies.
  - Percent equations divide by `$GpuCoreClocks`; if clocks are zero/invalid in edge captures, downstream handling must avoid bad values.
  - Chunk ends mid-`Dataport21`, so interpretation of the next metric family is incomplete here.

- **Study notes**
  - Useful pattern map:
    - `Dataport1-8` = traffic counts.
    - `Dataport9-16` = input-pressure percentages.
    - `Dataport17-20` = output-readiness percentages.
  - Best review strategy is diff-by-template across neighboring sets, then verify only the XeCore/slice-specific deltas and OA packing masks.
