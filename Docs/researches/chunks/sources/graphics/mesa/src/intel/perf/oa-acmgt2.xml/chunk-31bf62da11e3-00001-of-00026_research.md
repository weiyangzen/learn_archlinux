## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00001-of-00026`)

### Purpose
Defines Intel OA performance metric sets for chipset `ACMGT2`, including counter formulas, MDAPI metadata, and low-level register programming (`NOA`/`OA`/`FLEX`) needed to collect those counters.

### Important symbols and configuration
- Top-level schema: `<metrics>` with many `<set>` entries, each with:
  - `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
- Formula DSL is stack/RPN-like:
  - Inputs: `GPU_TIME`, `GPU_CLOCK`, and mux groups like `A n READ`, `B n READ`, `C n READ`.
  - Ops: `UMUL`, `UDIV`, `FDIV`, `FMUL`, `FADD`, `FSUB`.
- Visibility/platform gating:
  - `availability` expressions such as `$GtSlice2XeCore0`.
- MDAPI metadata dimensions:
  - `mdapi_group`, `mdapi_usage_flags` (Tier1..Tier4), `mdapi_hw_unit_type`.
- Register config blocks:
  - `type="NOA"` large mux programming sequences at `0x00009884/0x00009888`.
  - `type="OA"` control registers around `0x0000D900...`.
  - `type="FLEX"` per-set select values (`0x0000E45x...`).

### Visible metric-set families in this chunk
- `RenderBasic`, `ComputeBasic`, `AsyncCompute`, `XveActivity1`, `GpuBusyness`.
- `RenderPipeProfile1` through `RenderPipeProfile5` (3D stage bottleneck/stall profiling variants).
- `L3_1`, `L3_2` (per-bank L3 input/output readiness by quad).
- `Sampler_1`, `Sampler_2` (per-slice/Xe-core sampler input/output readiness).
- Start of `HDCAndSF1` appears, but this chunk ends before completion.

### Dependencies and integration role
- Depends on Intel OA hardware counter semantics and register mux programming.
- Depends on MDAPI naming/grouping conventions for tooling/UI exposure.
- Appears to be consumed by Mesa Intel perf metric-generation/runtime code to expose predefined metric sets per platform/API (`VK`, `OGL`, `OCL`, `MEDIA`, `IO`).

### Risks
- High coupling between equation indices (`A/B/C n`) and exact `NOA/FLEX` register programming; small edits can silently corrupt meanings.
- Large duplicated register scripts across related sets increase drift risk.
- Availability-gated counters can disappear on some SKU/topology variants.
- Unit scaling is easy to misread (examples: `4 UMUL` pixel counters, `128 * raw` throughput counters).
- Chunk is partial; full-file conclusions (coverage/completeness/consistency) are not yet possible.

### Study notes
- Track sets by intent:
  - “basic” utilization/throughput,
  - “pipeline profile” bottleneck localization,
  - subsystem deep dives (`L3_*`, `Sampler_*`).
- Compare `RenderPipeProfile1..5` mainly as alternate mux/programming profiles for similar stage taxonomy.
- Build a quick mapping table while reading full file:
  - counter symbol → equation source (`A/B/C idx`) → register config set → expected unit.
