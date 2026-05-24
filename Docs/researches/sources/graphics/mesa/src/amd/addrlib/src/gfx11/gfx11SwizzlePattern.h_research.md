# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11SwizzlePattern.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11SwizzlePattern.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11SwizzlePattern.h/chunk-4090608d9501-00001-of-00002_research.md` |
| 2 | 262144-263881 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11SwizzlePattern.h/chunk-4090608d9501-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4090608d9501-00001-of-00002`

## CHUNK `chunk-4090608d9501-00001-of-00002` — `gfx11SwizzlePattern.h` (partial)

### Purpose
This chunk is a large static data header for GFX11 (Navi3x) address swizzle behavior. It encodes precomputed pattern metadata and bit-layout recipes used by addrlib to derive memory tiling/swizzle for surfaces, depth/stencil, DCC, and HTILE.

### Important symbols / configuration
- `ADDR_SW_PATINFO` arrays for many swizzle families:
  - `GFX11_SW_256_D_PATINFO`, `GFX11_SW_4K_D_PATINFO`, `..._D_X`, `..._D_T`
  - `..._64K_*`, `..._256K_*`
  - depth/rb variants `..._ZR_X_{1,2,4,8}xaa`
  - S3/D3 families (`..._S3`, `..._S3_X`, `..._S3_T`, `..._D3_X`)
- Pattern-construction LUTs:
  - `GFX11_SW_PATTERN_NIBBLE01`, `GFX11_SW_PATTERN_NIBBLE2`, `...NIBBLE3`, `...NIBBLE4`
  - Entries are symbolic bit expressions (`Xn`, `Yn`, `Zn`, `Sn`, XOR combos) describing bit placement/mixing per nibble stage.
- Index maps:
  - `GFX11_DCC_64K_R_X_PATIDX`, `GFX11_DCC_256K_R_X_PATIDX`, `GFX11_HTILE_PATIDX`
  - These map usage cases (ua/pa, pipe/PKR counts, bpe, AA level) to swizzle pattern IDs.
- Composite pattern tables:
  - `GFX11_DCC_R_X_SW_PATTERN`, `GFX11_HTILE_SW_PATTERN` (chunk ends mid-table).

### Dependencies
- Relies on external definitions/macros/types not shown here:
  - `ADDR_SW_PATINFO`, `UINT_64`, `UINT_8`
  - symbolic bit tokens/macros (`X0..`, `Y0..`, `Z0..`, `S0..`)
- Namespaced under `Addr::V2`; include guard `__GFX11_SWIZZLE_PATTERN_H__`.

### Integration role
This file is effectively a hardware-configuration database. Runtime addrlib logic can select rows by mode + pipes/PKRs + bpe + AA, then apply nibble/LUT patterns to compute addresses/compression metadata layout deterministically.

### Risks
- High maintenance risk: huge manual tables with dense numeric indices are easy to desynchronize.
- Comment/data coupling risk: correctness depends on comments matching row ordering semantics.
- Silent regression risk: duplicated/aliased rows are common and may hide accidental copy/paste mistakes.
- In this chunk, the file is incomplete (`...HTILE_SW_PATTERN` continues in next chunk), so full validation requires chunk 2.

### Study notes
- Read this in layers:
  1. `*_PATINFO` arrays (selection metadata).
  2. `NIBBLE*` tables (bit recipe primitives).
  3. `*_PATIDX` maps (case -> pattern ID).
  4. Final `*_SW_PATTERN` tables (expanded patterns).
- For verification, focus on one mode at a time (e.g., `SW_64K_ZR_X_1xaa`) and trace:
  case comment -> index table entry -> pattern row used by nibble expressions.

### Chunk 2: `chunk-4090608d9501-00002-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11SwizzlePattern.h` (chunk-4090608d9501-00002-of-00002)

### Purpose
This chunk is the tail of the `GFX11_HTILE_SW_PATTERN[][18]` table (rows `//12` to `//17`) and the file terminator. It encodes precomputed GFX11 HTILE swizzle equations as per-bit XOR expressions.

### Important symbols / configuration
- `GFX11_HTILE_SW_PATTERN[][18]`  
  - 18 equation slots per pattern row (`UINT_64` entries containing terms like `Xn`, `Yn`, `Zn`, and XOR combos).
  - Rows in this chunk increase complexity, e.g. use of `Y4^X8^Y8`, `Z1^X4^Y4`, `Z0^Y5^X7`, `Y4^X9^Y9`, `Z0^Y5^X8`, `X6^Y7`.
- Row comments (`//12` … `//17`) are semantic IDs, not decorative; they match selector-table outputs.
- Immediate upstream selector table: `GFX11_HTILE_PATIDX[]` maps HW config tuples (pipes/PKRs/AA mode) to these row IDs.

### Dependencies
- Consumed by `gfx11addrlib.cpp`:
  - pattern size sanity check and equation pointer assignment (`GFX11_HTILE_SW_PATTERN[patIdxTable[index]]`).
  - offset computation via `ComputeOffsetFromSwizzlePattern(...)`.
- Symbol vocabulary (`X*`, `Y*`, `Z*`, XOR composition semantics) is defined outside this chunk.

### Integration role
This chunk provides the highest-index HTILE swizzle variants selected for larger pipe/PKR configurations (via `GFX11_HTILE_PATIDX`). At runtime, addrlib uses these rows directly as equation bit layouts for address/offset derivation.

### Risks
- Strong positional coupling: changing row order/content without synchronized `GFX11_HTILE_PATIDX` updates silently misroutes configurations.
- Dense “magic table” maintenance risk: one-term edits can cause subtle addressing corruption.
- Limited local readability: intent of each XOR term is implicit; verification depends on external tests/asserts and architecture knowledge.

### Study notes
- Read this chunk together with:
  - `GFX11_HTILE_PATIDX[]` (selector mapping),
  - `gfx11addrlib.cpp` HTILE callsites (equation binding + offset path).
- When auditing changes, validate three invariants:
  1. row index stability,
  2. table element width/count assumptions (`[][18]`),
  3. selector-table coverage for target pipe/PKR/AA combinations.
