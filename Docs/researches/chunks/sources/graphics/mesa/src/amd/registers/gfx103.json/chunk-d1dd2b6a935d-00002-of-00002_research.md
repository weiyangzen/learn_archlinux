## CHUNK Notes: `sources/graphics/mesa/src/amd/registers/gfx103.json` (`chunk-d1dd2b6a935d-00002-of-00002`)

### Purpose
This chunk looks like the back half of the `gfx103` register database:  
- Tail of the `register_mappings` list (mostly perf counter MMIO registers for gfx103 blocks).  
- A large `register_types` object defining bitfield layouts for many register families.

### Important Symbols / Configuration
- **Register mapping entries** use:
  - `chips: ["gfx103"]`
  - `map: {"at": <mmio>, "to": "mm"}`
  - `name` (register symbol)
  - `type_ref` (links to a layout in `register_types`)
- **Perf-counter-heavy block** at chunk start:
  - `GCVML2_*`, `GCR_*`, `UTCL1_*`, `PA_PH_*`, `GL1A_*`, `CHA_*`, `GUS_*`, `SDMA[0-3]_*`
  - Common type refs: `PA_SU_PERFCOUNTER0_SELECT`, `...SELECT1`, `GCEA_PERFCOUNTER0_CFG`, `GCEA_PERFCOUNTER2_MODE`, `GCEA_PERFCOUNTER_RSLT_CNTL`.
- **`register_types` schema**: each type has `fields` with `bits`, `name`, optional `enum_ref`.
- Major type families covered in this chunk:
  - Render backend/depth: `CB_*`, `DB_*`
  - Command processor / scheduler: `CP_*`, `CPF_*`, `CPC_*`
  - Geometry/raster/front-end: `GE_*`, `PA_*`, `VGT_*`
  - Shader pipeline: `SPI_*`, `SQ_*`, `SX_*`
  - Global/status/perf: `GRBM_*`, `RLC_*`, `RMI_*`, `GDS_*`, `UTCL1_*`

### Dependencies
- Internal dependencies are explicit via:
  - `type_ref` from register mappings -> type definitions.
  - `enum_ref` from bitfields -> enum tables (not shown in this chunk, likely elsewhere in same JSON).
- Strong reliance on naming conventions (`*_SELECT`, `*_MODE`, `*_CNTL`, `*_STATUS`) to align hardware blocks and tooling expectations.

### Integration Role
This file appears to be a **machine-readable hardware register spec** for gfx103 used by Mesa AMD tooling/drivers (likely codegen/packing/decoding paths).  
This chunk specifically provides:
- Address->register->type links for perf counters and select units.
- Bit-level definitions needed to encode/decode register values consistently.

### Risks / Gotchas
- **Chunk is partial** (starts mid-token), so cross-validation with chunk 1 is required for complete context.
- **Typo-like identifiers exist** (example patterns like misspelled field names); downstream code must treat names as canonical data, not “fix” spelling ad hoc.
- **Dense perf counter config** across many blocks increases risk of wrong `type_ref` reuse or wrong bit interpretation.
- Reserved fields are frequent; accidentally treating reserved bits as functional can cause regressions.

### Study Notes
- Best way to navigate is by subsystem prefixes: `CB/DB`, `CP`, `PA/VGT`, `SPI/SQ`, `GRBM/RLC`.
- For performance tooling work, focus first on shared counter schemas:
  - `PA_SU_PERFCOUNTER0_SELECT(_1)`
  - `GCEA_PERFCOUNTER0_CFG`
  - `GCEA_PERFCOUNTER_RSLT_CNTL`
- For render pipeline behavior changes, prioritize `CB_*`, `DB_*`, `PA_SC_*`, `SPI_PS_*`, `VGT_*` type families.
