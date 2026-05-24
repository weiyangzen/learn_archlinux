# Research: sources/graphics/mesa/src/amd/addrlib/src/chip/r800/si_gb_reg.h

Source group: `group-020682-ad8e930ff3b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/chip/r800/si_gb_reg.h`

**Purpose**
- Defines packed C bitfield layouts for SI-era AMD graphics backend registers used by addrlib address/tile calculations.
- Provides endian-specific views of key 32-bit register words: `GB_ADDR_CONFIG`, `GB_TILE_MODE`, and `GB_MACROTILE_MODE`.

**Important symbols / configuration**
- Endian gate:
  - Requires exactly one of `LITTLEENDIAN_CPU` or `BIGENDIAN_CPU`; otherwise hard compile error.
- Address config structs:
  - `GB_ADDR_CONFIG_T` and `GB_ADDR_CONFIG_N` represent two field schemas for the same 32-bit register space.
  - Union `GB_ADDR_CONFIG` exposes:
    - raw `val : 32`
    - decoded `f` (`_T` layout)
    - decoded `n` (`_N` layout)
- Tile mode structs:
  - `GB_TILE_MODE_T` fields include `array_mode`, `pipe_config`, `tile_split`, `bank_width/height`, `num_banks`, `sample_split`, `alt_pipe_config`, etc.
  - Union `GB_TILE_MODE` exposes raw + decoded view.
- Macrotile mode structs:
  - `GB_MACROTILE_MODE_T` fields include base and alternate bank/macro geometry.
  - Union `GB_MACROTILE_MODE` exposes raw + decoded view.

**Dependencies**
- Pure header-level dependency on preprocessor endian macros.
- Implicit dependency on compiler bitfield packing/ordering behavior matching expectations (critical for HW register decoding).
- Intended to be consumed by SI/R800 addrlib code that reads/writes register values.

**Integration role**
- Acts as low-level ABI bridge between raw register dwords and semantic fields used by address library algorithms (tiling, bank/pipe interleave, shader-engine layout, multi-GPU tiling parameters).
- Central for translating chip config registers into parameters used in surface address computation.

**Risks**
- Bitfield portability risk across compilers/ABIs (ordering, padding, signedness assumptions).
- Endianness misconfiguration causes silent wrong decoding if macros are set incorrectly.
- Two layouts (`_T` vs `_N`) for same union can be misused if caller doesn’t know which schema applies to target register generation.
- Reserved/unnamed bits may hide spec evolution; stale definitions can desync from newer chip specs.

**Study notes**
- Verify where callers choose `.f` vs `.n` and what chip/family gating drives that selection.
- Cross-check field widths/positions against the cited “Chip Spec 0.28” when debugging address mismatches.
- Prefer validating with known register dumps and expected tiling outputs to catch endian/packing issues early.

