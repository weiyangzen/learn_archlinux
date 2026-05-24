# Research: sources/graphics/mesa/src/intel/vulkan/av1_tables.h

Source group: `group-021561-24f8b20e8526`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/graphics/mesa/src/intel/vulkan/av1_tables.h`

### Purpose
Defines Intel AV1 hardware default probability tables (CDF/ICDF) and packing metadata used to initialize entropy/syntax state for Vulkan AV1 decode paths. It is a static data header, not algorithmic logic.

### Important symbols and configuration
- `AOM_ICDF(x)` and `AOM_CDF2..AOM_CDF16`: macro layer converting forward CDF points into Intel-expected inverted CDF form (`32768 - x`) and flattening variable-length table initializers.
- `struct syntax_element_cdf_table_layout`:
  - `entry_count_per_cl`: entries per cache line chunk.
  - `entry_count_total`: total entries for that syntax element.
  - `start_cl`: starting cache-line index in HW CDF buffer.
  - `init_data`: pointer to the static default table data.
- Large `static const uint16_t` tables split by AV1 syntax families:
  - Intra/partition/mode/palette/tx tables.
  - Coefficient coding tables (`txb_skip`, `eob_*`, `coeff_base*`, `coeff_lps*`, `dc_sign`), with 4 variants (`[0..3]`) for separate model sets.
  - Inter prediction, motion vector/dv, compound, wedge, interpolation, restoration, etc.
- Layout maps:
  - `av1_cdf_intra_part1`, `av1_cdf_intra_coeffs_0..3`, `av1_cdf_intra_part2`, `av1_cdf_inter`.
  - These are the key integration metadata that bind symbolic syntax element groups to packed HW buffer locations.
- Capacity constant:
  - `av1_cdf_max_num_bytes = 15104` (`236 * 64`), documenting the max packed CDF buffer size in bytes.

### Dependencies
- C types: `uint16_t`, `uint32_t` (expects standard integer typedefs from includer context).
- Semantic dependency on AV1/AOM probability model conventions (table meanings and dimensions mirror AV1 syntax contexts).
- Consumed by Intel Vulkan AV1 decode code that performs CDF-buffer upload/programming.

### Integration role
Acts as the canonical default entropy-state source for programming decoder hardware memory. Runtime code can iterate layout arrays, copy `init_data` into per-cache-line regions, and initialize syntax-element-specific CDF blocks deterministically.

### Risks / maintenance concerns
- High brittleness: table dimensions, comments, and `entry_count_total/start_cl` must stay consistent; mismatch can cause silent decode corruption.
- Spec/implementation drift risk: if AV1 model expectations or hardware packing rules change, static constants may become stale.
- Large literal data makes review difficult; accidental edits are hard to detect without structural validation tooling.
- Pointer casting from multidimensional arrays to `const uint16_t *` relies on exact flattening assumptions.

### Study notes
- Treat this file as a data schema + payload:
  1. Macro encoding convention (`AOM_CDF*` -> ICDF).
  2. Syntax table payload blocks.
  3. `syntax_element_cdf_table_layout` maps tying payload to HW buffer offsets.
- For comprehension, start from layout arrays (semantic names and offsets), then inspect referenced table blocks.
- Useful validation targets when studying related code: per-entry counts, cumulative cache-line span, and final bound vs `av1_cdf_max_num_bytes`.

