## `sources/graphics/mesa/src/amd/registers/gfx6.json` (chunk `00001/00002`, bytes `0-262144`)

### Purpose
- Machine-readable GFX6 register database: enums, MMIO register address mappings, and typed bitfield layouts.
- Encodes hardware-facing constants for AMD GPU pipeline blocks (CP/GRBM/VGT/SPI/SQ/PA/SC/DB/CB/COMPUTE, etc.).

### Important symbols/configuration in this chunk
- `enums`: large canonical value sets used by bitfields.
  - Memory/tile layout: `ArrayMode`, `PipeConfig`, `TileSplit`, `MicroTileMode`, `NumBanks`, `BankWidth/Height`, `MacroTileAspect`.
  - Format/packing: `ColorFormat`, `ZFormat`, `StencilFormat`, `BUF_*`, `IMG_*`, `Surface*`.
  - Pipeline behavior: `VGT_*` primitive/topology/source enums, `BlendOp`/`CombFunc`, `CompareFrag`, `StencilOp`, `ZOrder`.
  - Events/perf: `VGT_EVENT_TYPE`, `CP_PERFMON_*`, `SPM_PERFMON_STATE`.
- `register_mappings`:
  - `chips: ["gfx6"]`, `map: {"to":"mm","at":...}` maps register names to MM space offsets.
  - Optional `type_ref` links mapping entries to structured bitfields in `register_types`.
  - Visible ranges include shader wave debug regs (`SQ_WAVE_*`), command processor (`CP_*`), graphics front-end (`GRBM_*`, `IA_*`, `VGT_*`), shader stages (`SPI_SHADER_*`), compute (`COMPUTE_*`), depth/color buffers (`DB_*`, `CB_COLOR*`), scissor/viewport (`PA_SC_*`, `PA_CL_*`).
- `register_types`:
  - Defines packed field slices (`bits: [lo, hi]`), with optional `enum_ref`.
  - Examples: `CB_BLEND0_CONTROL`, `DB_DEPTH_CONTROL`, `PA_SU_SC_MODE_CNTL`, `SPI_PS_INPUT_CNTL_0`, `COMPUTE_PGM_RSRC*`, `CP_COHER_CNTL`, `GB_TILE_MODE*`.

### Dependencies and cross-links
- Internal schema dependencies:
  - `register_types.*.fields[].enum_ref` must match keys under `enums`.
  - `register_mappings[].type_ref` must match keys under `register_types`.
- Practical dependency: downstream Mesa AMD tooling/drivers rely on this JSON for register definitions and packing/unpacking logic.

### Integration role
- Serves as a source-of-truth layer between low-level hardware docs and driver codegen/runtime setup.
- Centralizes per-register semantics so multiple components can share consistent encodings (draw/dispatch setup, cache flush control, perf/debug tooling, tiling/format programming).

### Risks / gotchas
- This is only chunk 1/2; analysis is partial.
- Many registers lack `type_ref` in mappings (opaque/raw unless handled elsewhere).
- Multiple aliased/overlapping field names appear on same bits (likely hw-generation aliases); naive codegen may treat them as conflicts.
- Numerous `RESERVED_*` enum entries: accidental use can produce undefined behavior.
- Address interpretation risk: `map.at` values are MM register offsets, not obviously raw byte addresses without consumer convention.

### Study notes
- Best reading order:
  1. `enums` (domain vocabulary),
  2. `register_types` (bit semantics),
  3. `register_mappings` (where each type lands).
- Focus first on high-impact groups for runtime behavior:
  - `CP_*` (synchronization/coherency/perf control),
  - `SPI_SHADER_*` + `COMPUTE_*` (program/resource setup),
  - `DB_*`/`CB_*` + `GB_*` (render target/depth/tiling correctness).
- When implementing tooling, add validation for unresolved `enum_ref`/`type_ref`, duplicate-bit aliases, and reserved-value usage.
