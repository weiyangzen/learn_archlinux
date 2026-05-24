## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk-10fe78dfb9d4-00003-of-00012)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** (`Ext7` through `Ext29`, partial) used by Intel/Mesa performance collection. Each `<set>` bundles:
- Counter metadata (name, units, equations, availability)
- Low-level `NOA` register programming sequences
- `OA` register setup for report formatting/filtering

### Important symbols/configuration
- Common set attributes repeated:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - per-set `hw_config_guid` (unique identifier)
- Baseline counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - Raw reads: `B n READ`, `C n READ`
  - Arithmetic: `UADD`, `FADD`, `UMUL`, `UDIV`, `FDIV`
  - Normalization to percent via `$GpuCoreClocks`
- Availability gating:
  - Bank-level: `$SliceMask ...`
  - XeCore-level: `$GtSlice0XeCore*`, `$GtSlice1XeCore*`
- Register programming patterns:
  - Heavy use of `NOA` writes to `0x00009884/0x00009888` (+ `0x00000D04`)
  - `OA` control at `0x0000D900+`; some sets add masks at `0xD940..0xD97C`
  - Some sets switch `D904/D914` to `0xF0800000` (more selective OA mux behavior)

### Functional coverage seen in this chunk
- L3 bank metrics: sampler/icache/color/z/dataport access/hit/busy/stall/superq/input/output
- XeCore Load/Store Cache metrics:
  - input/output ready
  - access/hit
  - L3 read/write
  - partial write count
- Split-by-slice design:
  - slice0 sets (e.g., `Ext17`, `Ext21`, `Ext23`, `Ext28`)
  - slice1 mirror sets (e.g., `Ext18`, `Ext22`, `Ext24`, `Ext29`)

### Dependencies and integration role
- Depends on Mesa Intel perf metric parser/generator understanding this XML schema and equation DSL.
- Depends on runtime symbols/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice/xe-core availability flags).
- Integrates as hardware-specific metric definitions consumed by OA query infrastructure and MDAPI-compatible tooling.

### Risks
- **High brittleness**: register sequences are long and opaque; one wrong value can invalidate a set.
- **Symmetry drift risk**: paired sets (slice0 vs slice1, bank0-3 vs bank4-7) can silently diverge.
- **Equation/channel mismatch risk**: counter label may not match `B/C` source lane if edited incorrectly.
- **Partial-view risk**: chunk starts/ends mid-XML (start is mid-register list; end truncates `Ext29`), so completeness cannot be verified here.

### Study notes
- Validate mirrored pairs together:
  - `Ext13/Ext14`, `Ext15/Ext16`, `Ext17/Ext18`, `Ext21/Ext22`, `Ext23/Ext24`, `Ext28/Ext29`
- For review/maintenance, check three layers per counter:
  1. Counter name/description
  2. Equation lane mapping (`B/C` indices)
  3. Matching `NOA` mux setup in same set
- Track sets with extended OA masks (`D940+`) separately; they likely rely on stricter OA bitfield filtering than default sets.
